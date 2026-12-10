"""Tests for ex005 iteration gaps for and while loops.

Every part must produce the exact expected stdout *and* repeat its work with
a loop, so a hard-coded print of the expected text cannot pass. Parts 8-10
use a loop inside another loop and therefore require at least two loop nodes.
"""

from __future__ import annotations

import ast

import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    extract_tagged_code,
    resolve_exercise_notebook_path,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

_EXERCISE_KEY = "ex005_iteration_gaps_for_and_while"
_NOTEBOOK_PATH = resolve_exercise_notebook_path(_EXERCISE_KEY)
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")
Ex005InputCase = _ex.Ex005InputCase
_CACHE = RuntimeCache()

# Parts whose intended solution nests one loop inside another.
_NESTED_LOOP_PARTS = frozenset({8, 9, 10})


def _tag(exercise_no: int) -> str:
    return f"exercise{exercise_no}"


def _ast(exercise_no: int) -> ast.Module:
    code = extract_tagged_code(_NOTEBOOK_PATH, tag=_tag(exercise_no), cache=_CACHE)
    return ast.parse(code)


def _loop_count(exercise_no: int) -> int:
    """Return the number of for/while loops in the tagged cell."""
    return sum(
        isinstance(node, (ast.For, ast.While)) for node in ast.walk(_ast(exercise_no))
    )


def _run_static(exercise_no: int) -> str:
    return run_cell_and_capture_output(
        _NOTEBOOK_PATH,
        tag=_tag(exercise_no),
        cache=_CACHE,
    )


def _run_input(exercise_no: int, inputs: list[str]) -> str:
    return run_cell_with_input(
        _NOTEBOOK_PATH,
        tag=_tag(exercise_no),
        inputs=inputs,
        cache=_CACHE,
    )


def _assert_has_loop(exercise_no: int) -> None:
    assert _loop_count(exercise_no) >= 1, (
        f"Exercise {exercise_no} must use a loop to repeat the work"
    )


def _assert_has_nested_loops(exercise_no: int) -> None:
    assert _loop_count(exercise_no) >= 2, (
        f"Exercise {exercise_no} must use a loop inside another loop"
    )


# ── Exercise 1 — Count to five ───────────────────────────────────────────────


@pytest.mark.task(taskno=1)
def test_exercise1_logic() -> None:
    assert _run_static(1) == _ex.EX005_EXPECTED_OUTPUTS[1]


@pytest.mark.task(taskno=1)
def test_exercise1_construct() -> None:
    _assert_has_loop(1)


# ── Exercise 2 — Output the total ────────────────────────────────────────────


@pytest.mark.task(taskno=2)
def test_exercise2_logic() -> None:
    assert _run_static(2) == _ex.EX005_EXPECTED_OUTPUTS[2]


@pytest.mark.task(taskno=2)
def test_exercise2_construct() -> None:
    _assert_has_loop(2)


# ── Exercise 3 — Count down in twos ──────────────────────────────────────────


@pytest.mark.task(taskno=3)
def test_exercise3_logic() -> None:
    assert _run_static(3) == _ex.EX005_EXPECTED_OUTPUTS[3]


@pytest.mark.task(taskno=3)
def test_exercise3_construct() -> None:
    _assert_has_loop(3)


# ── Exercise 4 — Output the mean ─────────────────────────────────────────────


@pytest.mark.task(taskno=4)
def test_exercise4_logic() -> None:
    case = _ex.EX005_INPUT_CASES[4]
    assert _run_input(4, list(case["inputs"])) == case["expected_output"]


@pytest.mark.task(taskno=4)
def test_exercise4_construct() -> None:
    _assert_has_loop(4)


# ── Exercise 5 — Countdown ───────────────────────────────────────────────────


@pytest.mark.task(taskno=5)
def test_exercise5_logic() -> None:
    assert _run_static(5) == _ex.EX005_EXPECTED_OUTPUTS[5]


@pytest.mark.task(taskno=5)
def test_exercise5_construct() -> None:
    _assert_has_loop(5)


# ── Exercise 6 — Three password attempts ─────────────────────────────────────


@pytest.mark.task(taskno=6)
def test_exercise6_logic() -> None:
    case = _ex.EX005_INPUT_CASES[6]
    assert _run_input(6, list(case["inputs"])) == case["expected_output"]


@pytest.mark.task(taskno=6)
def test_exercise6_construct() -> None:
    _assert_has_loop(6)


@pytest.mark.task(taskno=6)
@pytest.mark.parametrize(
    "case",
    _ex.EX005_EDGE_CASES[6],
    ids=["correct-first", "correct-second"],
)
def test_exercise6_edge_cases(case: Ex005InputCase) -> None:
    # The correct-first case already prints the right text in the starter
    # scaffold, so also require the retry loop before accepting it.
    _assert_has_loop(6)
    assert _run_input(6, list(case["inputs"])) == case["expected_output"]


# ── Exercise 7 — Running total with a rogue value ────────────────────────────


@pytest.mark.task(taskno=7)
def test_exercise7_logic() -> None:
    case = _ex.EX005_INPUT_CASES[7]
    assert _run_input(7, list(case["inputs"])) == case["expected_output"]


@pytest.mark.task(taskno=7)
def test_exercise7_construct() -> None:
    _assert_has_loop(7)


@pytest.mark.task(taskno=7)
@pytest.mark.parametrize(
    "case",
    _ex.EX005_EDGE_CASES[7],
    ids=["rogue-value-only", "warning-boundary"],
)
def test_exercise7_edge_cases(case: Ex005InputCase) -> None:
    assert _run_input(7, list(case["inputs"])) == case["expected_output"]


# ── Exercise 8 — Star triangle ───────────────────────────────────────────────


@pytest.mark.task(taskno=8)
def test_exercise8_logic() -> None:
    assert _run_static(8) == _ex.EX005_EXPECTED_OUTPUTS[8]


@pytest.mark.task(taskno=8)
def test_exercise8_construct() -> None:
    _assert_has_nested_loops(8)


# ── Exercise 9 — Even or odd table ───────────────────────────────────────────


@pytest.mark.task(taskno=9)
def test_exercise9_logic() -> None:
    assert _run_static(9) == _ex.EX005_EXPECTED_OUTPUTS[9]


@pytest.mark.task(taskno=9)
def test_exercise9_construct() -> None:
    _assert_has_nested_loops(9)


# ── Exercise 10 — Hollow bunting ─────────────────────────────────────────────


@pytest.mark.task(taskno=10)
def test_exercise10_logic() -> None:
    assert _run_static(10) == _ex.EX005_EXPECTED_OUTPUTS[10]


@pytest.mark.task(taskno=10)
def test_exercise10_construct() -> None:
    _assert_has_nested_loops(10)
