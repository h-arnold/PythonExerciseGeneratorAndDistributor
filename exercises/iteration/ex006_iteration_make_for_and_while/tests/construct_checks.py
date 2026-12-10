"""Exercise-local AST helpers for ex006 iteration make for and while loops.

Shared by the pytest suite and the student checker so the one-thing-per-line
rule has a single source of truth.
"""

from __future__ import annotations

import ast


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
