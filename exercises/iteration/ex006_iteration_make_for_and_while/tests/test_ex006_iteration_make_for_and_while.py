"""Tests for ex006 iteration make for and while loops.

Every part is interactive, so each check drives the tagged cell with
deterministic ``input()`` values and compares the complete transcript against
the expected prompt/output text. Exact equality also proves the prompt text was
printed and that the entered values were used rather than hard-coded.

Each part also has a construct check: this is an iteration lesson, so a program
that prints the answer without a loop is not an acceptable solution. Parts 8-10
must nest one loop inside another.
"""

from __future__ import annotations

import ast

import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    extract_tagged_code,
    resolve_exercise_notebook_path,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

_EXERCISE_KEY = "ex006_iteration_make_for_and_while"
_NOTEBOOK_PATH = resolve_exercise_notebook_path(_EXERCISE_KEY)
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")
_construct_checks = load_exercise_test_module(_EXERCISE_KEY, "construct_checks")
Ex006InputCase = _ex.Ex006InputCase
_CACHE = RuntimeCache()


def _tag(exercise_no: int) -> str:
    return f"exercise{exercise_no}"


def _run(exercise_no: int, case: Ex006InputCase) -> str:
    """Run a tagged cell with the case inputs and return the full transcript."""
    return run_cell_with_input(
        _NOTEBOOK_PATH,
        tag=_tag(exercise_no),
        inputs=list(case["inputs"]),
        cache=_CACHE,
    )


def _assert_case(exercise_no: int, case: Ex006InputCase) -> None:
    assert _run(exercise_no, case) == case["expected_output"], (
        f"Exercise {exercise_no} output was not exactly right for inputs "
        f"{case['inputs']}. Check the prompt text, the labels and the values."
    )


def _ast(exercise_no: int) -> ast.Module:
    code = extract_tagged_code(_NOTEBOOK_PATH, tag=_tag(exercise_no), cache=_CACHE)
    return ast.parse(code)


def _loop_nodes(node: ast.AST) -> list[ast.AST]:
    return [item for item in ast.walk(node) if isinstance(item, (ast.For, ast.While))]


def _has_loop(tree: ast.Module, loop_type: type[ast.AST]) -> bool:
    return any(isinstance(node, loop_type) for node in ast.walk(tree))


def _has_nested_loop(tree: ast.Module) -> bool:
    return any(len(_loop_nodes(loop)) > 1 for loop in _loop_nodes(tree))


def _if_count(tree: ast.Module) -> int:
    return sum(isinstance(node, ast.If) for node in ast.walk(tree))


def _has_binop(tree: ast.Module, op_type: type[ast.operator]) -> bool:
    return any(
        isinstance(node, ast.BinOp) and isinstance(node.op, op_type)
        for node in ast.walk(tree)
    )


def _has_boolop(tree: ast.Module, op_type: type[ast.boolop]) -> bool:
    return any(
        isinstance(node, ast.BoolOp) and isinstance(node.op, op_type)
        for node in ast.walk(tree)
    )


def _assert_one_thing_per_line(exercise_no: int) -> None:
    tree = _ast(exercise_no)
    assert _has_loop(tree, ast.For) or _has_loop(tree, ast.While), (
        f"Exercise {exercise_no} must use a loop before it can be checked for "
        "one thing per line"
    )
    problems = _construct_checks.one_thing_per_line_errors(tree)
    assert not problems, f"Exercise {exercise_no}: {problems[0]}"


# ── Exercise 1 — Star line ───────────────────────────────────────────────────


@pytest.mark.task(taskno=1)
def test_exercise1_logic() -> None:
    _assert_case(1, _ex.EX006_INPUT_CASES[1])


@pytest.mark.task(taskno=1)
def test_exercise1_construct() -> None:
    assert _has_loop(_ast(1), ast.For), "Exercise 1 must use a for loop to build the stars"


@pytest.mark.task(taskno=1)
def test_exercise1_one_thing_per_line() -> None:
    _assert_one_thing_per_line(1)


@pytest.mark.task(taskno=1)
def test_exercise1_single_star() -> None:
    _assert_case(1, _ex.EX006_EDGE_CASES[1][0])


# ── Exercise 2 — Times table ─────────────────────────────────────────────────


@pytest.mark.task(taskno=2)
def test_exercise2_logic() -> None:
    _assert_case(2, _ex.EX006_INPUT_CASES[2])


@pytest.mark.task(taskno=2)
def test_exercise2_construct() -> None:
    tree = _ast(2)
    assert _has_loop(tree, ast.For), "Exercise 2 must use a for loop for the ten rows"
    assert _has_binop(tree, ast.Mult), "Exercise 2 must multiply to work out each answer"


@pytest.mark.task(taskno=2)
def test_exercise2_one_thing_per_line() -> None:
    _assert_one_thing_per_line(2)


# ── Exercise 3 — Countdown ───────────────────────────────────────────────────


@pytest.mark.task(taskno=3)
def test_exercise3_logic() -> None:
    _assert_case(3, _ex.EX006_INPUT_CASES[3])


@pytest.mark.task(taskno=3)
def test_exercise3_construct() -> None:
    assert _has_loop(_ast(3), ast.While), "Exercise 3 must use a while loop"


@pytest.mark.task(taskno=3)
def test_exercise3_one_thing_per_line() -> None:
    _assert_one_thing_per_line(3)


@pytest.mark.task(taskno=3)
def test_exercise3_countdown_from_one() -> None:
    _assert_case(3, _ex.EX006_EDGE_CASES[3][0])


# ── Exercise 4 — Reading average ─────────────────────────────────────────────


@pytest.mark.task(taskno=4)
def test_exercise4_logic() -> None:
    _assert_case(4, _ex.EX006_INPUT_CASES[4])


@pytest.mark.task(taskno=4)
def test_exercise4_construct() -> None:
    tree = _ast(4)
    assert _has_loop(tree, ast.For), "Exercise 4 must use a for loop for the readings"
    assert _has_binop(tree, ast.Div), "Exercise 4 must use / to work out the mean"


@pytest.mark.task(taskno=4)
def test_exercise4_one_thing_per_line() -> None:
    _assert_one_thing_per_line(4)


@pytest.mark.task(taskno=4)
def test_exercise4_fractional_mean() -> None:
    _assert_case(4, _ex.EX006_EDGE_CASES[4][0])


# ── Exercise 5 — Password attempts ───────────────────────────────────────────


@pytest.mark.task(taskno=5)
def test_exercise5_logic() -> None:
    _assert_case(5, _ex.EX006_INPUT_CASES[5])


@pytest.mark.task(taskno=5)
def test_exercise5_construct() -> None:
    tree = _ast(5)
    assert _has_loop(tree, ast.While), "Exercise 5 must use a while loop for the attempts"
    assert _has_boolop(tree, ast.And), (
        "Exercise 5 must combine both stop conditions in one while condition with and"
    )


@pytest.mark.task(taskno=5)
def test_exercise5_one_thing_per_line() -> None:
    _assert_one_thing_per_line(5)


@pytest.mark.task(taskno=5)
@pytest.mark.parametrize(
    "case",
    _ex.EX006_EDGE_CASES[5],
    ids=["three-wrong-attempts", "correct-first-time"],
)
def test_exercise5_edge_cases(case: Ex006InputCase) -> None:
    _assert_case(5, case)


# ── Exercise 6 — Rogue value total ───────────────────────────────────────────


@pytest.mark.task(taskno=6)
def test_exercise6_logic() -> None:
    _assert_case(6, _ex.EX006_INPUT_CASES[6])


@pytest.mark.task(taskno=6)
def test_exercise6_construct() -> None:
    assert _has_loop(_ast(6), ast.While), "Exercise 6 must use a while loop for the rogue value"


@pytest.mark.task(taskno=6)
def test_exercise6_one_thing_per_line() -> None:
    _assert_one_thing_per_line(6)


@pytest.mark.task(taskno=6)
def test_exercise6_rogue_value_first() -> None:
    _assert_case(6, _ex.EX006_EDGE_CASES[6][0])


# ── Exercise 7 — Hottest day ─────────────────────────────────────────────────


@pytest.mark.task(taskno=7)
def test_exercise7_logic() -> None:
    _assert_case(7, _ex.EX006_INPUT_CASES[7])


@pytest.mark.task(taskno=7)
def test_exercise7_construct() -> None:
    tree = _ast(7)
    assert _has_loop(tree, ast.While), "Exercise 7 must use a while loop for the readings"
    assert _if_count(tree) >= 2, (
        "Exercise 7 must test the largest temperature and the hot-day warning "
        "with two if statements inside the loop"
    )


@pytest.mark.task(taskno=7)
def test_exercise7_one_thing_per_line() -> None:
    _assert_one_thing_per_line(7)


@pytest.mark.task(taskno=7)
def test_exercise7_no_hot_days() -> None:
    _assert_case(7, _ex.EX006_EDGE_CASES[7][0])


# ── Exercise 8 — Star triangle ───────────────────────────────────────────────


@pytest.mark.task(taskno=8)
def test_exercise8_logic() -> None:
    _assert_case(8, _ex.EX006_INPUT_CASES[8])


@pytest.mark.task(taskno=8)
def test_exercise8_construct() -> None:
    tree = _ast(8)
    assert _has_loop(tree, ast.For), "Exercise 8 must use a for loop for the rows"
    assert _has_nested_loop(tree), "Exercise 8 must use a loop inside another loop"


@pytest.mark.task(taskno=8)
def test_exercise8_one_thing_per_line() -> None:
    _assert_one_thing_per_line(8)


@pytest.mark.task(taskno=8)
def test_exercise8_single_row() -> None:
    _assert_case(8, _ex.EX006_EDGE_CASES[8][0])


# ── Exercise 9 — Hollow rectangle ────────────────────────────────────────────


@pytest.mark.task(taskno=9)
def test_exercise9_logic() -> None:
    _assert_case(9, _ex.EX006_INPUT_CASES[9])


@pytest.mark.task(taskno=9)
def test_exercise9_construct() -> None:
    tree = _ast(9)
    assert _has_nested_loop(tree), "Exercise 9 must use a loop inside another loop"
    assert _has_boolop(tree, ast.Or), (
        "Exercise 9 must use one if with or to decide whether a position is on the border"
    )


@pytest.mark.task(taskno=9)
def test_exercise9_one_thing_per_line() -> None:
    _assert_one_thing_per_line(9)


@pytest.mark.task(taskno=9)
def test_exercise9_small_rectangle() -> None:
    _assert_case(9, _ex.EX006_EDGE_CASES[9][0])


# ── Exercise 10 — Class marks report ─────────────────────────────────────────


@pytest.mark.task(taskno=10)
def test_exercise10_logic() -> None:
    _assert_case(10, _ex.EX006_INPUT_CASES[10])


@pytest.mark.task(taskno=10)
def test_exercise10_construct() -> None:
    tree = _ast(10)
    assert _has_nested_loop(tree), "Exercise 10 must use a nested loop"
    assert _if_count(tree) >= 1, "Exercise 10 must use a selection statement"
    assert _has_boolop(tree, ast.And) or _has_boolop(tree, ast.Or), (
        "Exercise 10 must use a logical operator (and/or)"
    )
    assert _has_binop(tree, ast.Add), "Exercise 10 must add the marks into a total"
    assert _has_binop(tree, ast.Div), "Exercise 10 must divide the total by the pupil count"


@pytest.mark.task(taskno=10)
def test_exercise10_one_thing_per_line() -> None:
    _assert_one_thing_per_line(10)


@pytest.mark.task(taskno=10)
@pytest.mark.parametrize(
    "case",
    _ex.EX006_EDGE_CASES[10],
    ids=["out-of-range-mark", "no-merits"],
)
def test_exercise10_edge_cases(case: Ex006InputCase) -> None:
    _assert_case(10, case)
