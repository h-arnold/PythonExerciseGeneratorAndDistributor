"""Exercise-local AST helpers for ex004 iteration debug while loops.

Shared by the pytest suite and the student checker so that construct
expectations and the one-thing-per-line rule have a single source of truth.
"""

from __future__ import annotations

import ast
import operator
from collections.abc import Callable


_COMPARISONS: dict[type[ast.cmpop], Callable[[int, int], bool]] = {
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
}


def literal_int(node: ast.AST) -> int | None:
    """Return the value of a signed integer literal node, or None."""

    if (
        isinstance(node, ast.Constant)
        and isinstance(node.value, int)
        and not isinstance(node.value, bool)
    ):
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        operand = literal_int(node.operand)
        if operand is None:
            return None
        return -operand if isinstance(node.op, ast.USub) else operand
    return None


def while_loops(tree: ast.AST) -> list[ast.While]:
    """Return every while loop in *tree*."""

    return [node for node in ast.walk(tree) if isinstance(node, ast.While)]


def has_while(tree: ast.AST) -> bool:
    """Return True when the code contains a while loop."""

    return bool(while_loops(tree))


def _literal_value_before(
    tree: ast.AST, loop: ast.While, name: str
) -> int | None:
    """Return the last literal assigned to *name* before *loop*, or None."""

    value: int | None = None
    for statement in getattr(tree, "body", []):
        if statement is loop:
            break
        if isinstance(statement, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == name
            for target in statement.targets
        ):
            value = literal_int(statement.value)
    return value


def initial_value_before_while(tree: ast.AST, name: str) -> int | None:
    """Return the last literal assigned to *name* before the first while loop."""

    loop = next(
        (node for node in ast.walk(tree) if isinstance(node, ast.While)),
        None,
    )
    if loop is None:
        return None
    return _literal_value_before(tree, loop, name)


def while_condition_holds_at_entry(tree: ast.AST) -> bool | None:
    """Return whether the first while condition is true when the loop starts.

    Only a simple comparison of a loop variable against a literal can be
    decided; anything else (input-driven values, compound conditions) returns
    None so callers can skip the check.
    """

    loop = next(
        (node for node in ast.walk(tree) if isinstance(node, ast.While)),
        None,
    )
    if loop is None:
        return None
    test: ast.AST = loop.test
    negated = False
    if isinstance(test, ast.UnaryOp) and isinstance(test.op, ast.Not):
        negated = True
        test = test.operand
    if not (
        isinstance(test, ast.Compare)
        and len(test.ops) == 1
        and len(test.comparators) == 1
    ):
        return None
    compare = _COMPARISONS.get(type(test.ops[0]))
    if compare is None:
        return None

    def resolve(node: ast.AST) -> int | None:
        if isinstance(node, ast.Name):
            return _literal_value_before(tree, loop, node.id)
        return literal_int(node)

    left = resolve(test.left)
    right = resolve(test.comparators[0])
    if left is None or right is None:
        return None
    holds = compare(left, right)
    return not holds if negated else holds


def condition_uses_and(tree: ast.AST) -> bool:
    """Return True when a while condition or in-loop if uses ``and``."""

    for node in ast.walk(tree):
        if isinstance(node, (ast.While, ast.If)) and any(
            isinstance(child, ast.BoolOp) and isinstance(child.op, ast.And)
            for child in ast.walk(node.test)
        ):
            return True
    return False


def resets_constant_inside_while(tree: ast.AST, name: str) -> bool:
    """Return True when a while body assigns a constant to *name*."""

    for loop in while_loops(tree):
        for statement in loop.body:
            for node in ast.walk(statement):
                if not isinstance(node, ast.Assign):
                    continue
                if not isinstance(node.value, ast.Constant):
                    continue
                if any(
                    isinstance(target, ast.Name) and target.id == name
                    for target in node.targets
                ):
                    return True
    return False


def has_accumulator(tree: ast.AST, name: str) -> bool:
    """Return True when a while body accumulates into *name*."""

    for loop in while_loops(tree):
        for statement in loop.body:
            for node in ast.walk(statement):
                if (
                    isinstance(node, ast.AugAssign)
                    and isinstance(node.op, ast.Add)
                    and isinstance(node.target, ast.Name)
                    and node.target.id == name
                ):
                    return True
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        if (
                            isinstance(target, ast.Name)
                            and target.id == name
                            and any(
                                isinstance(child, ast.Name) and child.id == name
                                for child in ast.walk(node.value)
                            )
                        ):
                            return True
    return False


def uses_int_cast(tree: ast.AST) -> bool:
    """Return True when the code casts a value with int()."""

    return any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "int"
        for node in ast.walk(tree)
    )


def _line(node: ast.AST) -> str:
    return str(getattr(node, "lineno", "?"))


def one_thing_per_line_errors(tree: ast.AST) -> list[str]:
    """Return messages for every one-thing-per-line violation in *tree*.

    Rejects a call nested inside another call's arguments, ``input()`` called
    with a prompt argument, an operation or call inside a ``print()`` argument,
    an f-string brace that is not a plain variable name, a cast or call chained
    into a calculation, and an augmented assignment that casts or calls.
    """

    errors: list[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if (
                isinstance(node.func, ast.Name)
                and node.func.id == "input"
                and (node.args or node.keywords)
            ):
                errors.append(
                    f"line {_line(node)}: print the prompt on its own line, "
                    "then call input() with no argument"
                )

            arguments = [
                *node.args,
                *(keyword.value for keyword in node.keywords),
            ]
            for argument in arguments:
                nested_calls = [
                    child for child in ast.walk(argument) if isinstance(child, ast.Call)
                ]
                if not nested_calls:
                    continue
                errors.append(
                    f"line {_line(node)}: a call must not be nested inside "
                    "another call; do each step on its own line"
                )
                break

            if isinstance(node.func, ast.Name) and node.func.id == "print":
                for argument in arguments:
                    if any(
                        isinstance(child, (ast.BinOp, ast.Call, ast.UnaryOp))
                        for child in ast.walk(argument)
                    ):
                        errors.append(
                            f"line {_line(node)}: calculate into a variable before printing"
                        )
                        break

        if isinstance(node, ast.JoinedStr):
            for part in node.values:
                if isinstance(part, ast.FormattedValue) and not isinstance(
                    part.value, ast.Name
                ):
                    errors.append(
                        f"line {_line(node)}: f-string braces must contain "
                        "a plain variable name"
                    )
                    break

        if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value is not None:
            if isinstance(node.value, ast.BinOp) and any(
                isinstance(child, ast.Call) for child in ast.walk(node.value)
            ):
                errors.append(
                    f"line {_line(node)}: cast or call on its own line, then calculate"
                )

        if isinstance(node, ast.AugAssign) and any(
            isinstance(child, ast.Call) for child in ast.walk(node.value)
        ):
            errors.append(
                f"line {_line(node)}: cast or call on its own line, then update"
            )

    return list(dict.fromkeys(errors))
