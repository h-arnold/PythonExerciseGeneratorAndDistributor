"""Exercise-local student checker definitions for ex002 debug for loops."""

from __future__ import annotations

import ast
import operator
from collections.abc import Callable

from exercise_runtime_support.exercise_test_support import load_exercise_test_module
from exercise_runtime_support.notebook_grader import (
    extract_tagged_code,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.student_checker.checks.base import (
    ExerciseCheckDefinition,
    build_exercise_check,
    check_explanation_cell,
    exercise_tag,
)

_EXERCISE_KEY = "ex002_iteration_debug_for_loops"
_ex002 = load_exercise_test_module(_EXERCISE_KEY, "expectations")
_construct_checks = load_exercise_test_module(_EXERCISE_KEY, "construct_checks")
Ex002InputCase = _ex002.Ex002InputCase

_INT_OPS: dict[type[ast.operator], Callable[[int, int], int]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.FloorDiv: operator.floordiv,
}


def _compare(output: str, expected: str) -> list[str]:
    if output != expected:
        return [f"Expected: {expected!r}\n     Got: {output!r}"]
    return []


def _ast(exercise_no: int) -> ast.Module | None:
    """Parse the tagged cell, returning None when it is not valid Python."""
    code = extract_tagged_code(_EXERCISE_KEY, tag=exercise_tag(exercise_no))
    try:
        return ast.parse(code)
    except SyntaxError:
        return None


def _literal_int(node: ast.AST) -> int | None:
    """Return the value of a constant integer expression, or None."""
    if (
        isinstance(node, ast.Constant)
        and isinstance(node.value, int)
        and not isinstance(node.value, bool)
    ):
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        operand = _literal_int(node.operand)
        if operand is not None:
            return -operand if isinstance(node.op, ast.USub) else operand
    if isinstance(node, ast.BinOp) and type(node.op) in _INT_OPS:
        left = _literal_int(node.left)
        right = _literal_int(node.right)
        if left is not None and right is not None:
            try:
                return _INT_OPS[type(node.op)](left, right)
            except ZeroDivisionError:
                return None
    return None


def _for_loops(tree: ast.AST) -> list[ast.For]:
    return [node for node in ast.walk(tree) if isinstance(node, ast.For)]


def _range_length(arguments: list[int]) -> int | None:
    """Return len(range(...)) for one to three integer arguments, or None."""
    try:
        match arguments:
            case [stop]:
                return len(range(stop))
            case [start, stop]:
                return len(range(start, stop))
            case [start, stop, step]:
                return len(range(start, stop, step))
            case _:
                return None
    except (TypeError, ValueError):
        return None


def _range_lengths(tree: ast.AST) -> set[int]:
    """Return the iteration counts of every for loop driven by a literal range()."""
    lengths: set[int] = set()
    for loop in _for_loops(tree):
        call = loop.iter
        if not (
            isinstance(call, ast.Call)
            and isinstance(call.func, ast.Name)
            and call.func.id == "range"
        ):
            continue
        arguments: list[int] = []
        for argument in call.args:
            value = _literal_int(argument)
            if value is None:
                break
            arguments.append(value)
        else:
            length = _range_length(arguments)
            if length is not None:
                lengths.add(length)
    return lengths


def _assigned_names(statement: ast.AST) -> set[str]:
    """Return the simple names assigned anywhere inside *statement*."""
    names: set[str] = set()
    for node in ast.walk(statement):
        targets: list[ast.AST] = []
        if isinstance(node, ast.Assign):
            targets.extend(node.targets)
        elif isinstance(node, (ast.AugAssign, ast.AnnAssign)):
            targets.append(node.target)
        for target in targets:
            names.update(
                child.id for child in ast.walk(target) if isinstance(child, ast.Name)
            )
    return names


def _assigns_to_loop_variable(tree: ast.AST) -> bool:
    """Return True when a loop assigns to one of its own loop variables."""
    for loop in _for_loops(tree):
        if not isinstance(loop.target, ast.Name):
            continue
        loop_variable = loop.target.id
        for statement in loop.body:
            if loop_variable in _assigned_names(statement):
                return True
    return False


def _initialises_inside_loop(tree: ast.AST, name: str) -> bool:
    """Return True when a loop body assigns a constant value to *name*."""
    for loop in _for_loops(tree):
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


def _input_assigned_names(tree: ast.AST) -> set[str]:
    """Return names that can hold raw input() text rather than an integer."""
    assignments = [node for node in ast.walk(tree) if isinstance(node, ast.Assign)]
    names: set[str] = set()
    changed = True
    while changed:
        changed = False
        for node in assignments:
            value = node.value
            from_input = (
                isinstance(value, ast.Call)
                and isinstance(value.func, ast.Name)
                and value.func.id == "input"
            )
            from_uncast_name = isinstance(value, ast.Name) and value.id in names
            if not (from_input or from_uncast_name):
                continue
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id not in names:
                    names.add(target.id)
                    changed = True
    cast_names = {
        target.id
        for node in assignments
        if isinstance(node.value, ast.Call)
        and isinstance(node.value.func, ast.Name)
        and node.value.func.id == "int"
        for target in node.targets
        if isinstance(target, ast.Name)
    }
    return names - cast_names


def _range_uses_uncast_input(tree: ast.AST) -> bool:
    """Return True when a for loop repeats using a raw string from input()."""
    uncast_names = _input_assigned_names(tree)
    for loop in _for_loops(tree):
        call = loop.iter
        if not (
            isinstance(call, ast.Call)
            and isinstance(call.func, ast.Name)
            and call.func.id == "range"
        ):
            continue
        for argument in call.args:
            if isinstance(argument, ast.Name) and argument.id in uncast_names:
                return True
    return False


def _has_accumulator(tree: ast.AST) -> bool:
    """Return True when a loop body accumulates into one of its own variables."""
    for loop in _for_loops(tree):
        for statement in loop.body:
            for node in ast.walk(statement):
                if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Add):
                    return True
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name) and any(
                            isinstance(child, ast.Name) and child.id == target.id
                            for child in ast.walk(node.value)
                        ):
                            return True
    return False


def _has_if_inside_for(tree: ast.AST) -> bool:
    return any(
        isinstance(child, ast.If)
        for loop in _for_loops(tree)
        for statement in loop.body
        for child in ast.walk(statement)
    )


def _has_input_inside_for(tree: ast.AST) -> bool:
    return any(
        isinstance(child, ast.Call)
        and isinstance(child.func, ast.Name)
        and child.func.id == "input"
        for loop in _for_loops(tree)
        for statement in loop.body
        for child in ast.walk(statement)
    )


def _is_print_call(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "print"
    )


def _has_nested_for(tree: ast.AST) -> bool:
    return any(
        isinstance(child, ast.For)
        for loop in _for_loops(tree)
        for statement in loop.body
        for child in ast.walk(statement)
    )


def _has_print_after_inner_loop(tree: ast.AST) -> bool:
    """Return True when an outer for loop prints after its nested inner loop."""
    for outer in _for_loops(tree):
        for index, statement in enumerate(outer.body):
            if not isinstance(statement, ast.For):
                continue
            for later in outer.body[index + 1 :]:
                if isinstance(later, ast.Expr) and _is_print_call(later.value):
                    return True
    return False


def _check_static_output(exercise_no: int) -> list[str]:
    """Verify a non-interactive exercise cell produces the correct output."""
    try:
        output = run_cell_and_capture_output(
            _EXERCISE_KEY,
            tag=exercise_tag(exercise_no),
        )
    except Exception as exc:
        return [str(exc)]
    return _compare(output, _ex002.EX002_EXPECTED_STATIC_OUTPUTS[exercise_no])


def _input_cases(exercise_no: int) -> list[Ex002InputCase]:
    """Return the primary case plus the supplementary alternate case."""
    cases: list[Ex002InputCase] = [_ex002.EX002_INPUT_CASES[exercise_no]]
    alternate = _ex002.EX002_ALTERNATE_INPUT_CASES.get(exercise_no)
    if alternate is not None:
        cases.append(alternate)
    return cases


def _check_input_output(exercise_no: int) -> list[str]:
    """Verify an interactive exercise cell against every input case."""
    errors: list[str] = []
    for case in _input_cases(exercise_no):
        try:
            output = run_cell_with_input(
                _EXERCISE_KEY,
                tag=exercise_tag(exercise_no),
                inputs=case["inputs"],
            )
        except Exception as exc:
            errors.append(str(exc))
            continue
        errors.extend(_compare(output, case["expected_output"]))
    return errors


def _check_lap_numbers(exercise_no: int) -> list[str]:
    """Verify lap numbers without the loop variable being reassigned."""
    errors = _check_static_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is not None and _assigns_to_loop_variable(tree):
        errors.append(
            "Exercise 5: the loop variable is being reassigned inside the loop; "
            "range() supplies the next lap number each time round."
        )
    return errors


def _check_running_total(exercise_no: int) -> list[str]:
    """Verify the total without the accumulator being reset each lap."""
    errors = _check_static_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is not None and _initialises_inside_loop(tree, "total"):
        errors.append(
            "Exercise 6: the total is being reset inside the loop; "
            "initialise it before the loop starts."
        )
    return errors


def _check_total_of_numbers(exercise_no: int) -> list[str]:
    """Verify part 7 output, cast handling and running total."""
    errors = _check_input_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    if _range_uses_uncast_input(tree):
        errors.append(
            "Exercise 7: cast the entered count to int before using it in range()."
        )
    if not _has_accumulator(tree):
        errors.append(
            "Exercise 7: add each number to a running total instead of replacing it."
        )
    return errors


def _check_odd_numbers(exercise_no: int) -> list[str]:
    """Verify the odd-number output and its in-loop if test."""
    errors = _check_static_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    if not _has_if_inside_for(tree):
        errors.append(
            "Exercise 8: put an if statement inside the loop to test each number."
        )
    if 15 not in _range_lengths(tree):
        errors.append("Exercise 8: the loop must look at the numbers 1 to 15.")
    return errors


def _check_mean_reading(exercise_no: int) -> list[str]:
    """Verify the mean output, input placement and running total."""
    errors = _check_input_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    if not _has_input_inside_for(tree):
        errors.append(
            "Exercise 9: read each reading inside the loop, not once before it."
        )
    if not _has_accumulator(tree):
        errors.append(
            "Exercise 9: keep a running total of the readings inside the loop."
        )
    return errors


def _check_star_triangle(exercise_no: int) -> list[str]:
    """Verify the triangle output, nested loop and row print placement."""
    errors = _check_static_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    if not _has_nested_for(tree):
        errors.append("Exercise 10: use a loop inside another loop.")
    if not _has_print_after_inner_loop(tree):
        errors.append(
            "Exercise 10: print each row after the inner loop has finished."
        )
    return errors


def _check_explanation(exercise_no: int) -> list[str]:
    return check_explanation_cell(
        _EXERCISE_KEY,
        exercise_no,
        _ex002.EX002_MIN_EXPLANATION_LENGTH,
        _ex002.EX002_PLACEHOLDER_PHRASES,
    )


def _check_style(exercise_no: int) -> list[str]:
    """Verify the tagged cell keeps one thing per line."""
    tree = _ast(exercise_no)
    if tree is None:
        return [
            "Could not check one-thing-per-line style: the code is not valid Python."
        ]
    return [
        f"One thing per line: {problem}"
        for problem in _construct_checks.one_thing_per_line_errors(tree)
    ]


_OUTPUT_CHECKS = {
    5: ("Lap numbers", _check_lap_numbers),
    6: ("Running total", _check_running_total),
    7: ("Total of numbers entered", _check_total_of_numbers),
    8: ("Odd numbers", _check_odd_numbers),
    9: ("Mean of readings", _check_mean_reading),
    10: ("Star triangle", _check_star_triangle),
}


def _make_output_check(exercise_no: int) -> ExerciseCheckDefinition:
    title, check_fn = _OUTPUT_CHECKS.get(
        exercise_no,
        (
            "Correct output",
            _check_input_output
            if exercise_no in _ex002.EX002_INPUT_CASES
            else _check_static_output,
        ),
    )
    return build_exercise_check(exercise_no, title, check_fn)


# ---------------------------------------------------------------------------
# Public CHECKS list — one output row and one explanation row per exercise,
# interleaved so the reporting table groups each exercise's rows together.
# ---------------------------------------------------------------------------

CHECKS: list[ExerciseCheckDefinition] = [
    check
    for exercise_no in range(1, 11)
    for check in (
        _make_output_check(exercise_no),
        build_exercise_check(exercise_no, "Code style", _check_style),
        build_exercise_check(exercise_no, "Explanation", _check_explanation),
    )
]
