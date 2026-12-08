"""Exercise-local AST helpers for ex003 iteration modify while loops.

Shared by the pytest suite and the student checker so that value-change
checks and the one-thing-per-line rule have a single source of truth.
"""

from __future__ import annotations

import ast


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


def has_int_literal(tree: ast.AST, value: int) -> bool:
    """Return True when the code contains the signed integer literal *value*."""

    return any(literal_int(node) == value for node in ast.walk(tree))


def has_while(tree: ast.AST) -> bool:
    """Return True when the code contains a while loop."""

    return any(isinstance(node, ast.While) for node in ast.walk(tree))


def has_if_inside_while(tree: ast.AST) -> bool:
    """Return True when a while loop body contains an if statement."""

    for loop in (node for node in ast.walk(tree) if isinstance(node, ast.While)):
        for statement in loop.body:
            if any(isinstance(child, ast.If) for child in ast.walk(statement)):
                return True
    return False


def has_division(tree: ast.AST) -> bool:
    """Return True when true division is used."""

    return any(
        isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
        for node in ast.walk(tree)
    )


def string_constants(tree: ast.AST) -> set[str]:
    """Return every string constant in the AST."""

    return {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }


def has_string_containing(tree: ast.AST, text: str) -> bool:
    """Return True when a string constant contains *text*."""

    return any(text in value for value in string_constants(tree))


def _line(node: ast.AST) -> str:
    return str(getattr(node, "lineno", "?"))


def one_thing_per_line_errors(tree: ast.AST) -> list[str]:
    """Return messages for every one-thing-per-line violation in *tree*.

    Rejects a call nested inside another call's arguments, any call or binary
    operation inside a ``print()`` argument (including f-string braces, where
    only plain variable names may appear), and an assignment that chains a
    cast or call into a calculation.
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

            for argument in node.args:
                if any(isinstance(child, ast.Call) for child in ast.walk(argument)):
                    errors.append(
                        f"line {_line(node)}: a call must not be nested inside another call"
                    )
                    break

            if isinstance(node.func, ast.Name) and node.func.id == "print":
                for argument in node.args:
                    for child in ast.walk(argument):
                        if isinstance(child, ast.BinOp):
                            errors.append(
                                f"line {_line(node)}: calculate into a variable before printing"
                            )
                            break
                        if isinstance(child, ast.FormattedValue) and not isinstance(
                            child.value, ast.Name
                        ):
                            errors.append(
                                f"line {_line(node)}: f-string braces must contain "
                                "a plain variable name"
                            )
                            break

        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            value = node.value
            if (
                isinstance(value, ast.BinOp)
                and any(isinstance(child, ast.Call) for child in ast.walk(value))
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
