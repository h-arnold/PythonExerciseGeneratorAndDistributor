"""Tests for ex002 iteration debug for loops."""

from __future__ import annotations

import ast
import operator
from collections.abc import Callable
from functools import cache

import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    extract_tagged_code,
    get_explanation_cell,
    resolve_exercise_notebook_path,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_framework.expectations_helpers import (
    is_valid_explanation,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

_EXERCISE_KEY = "ex002_iteration_debug_for_loops"
_NOTEBOOK_PATH = resolve_exercise_notebook_path(_EXERCISE_KEY)
ex002 = load_exercise_test_module(_EXERCISE_KEY, "expectations")
construct_checks = load_exercise_test_module(_EXERCISE_KEY, "construct_checks")
Ex002InputCase = ex002.Ex002InputCase
_CACHE = RuntimeCache()

_INT_OPS: dict[type[ast.operator], Callable[[int, int], int]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.FloorDiv: operator.floordiv,
}


def _tag(exercise_no: int) -> str:
    return f"exercise{exercise_no}"


def _run(exercise_no: int) -> str:
    return run_cell_and_capture_output(
        _NOTEBOOK_PATH,
        tag=_tag(exercise_no),
        cache=_CACHE,
    )


def _run_with_case(exercise_no: int, case: Ex002InputCase) -> str:
    return run_cell_with_input(
        _NOTEBOOK_PATH,
        tag=_tag(exercise_no),
        inputs=case["inputs"],
        cache=_CACHE,
    )


@cache
def _ast(exercise_no: int) -> ast.Module:
    code = extract_tagged_code(_NOTEBOOK_PATH, tag=_tag(exercise_no), cache=_CACHE)
    return ast.parse(code)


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


def _check_explanation(exercise_no: int) -> None:
    explanation = get_explanation_cell(
        _NOTEBOOK_PATH,
        tag=f"explanation{exercise_no}",
    )
    assert is_valid_explanation(
        explanation,
        min_length=ex002.EX002_MIN_EXPLANATION_LENGTH,
        placeholder_phrases=ex002.EX002_PLACEHOLDER_PHRASES,
    )


def _assert_one_thing_per_line(exercise_no: int) -> None:
    problems = construct_checks.one_thing_per_line_errors(_ast(exercise_no))
    assert not problems, f"Exercise {exercise_no}: {problems[0]}"


# ── Exercise 1 — Ready messages ──────────────────────────────────────────────


@pytest.mark.task(taskno=1)
def test_exercise1_logic() -> None:
    assert _run(1) == ex002.EX002_EXPECTED_STATIC_OUTPUTS[1]


@pytest.mark.task(taskno=1)
def test_exercise1_construct() -> None:
    tree = _ast(1)
    assert _for_loops(tree), "Exercise 1 must use a for loop"
    assert 3 in _range_lengths(tree), "Exercise 1 must repeat the loop 3 times"


@pytest.mark.task(taskno=1)
def test_exercise1_one_thing_per_line() -> None:
    _assert_one_thing_per_line(1)


@pytest.mark.task(taskno=1)
def test_exercise1_explanation() -> None:
    _check_explanation(1)


# ── Exercise 2 — Counting practice ───────────────────────────────────────────


@pytest.mark.task(taskno=2)
def test_exercise2_logic() -> None:
    assert _run(2) == ex002.EX002_EXPECTED_STATIC_OUTPUTS[2]


@pytest.mark.task(taskno=2)
def test_exercise2_construct() -> None:
    tree = _ast(2)
    assert _for_loops(tree), "Exercise 2 must use a for loop"
    assert 3 in _range_lengths(tree), "Exercise 2 must repeat the loop 3 times"


@pytest.mark.task(taskno=2)
def test_exercise2_one_thing_per_line() -> None:
    _assert_one_thing_per_line(2)


@pytest.mark.task(taskno=2)
def test_exercise2_explanation() -> None:
    _check_explanation(2)


# ── Exercise 3 — Count to five ───────────────────────────────────────────────


@pytest.mark.task(taskno=3)
def test_exercise3_logic() -> None:
    assert _run(3) == ex002.EX002_EXPECTED_STATIC_OUTPUTS[3]


@pytest.mark.task(taskno=3)
def test_exercise3_construct() -> None:
    tree = _ast(3)
    assert _for_loops(tree), "Exercise 3 must use a for loop"
    assert 5 in _range_lengths(tree), "Exercise 3 must repeat the loop 5 times"


@pytest.mark.task(taskno=3)
def test_exercise3_one_thing_per_line() -> None:
    _assert_one_thing_per_line(3)


@pytest.mark.task(taskno=3)
def test_exercise3_explanation() -> None:
    _check_explanation(3)


# ── Exercise 4 — Countdown ───────────────────────────────────────────────────


@pytest.mark.task(taskno=4)
def test_exercise4_logic() -> None:
    assert _run(4) == ex002.EX002_EXPECTED_STATIC_OUTPUTS[4]


@pytest.mark.task(taskno=4)
def test_exercise4_construct() -> None:
    tree = _ast(4)
    assert _for_loops(tree), "Exercise 4 must use a for loop"
    assert 5 in _range_lengths(tree), "Exercise 4 must repeat the loop 5 times"


@pytest.mark.task(taskno=4)
def test_exercise4_one_thing_per_line() -> None:
    _assert_one_thing_per_line(4)


@pytest.mark.task(taskno=4)
def test_exercise4_explanation() -> None:
    _check_explanation(4)


# ── Exercise 5 — Lap numbers ─────────────────────────────────────────────────


@pytest.mark.task(taskno=5)
def test_exercise5_logic() -> None:
    assert _run(5) == ex002.EX002_EXPECTED_STATIC_OUTPUTS[5]


@pytest.mark.task(taskno=5)
def test_exercise5_construct() -> None:
    tree = _ast(5)
    assert _for_loops(tree), "Exercise 5 must use a for loop"
    assert not _assigns_to_loop_variable(tree), (
        "Exercise 5 must not reassign the loop variable inside the loop; "
        "range() supplies the next lap number each time round"
    )


@pytest.mark.task(taskno=5)
def test_exercise5_one_thing_per_line() -> None:
    _assert_one_thing_per_line(5)


@pytest.mark.task(taskno=5)
def test_exercise5_explanation() -> None:
    _check_explanation(5)


# ── Exercise 6 — Running total ───────────────────────────────────────────────


@pytest.mark.task(taskno=6)
def test_exercise6_logic() -> None:
    assert _run(6) == ex002.EX002_EXPECTED_STATIC_OUTPUTS[6]


@pytest.mark.task(taskno=6)
def test_exercise6_construct() -> None:
    tree = _ast(6)
    assert _for_loops(tree), "Exercise 6 must use a for loop"
    assert _has_accumulator(tree), "Exercise 6 must keep a running total inside the loop"
    assert not _initialises_inside_loop(tree, "total"), (
        "Exercise 6 must initialise the total before the loop, not inside it"
    )


@pytest.mark.task(taskno=6)
def test_exercise6_one_thing_per_line() -> None:
    _assert_one_thing_per_line(6)


@pytest.mark.task(taskno=6)
def test_exercise6_explanation() -> None:
    _check_explanation(6)


# ── Exercise 7 — Entering numbers ────────────────────────────────────────────


@pytest.mark.task(taskno=7)
def test_exercise7_logic() -> None:
    case = ex002.EX002_INPUT_CASES[7]
    assert _run_with_case(7, case) == case["expected_output"]


@pytest.mark.task(taskno=7)
def test_exercise7_uses_entered_values() -> None:
    case = ex002.EX002_ALTERNATE_INPUT_CASES[7]
    assert _run_with_case(7, case) == case["expected_output"]


@pytest.mark.task(taskno=7)
def test_exercise7_construct() -> None:
    tree = _ast(7)
    assert _for_loops(tree), "Exercise 7 must use a for loop"
    assert _has_accumulator(tree), "Exercise 7 must add each number to a running total"
    assert not _range_uses_uncast_input(tree), (
        "Exercise 7 must cast the entered count to int before using it in range()"
    )


@pytest.mark.task(taskno=7)
def test_exercise7_one_thing_per_line() -> None:
    _assert_one_thing_per_line(7)


@pytest.mark.task(taskno=7)
def test_exercise7_explanation() -> None:
    _check_explanation(7)


# ── Exercise 8 — Odd numbers ─────────────────────────────────────────────────


@pytest.mark.task(taskno=8)
def test_exercise8_logic() -> None:
    assert _run(8) == ex002.EX002_EXPECTED_STATIC_OUTPUTS[8]


@pytest.mark.task(taskno=8)
def test_exercise8_construct() -> None:
    tree = _ast(8)
    assert _for_loops(tree), "Exercise 8 must use a for loop"
    assert _has_if_inside_for(tree), "Exercise 8 must put an if statement inside the loop"
    assert 15 in _range_lengths(tree), "Exercise 8 must look at numbers 1 to 15"


@pytest.mark.task(taskno=8)
def test_exercise8_one_thing_per_line() -> None:
    _assert_one_thing_per_line(8)


@pytest.mark.task(taskno=8)
def test_exercise8_explanation() -> None:
    _check_explanation(8)


# ── Exercise 9 — Mean reading ────────────────────────────────────────────────


@pytest.mark.task(taskno=9)
def test_exercise9_logic() -> None:
    case = ex002.EX002_INPUT_CASES[9]
    assert _run_with_case(9, case) == case["expected_output"]


@pytest.mark.task(taskno=9)
def test_exercise9_uses_entered_values() -> None:
    case = ex002.EX002_ALTERNATE_INPUT_CASES[9]
    assert _run_with_case(9, case) == case["expected_output"]


@pytest.mark.task(taskno=9)
def test_exercise9_construct() -> None:
    tree = _ast(9)
    assert _for_loops(tree), "Exercise 9 must use a for loop"
    assert _has_input_inside_for(tree), (
        "Exercise 9 must read each reading inside the loop, not once before it"
    )
    assert _has_accumulator(tree), "Exercise 9 must keep a running total of the readings"


@pytest.mark.task(taskno=9)
def test_exercise9_one_thing_per_line() -> None:
    _assert_one_thing_per_line(9)


@pytest.mark.task(taskno=9)
def test_exercise9_explanation() -> None:
    _check_explanation(9)


# ── Exercise 10 — Star triangle ──────────────────────────────────────────────


@pytest.mark.task(taskno=10)
def test_exercise10_logic() -> None:
    assert _run(10) == ex002.EX002_EXPECTED_STATIC_OUTPUTS[10]


@pytest.mark.task(taskno=10)
def test_exercise10_construct() -> None:
    tree = _ast(10)
    loops = _for_loops(tree)
    assert loops, "Exercise 10 must use for loops"
    assert any(
        any(isinstance(child, ast.For) for child in ast.walk(statement))
        for loop in loops
        for statement in loop.body
    ), "Exercise 10 must use a loop inside another loop"
    assert _has_print_after_inner_loop(tree), (
        "Exercise 10 must print each row after the inner loop has finished"
    )


@pytest.mark.task(taskno=10)
def test_exercise10_one_thing_per_line() -> None:
    _assert_one_thing_per_line(10)


@pytest.mark.task(taskno=10)
def test_exercise10_explanation() -> None:
    _check_explanation(10)
