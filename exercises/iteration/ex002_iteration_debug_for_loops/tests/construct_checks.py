"""Exercise-local AST helpers for ex002 iteration debug for loops.

Shared by the pytest suite and the student checker so that the one-thing-per-line
rule has a single source of truth.
"""

from __future__ import annotations

import ast


def _line(node: ast.AST) -> str:
    return str(getattr(node, "lineno", "?"))


def _calls_in(node: ast.AST) -> list[ast.Call]:
    return [child for child in ast.walk(node) if isinstance(child, ast.Call)]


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
                nested_calls = _calls_in(argument)
                if not nested_calls:
                    continue
                if (
                    isinstance(node.func, ast.Name)
                    and node.func.id == "range"
                    and any(
                        isinstance(call.func, ast.Name) and call.func.id == "int"
                        for call in nested_calls
                    )
                ):
                    errors.append(
                        f"line {_line(node)}: cast the count on its own line, "
                        "then use the variable in range()"
                    )
                else:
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
            if isinstance(node.value, ast.BinOp) and _calls_in(node.value):
                errors.append(
                    f"line {_line(node)}: cast or call on its own line, then calculate"
                )

        if isinstance(node, ast.AugAssign) and _calls_in(node.value):
            errors.append(
                f"line {_line(node)}: cast or call on its own line, then update"
            )

    return list(dict.fromkeys(errors))
