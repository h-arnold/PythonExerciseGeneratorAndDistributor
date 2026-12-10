"""Tests for ex001 subroutines refactor procedures and functions.

This is a refactor exercise: the student notebook already prints the expected
output, so every part combines a behaviour check with the structural condition
the task prescribes. A part whose output is unchanged but whose code was not
refactored fails.
"""

from __future__ import annotations

import ast
from functools import cache
from unittest.mock import patch

import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    exec_tagged_code,
    extract_tagged_code,
    resolve_exercise_notebook_path,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

_EXERCISE_KEY = "ex001_subroutines_refactor_procedures_and_functions"
_NOTEBOOK_PATH = resolve_exercise_notebook_path(_EXERCISE_KEY)
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")
_construct_checks = load_exercise_test_module(_EXERCISE_KEY, "construct_checks")
_CACHE = RuntimeCache()


def _tag(part: int) -> str:
    return f"exercise{part}"


def _expected_shown(part: int) -> str:
    if part in _ex.EX001_EXPECTED_OUTPUTS:
        return _ex.EX001_EXPECTED_OUTPUTS[part]
    return _ex.EX001_INPUT_CASES[part]["expected_output"]


def _shown_output(part: int) -> str:
    if part in _ex.EX001_EXPECTED_OUTPUTS:
        return run_cell_and_capture_output(
            _NOTEBOOK_PATH,
            tag=_tag(part),
            cache=_CACHE,
        )
    case = _ex.EX001_INPUT_CASES[part]
    return run_cell_with_input(
        _NOTEBOOK_PATH,
        tag=_tag(part),
        inputs=list(case["inputs"]),
        cache=_CACHE,
    )


def _alternate_output(part: int) -> str:
    case = _ex.EX001_ALTERNATE_INPUT_CASES[part]
    return run_cell_with_input(
        _NOTEBOOK_PATH,
        tag=_tag(part),
        inputs=list(case["inputs"]),
        cache=_CACHE,
    )


@cache
def _ast(part: int) -> ast.Module:
    code = extract_tagged_code(_NOTEBOOK_PATH, tag=_tag(part), cache=_CACHE)
    return ast.parse(code)


def _assert_structure(part: int) -> None:
    problems = _construct_checks.structure_errors(part, _ast(part))
    assert not problems, f"Exercise {part}: {problems[0]}"


def _assert_shown_output(part: int) -> None:
    assert _shown_output(part) == _expected_shown(part), (
        f"Exercise {part}: the output must not change after refactoring."
    )


def _assert_alternate_output(part: int) -> None:
    # The initial-failure rule applies to every test, so the unseen-input case
    # also requires the refactored structure to exist.
    _assert_structure(part)
    case = _ex.EX001_ALTERNATE_INPUT_CASES[part]
    assert _alternate_output(part) == case["expected_output"], (
        f"Exercise {part}: values must flow through parameters and return values, "
        "not be typed in again."
    )


def _namespace(part: int) -> dict[str, object]:
    """Execute the cell with its shown inputs and return the resulting namespace."""
    case = _ex.EX001_INPUT_CASES[part]
    with patch("builtins.input", side_effect=list(case["inputs"])):
        return exec_tagged_code(_NOTEBOOK_PATH, tag=_tag(part))


# ── Exercise 1 — Stock chart (print_bar procedure) ──────────────────────────


@pytest.mark.task(taskno=1)
def test_exercise1_output_unchanged_and_refactored() -> None:
    _assert_shown_output(1)
    _assert_structure(1)


@pytest.mark.task(taskno=1)
def test_exercise1_structure() -> None:
    _assert_structure(1)


# ── Exercise 2 — Till totals (print_total procedure) ────────────────────────


@pytest.mark.task(taskno=2)
def test_exercise2_output_unchanged_and_refactored() -> None:
    _assert_shown_output(2)
    _assert_structure(2)


@pytest.mark.task(taskno=2)
def test_exercise2_structure() -> None:
    _assert_structure(2)


@pytest.mark.task(taskno=2)
def test_exercise2_unseen_inputs() -> None:
    _assert_alternate_output(2)


# ── Exercise 3 — Room temperatures (print_advice procedure) ─────────────────


@pytest.mark.task(taskno=3)
def test_exercise3_output_unchanged_and_refactored() -> None:
    _assert_shown_output(3)
    _assert_structure(3)


@pytest.mark.task(taskno=3)
def test_exercise3_structure() -> None:
    _assert_structure(3)


@pytest.mark.task(taskno=3)
def test_exercise3_unseen_inputs() -> None:
    _assert_alternate_output(3)


# ── Exercise 4 — Quiz grades (print_grade procedure) ────────────────────────


@pytest.mark.task(taskno=4)
def test_exercise4_output_unchanged_and_refactored() -> None:
    _assert_shown_output(4)
    _assert_structure(4)


@pytest.mark.task(taskno=4)
def test_exercise4_structure() -> None:
    _assert_structure(4)


@pytest.mark.task(taskno=4)
def test_exercise4_unseen_inputs() -> None:
    _assert_alternate_output(4)


# ── Exercise 5 — Fence lengths (read_length function) ───────────────────────


@pytest.mark.task(taskno=5)
def test_exercise5_output_unchanged_and_refactored() -> None:
    _assert_shown_output(5)
    _assert_structure(5)


@pytest.mark.task(taskno=5)
def test_exercise5_structure() -> None:
    _assert_structure(5)


@pytest.mark.task(taskno=5)
def test_exercise5_unseen_inputs() -> None:
    _assert_alternate_output(5)


@pytest.mark.task(taskno=5)
def test_exercise5_read_length_returns_entered_value() -> None:
    namespace = _namespace(5)
    read_length = namespace["read_length"]
    assert callable(read_length)
    with patch("builtins.input", return_value="42"):
        assert read_length() == 42


# ── Exercise 6 — Average temperature (convert_to_fahrenheit function) ───────


@pytest.mark.task(taskno=6)
def test_exercise6_output_unchanged_and_refactored() -> None:
    _assert_shown_output(6)
    _assert_structure(6)


@pytest.mark.task(taskno=6)
def test_exercise6_structure() -> None:
    _assert_structure(6)


@pytest.mark.task(taskno=6)
def test_exercise6_unseen_inputs() -> None:
    _assert_alternate_output(6)


@pytest.mark.task(taskno=6)
def test_exercise6_converts_new_values() -> None:
    namespace = _namespace(6)
    convert = namespace["convert_to_fahrenheit"]
    assert callable(convert)
    assert convert(100) == 212.0
    assert convert(0) == 32.0


# ── Exercise 7 — Calorie counter (calculate_calories function) ──────────────


@pytest.mark.task(taskno=7)
def test_exercise7_output_unchanged_and_refactored() -> None:
    _assert_shown_output(7)
    _assert_structure(7)


@pytest.mark.task(taskno=7)
def test_exercise7_structure() -> None:
    _assert_structure(7)


@pytest.mark.task(taskno=7)
def test_exercise7_unseen_inputs() -> None:
    _assert_alternate_output(7)


@pytest.mark.task(taskno=7)
def test_exercise7_calculates_new_values() -> None:
    namespace = _namespace(7)
    calculate = namespace["calculate_calories"]
    assert callable(calculate)
    assert calculate(10, 7) == 70
    assert calculate(20, 3) == 60


# ── Exercise 8 — Ticket costs (calculate_final_cost function) ───────────────


@pytest.mark.task(taskno=8)
def test_exercise8_output_unchanged_and_refactored() -> None:
    _assert_shown_output(8)
    _assert_structure(8)


@pytest.mark.task(taskno=8)
def test_exercise8_structure() -> None:
    _assert_structure(8)


@pytest.mark.task(taskno=8)
def test_exercise8_unseen_inputs() -> None:
    _assert_alternate_output(8)


@pytest.mark.task(taskno=8)
def test_exercise8_applies_discount_to_new_values() -> None:
    namespace = _namespace(8)
    calculate = namespace["calculate_final_cost"]
    assert callable(calculate)
    assert calculate(4, 15) == 50
    assert calculate(2, 10) == 20


# ── Exercise 9 — Café orders (function and procedure) ───────────────────────


@pytest.mark.task(taskno=9)
def test_exercise9_output_unchanged_and_refactored() -> None:
    _assert_shown_output(9)
    _assert_structure(9)


@pytest.mark.task(taskno=9)
def test_exercise9_structure() -> None:
    _assert_structure(9)


@pytest.mark.task(taskno=9)
def test_exercise9_unseen_inputs() -> None:
    _assert_alternate_output(9)


@pytest.mark.task(taskno=9)
def test_exercise9_calculates_new_order_totals() -> None:
    namespace = _namespace(9)
    calculate = namespace["calculate_order_total"]
    assert callable(calculate)
    assert calculate(7, 3) == 21
    assert calculate(2, 8) == 16


# ── Exercise 10 — Test results (function and procedure) ─────────────────────


@pytest.mark.task(taskno=10)
def test_exercise10_output_unchanged_and_refactored() -> None:
    _assert_shown_output(10)
    _assert_structure(10)


@pytest.mark.task(taskno=10)
def test_exercise10_structure() -> None:
    _assert_structure(10)


@pytest.mark.task(taskno=10)
def test_exercise10_unseen_inputs() -> None:
    _assert_alternate_output(10)


@pytest.mark.task(taskno=10)
def test_exercise10_calculates_new_percentages() -> None:
    namespace = _namespace(10)
    calculate = namespace["calculate_percentage"]
    assert callable(calculate)
    assert calculate(25, 50) == 50.0
    assert calculate(50, 50) == 100.0


# ── Exercise 11 — Gate checks (function and procedure) ──────────────────────


@pytest.mark.task(taskno=11)
def test_exercise11_output_unchanged_and_refactored() -> None:
    _assert_shown_output(11)
    _assert_structure(11)


@pytest.mark.task(taskno=11)
def test_exercise11_structure() -> None:
    _assert_structure(11)


@pytest.mark.task(taskno=11)
def test_exercise11_unseen_inputs() -> None:
    _assert_alternate_output(11)


@pytest.mark.task(taskno=11)
def test_exercise11_is_busy_returns_boolean() -> None:
    namespace = _namespace(11)
    is_busy = namespace["is_busy"]
    assert callable(is_busy)
    assert is_busy(600) is True
    assert is_busy(500) is False


# ── Exercise 12 — Parcel weights (free naming capstone) ─────────────────────


@pytest.mark.task(taskno=12)
def test_exercise12_output_unchanged_and_refactored() -> None:
    _assert_shown_output(12)
    _assert_structure(12)


@pytest.mark.task(taskno=12)
def test_exercise12_structure() -> None:
    _assert_structure(12)


@pytest.mark.task(taskno=12)
def test_exercise12_unseen_inputs() -> None:
    _assert_alternate_output(12)


@pytest.mark.task(taskno=12)
def test_exercise12_function_returns_pounds() -> None:
    function_name = _construct_checks.part12_function_name(_ast(12))
    assert function_name is not None, (
        "Exercise 12 must define exactly one returning function."
    )
    namespace = _namespace(12)
    convert = namespace[function_name]
    assert callable(convert)
    assert convert(10) == 22.0
    assert convert(0) == 0.0
