"""Tests for ex001 subroutines refactor: procedures and functions.

Refactor grading inverts the usual emphasis: the untouched starter notebook
already prints the expected output, so every behaviour test asserts the
prescribed structure as well as the unchanged output. The structural contract
lives in ``structure.py`` and is shared with ``student_checker_support.py``.
Functions are additionally probed with novel arguments through the executed
namespace, so a refactor that reads the main-code variable instead of its
parameter fails even when the printed output matches.
"""

from __future__ import annotations

import builtins
import contextlib
from io import StringIO
from typing import Any

import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    exec_tagged_code,
    resolve_exercise_notebook_path,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

_EXERCISE_KEY = "ex001_subroutines_refactor_procedures_and_functions"
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")
_structure = load_exercise_test_module(_EXERCISE_KEY, "structure")
_NOTEBOOK_PATH = resolve_exercise_notebook_path(_EXERCISE_KEY)
_CACHE = RuntimeCache()


# ── Helpers ──────────────────────────────────────────────────────────────────


def _tag(exercise_no: int) -> str:
    """Return the notebook tag for exercise *exercise_no*."""
    return f"exercise{exercise_no}"


def _assert_structure(exercise_no: int) -> None:
    """Fail with every structural problem the part still has."""
    issues = _structure.issues_for(exercise_no)
    assert not issues, "\n".join(issues)


def _static_output(exercise_no: int) -> str:
    """Run a part that does not read input and capture its output."""
    return run_cell_and_capture_output(
        _NOTEBOOK_PATH, tag=_tag(exercise_no), cache=_CACHE
    )


def _output_with_inputs(exercise_no: int, inputs: list[str]) -> str:
    """Run an input-driven part with the supplied values and capture its output."""
    return run_cell_with_input(
        _NOTEBOOK_PATH, tag=_tag(exercise_no), inputs=inputs, cache=_CACHE
    )


def _shown_output(exercise_no: int) -> str:
    """Run an input-driven part with the notebook's shown input case."""
    case = _ex.EX001_INPUT_CASES[exercise_no]
    return _output_with_inputs(exercise_no, list(case["inputs"]))


def _namespace(exercise_no: int) -> dict[str, Any]:
    """Execute a part's cell, feeding the shown inputs, and return its namespace."""
    case = _ex.EX001_INPUT_CASES.get(exercise_no)
    inputs = list(case["inputs"]) if case is not None else []
    original_input = builtins.input
    values = iter(inputs)

    def fake_input(prompt: str = "") -> str:
        try:
            return next(values)
        except StopIteration as exc:
            raise RuntimeError(
                f"{_tag(exercise_no)} asked for more input than the test supplies"
            ) from exc

    builtins.input = fake_input
    try:
        with contextlib.redirect_stdout(StringIO()):
            return exec_tagged_code(_NOTEBOOK_PATH, tag=_tag(exercise_no))
    finally:
        builtins.input = original_input


def _assert_procedures_use_parameters(
    exercise_no: int, capsys: pytest.CaptureFixture[str]
) -> None:
    """Call each procedure with novel arguments and compare its printed output."""
    _assert_structure(exercise_no)
    namespace = _namespace(exercise_no)
    capsys.readouterr()
    for name, arguments, expected in _ex.EX001_PROCEDURE_PROBES[exercise_no]:
        procedure = namespace.get(name)
        assert callable(procedure), (
            f"Define the procedure {name} before the main code."
        )
        procedure(*arguments)
        printed = capsys.readouterr().out.rstrip("\n")
        assert printed == expected, (
            f"{name} called with {arguments} printed {printed!r}, "
            f"expected {expected!r} — use the parameter, not the main-code variable."
        )


def _assert_functions_use_parameters(exercise_no: int) -> None:
    """Call each function with novel arguments and compare its return value."""
    _assert_structure(exercise_no)
    namespace = _namespace(exercise_no)
    for name, arguments, expected in _ex.EX001_FUNCTION_PROBES[exercise_no]:
        function = namespace.get(name)
        assert callable(function), (
            f"Define the function {name} before the main code."
        )
        result = function(*arguments)
        assert result == expected, (
            f"{name} called with {arguments} returned {result!r}, "
            f"expected {expected!r} — use the parameter, not the main-code variable."
        )


# ── Exercise 1 — print_greeting procedure ────────────────────────────────────


@pytest.mark.task(taskno=1)
def test_exercise1_output_unchanged_and_refactored() -> None:
    """Exercise 1 keeps the greeting output AND moves the prints into a procedure."""
    _assert_structure(1)
    assert _static_output(1) == _ex.EX001_EXPECTED_OUTPUTS[1]


@pytest.mark.task(taskno=1)
def test_exercise1_structure() -> None:
    """Exercise 1 defines and calls print_greeting(student_name, classroom) once."""
    _assert_structure(1)


@pytest.mark.task(taskno=1)
def test_exercise1_procedure_is_parameterised(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Exercise 1's procedure greets a different student and classroom."""
    _assert_procedures_use_parameters(1, capsys)


# ── Exercise 2 — animal year procedures ──────────────────────────────────────

_EX2_UNSEEN = _ex.EX001_UNSEEN_INPUT_CASES[2]


@pytest.mark.task(taskno=2)
def test_exercise2_output_unchanged_and_refactored() -> None:
    """Exercise 2 keeps the shown output AND calculates inside two procedures."""
    _assert_structure(2)
    assert _shown_output(2) == _ex.EX001_INPUT_CASES[2]["expected_output"]


@pytest.mark.task(taskno=2)
def test_exercise2_output_unchanged_for_a_new_age() -> None:
    """Exercise 2 still works for an odd age, so age // 2 is preserved."""
    _assert_structure(2)
    output = _output_with_inputs(2, list(_EX2_UNSEEN["inputs"]))
    assert output == _EX2_UNSEEN["expected_output"]


@pytest.mark.task(taskno=2)
def test_exercise2_structure() -> None:
    """Exercise 2 works out each animal age inside its own procedure."""
    _assert_structure(2)


@pytest.mark.task(taskno=2)
def test_exercise2_procedures_are_parameterised(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Exercise 2's procedures use their age parameter, not the main-code age."""
    _assert_procedures_use_parameters(2, capsys)


# ── Exercise 3 — times table procedure in a loop ─────────────────────────────


@pytest.mark.task(taskno=3)
def test_exercise3_output_unchanged_and_refactored() -> None:
    """Exercise 3 keeps the times table AND calls the procedure each lap."""
    _assert_structure(3)
    assert _static_output(3) == _ex.EX001_EXPECTED_OUTPUTS[3]


@pytest.mark.task(taskno=3)
def test_exercise3_structure() -> None:
    """Exercise 3 moves the calculation and print into print_times_table_line."""
    _assert_structure(3)


@pytest.mark.task(taskno=3)
def test_exercise3_procedure_is_parameterised(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Exercise 3's procedure prints a different times table line."""
    _assert_procedures_use_parameters(3, capsys)


# ── Exercise 4 — hot and cold procedures ─────────────────────────────────────

_EX4_UNSEEN = _ex.EX001_UNSEEN_INPUT_CASES[4]


@pytest.mark.task(taskno=4)
def test_exercise4_output_unchanged_and_refactored() -> None:
    """Exercise 4 keeps the hot-weather output AND calls a procedure per branch."""
    _assert_structure(4)
    assert _shown_output(4) == _ex.EX001_INPUT_CASES[4]["expected_output"]


@pytest.mark.task(taskno=4)
def test_exercise4_output_unchanged_in_cold_weather() -> None:
    """Exercise 4's else branch still calls print_cold_message."""
    _assert_structure(4)
    output = _output_with_inputs(4, list(_EX4_UNSEEN["inputs"]))
    assert output == _EX4_UNSEEN["expected_output"]


@pytest.mark.task(taskno=4)
def test_exercise4_structure() -> None:
    """Exercise 4 keeps the if / else in main and prints from both procedures."""
    _assert_structure(4)


@pytest.mark.task(taskno=4)
def test_exercise4_procedures_are_parameterised(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Exercise 4's procedures print the temperature line they are given."""
    _assert_procedures_use_parameters(4, capsys)


# ── Exercise 5 — calculate_double function ───────────────────────────────────


@pytest.mark.task(taskno=5)
def test_exercise5_output_unchanged_and_refactored() -> None:
    """Exercise 5 keeps the doubled-number output AND returns it from a function."""
    _assert_structure(5)
    assert _static_output(5) == _ex.EX001_EXPECTED_OUTPUTS[5]


@pytest.mark.task(taskno=5)
def test_exercise5_structure() -> None:
    """Exercise 5 stores calculate_double(number)'s return value before printing."""
    _assert_structure(5)


@pytest.mark.task(taskno=5)
def test_exercise5_function_is_parameterised() -> None:
    """Exercise 5's function doubles the number it is given, not the global."""
    _assert_functions_use_parameters(5)


# ── Exercise 6 — length conversion functions ─────────────────────────────────

_EX6_UNSEEN = _ex.EX001_UNSEEN_INPUT_CASES[6]


@pytest.mark.task(taskno=6)
def test_exercise6_output_unchanged_and_refactored() -> None:
    """Exercise 6 keeps both conversion lines AND returns them from functions."""
    _assert_structure(6)
    assert _shown_output(6) == _ex.EX001_INPUT_CASES[6]["expected_output"]


@pytest.mark.task(taskno=6)
def test_exercise6_output_unchanged_for_a_new_length() -> None:
    """Exercise 6 still converts a different length correctly."""
    _assert_structure(6)
    output = _output_with_inputs(6, list(_EX6_UNSEEN["inputs"]))
    assert output == _EX6_UNSEEN["expected_output"]


@pytest.mark.task(taskno=6)
def test_exercise6_structure() -> None:
    """Exercise 6 works out metres and millimetres in separate functions."""
    _assert_structure(6)


@pytest.mark.task(taskno=6)
def test_exercise6_functions_are_parameterised() -> None:
    """Exercise 6's functions use their length parameter, not the global."""
    _assert_functions_use_parameters(6)


# ── Exercise 7 — calculate_answer in a loop ──────────────────────────────────

_EX7_UNSEEN = _ex.EX001_UNSEEN_INPUT_CASES[7]


@pytest.mark.task(taskno=7)
def test_exercise7_output_unchanged_and_refactored() -> None:
    """Exercise 7 keeps the times table AND calls the function each lap."""
    _assert_structure(7)
    assert _shown_output(7) == _ex.EX001_INPUT_CASES[7]["expected_output"]


@pytest.mark.task(taskno=7)
def test_exercise7_output_unchanged_for_a_new_number() -> None:
    """Exercise 7 still works for a different number."""
    _assert_structure(7)
    output = _output_with_inputs(7, list(_EX7_UNSEEN["inputs"]))
    assert output == _EX7_UNSEEN["expected_output"]


@pytest.mark.task(taskno=7)
def test_exercise7_structure() -> None:
    """Exercise 7 calculates inside calculate_answer and prints in the main loop."""
    _assert_structure(7)


@pytest.mark.task(taskno=7)
def test_exercise7_function_is_parameterised() -> None:
    """Exercise 7's function multiplies the arguments it is given."""
    _assert_functions_use_parameters(7)


# ── Exercise 8 — cinema ticket functions ─────────────────────────────────────

_EX8_UNSEEN = _ex.EX001_UNSEEN_INPUT_CASES[8]


@pytest.mark.task(taskno=8)
def test_exercise8_output_unchanged_and_refactored() -> None:
    """Exercise 8 keeps the child total AND owns each price inside its function."""
    _assert_structure(8)
    assert _shown_output(8) == _ex.EX001_INPUT_CASES[8]["expected_output"]


@pytest.mark.task(taskno=8)
def test_exercise8_output_unchanged_for_an_adult() -> None:
    """Exercise 8's else branch still calls calculate_adult_total."""
    _assert_structure(8)
    output = _output_with_inputs(8, list(_EX8_UNSEEN["inputs"]))
    assert output == _EX8_UNSEEN["expected_output"]


@pytest.mark.task(taskno=8)
def test_exercise8_structure() -> None:
    """Exercise 8 keeps the if / else in main with one function call per branch."""
    _assert_structure(8)


@pytest.mark.task(taskno=8)
def test_exercise8_functions_are_parameterised() -> None:
    """Exercise 8's functions multiply the ticket count they are given."""
    _assert_functions_use_parameters(8)


# ── Exercise 9 — function then procedure ─────────────────────────────────────

_EX9_UNSEEN = _ex.EX001_UNSEEN_INPUT_CASES[9]


@pytest.mark.task(taskno=9)
def test_exercise9_output_unchanged_and_refactored() -> None:
    """Exercise 9 keeps the total output AND splits calculation from printing."""
    _assert_structure(9)
    assert _shown_output(9) == _ex.EX001_INPUT_CASES[9]["expected_output"]


@pytest.mark.task(taskno=9)
def test_exercise9_output_unchanged_for_new_values() -> None:
    """Exercise 9 still totals a different price and quantity."""
    _assert_structure(9)
    output = _output_with_inputs(9, list(_EX9_UNSEEN["inputs"]))
    assert output == _EX9_UNSEEN["expected_output"]


@pytest.mark.task(taskno=9)
def test_exercise9_structure() -> None:
    """Exercise 9 calculates in the function and prints the receipt in the procedure."""
    _assert_structure(9)


@pytest.mark.task(taskno=9)
def test_exercise9_subroutines_are_parameterised(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Exercise 9's function and procedure both use the values they are given."""
    _assert_functions_use_parameters(9)
    _assert_procedures_use_parameters(9, capsys)


# ── Exercise 10 — points function and round procedure in a loop ──────────────

_EX10_UNSEEN = _ex.EX001_UNSEEN_INPUT_CASES[10]


@pytest.mark.task(taskno=10)
def test_exercise10_output_unchanged_and_refactored() -> None:
    """Exercise 10 keeps the round output AND calls both subroutines each lap."""
    _assert_structure(10)
    assert _shown_output(10) == _ex.EX001_INPUT_CASES[10]["expected_output"]


@pytest.mark.task(taskno=10)
def test_exercise10_output_unchanged_for_new_scores() -> None:
    """Exercise 10 still scores three different rounds correctly."""
    _assert_structure(10)
    output = _output_with_inputs(10, list(_EX10_UNSEEN["inputs"]))
    assert output == _EX10_UNSEEN["expected_output"]


@pytest.mark.task(taskno=10)
def test_exercise10_structure() -> None:
    """Exercise 10 calculates points in the function and prints in the procedure."""
    _assert_structure(10)


@pytest.mark.task(taskno=10)
def test_exercise10_subroutines_are_parameterised(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Exercise 10's function and procedure both use the values they are given."""
    _assert_functions_use_parameters(10)
    _assert_procedures_use_parameters(10, capsys)
