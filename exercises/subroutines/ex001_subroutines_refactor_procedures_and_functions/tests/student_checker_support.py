"""Exercise-local student checker definitions for ex001_subroutines_refactor_procedures_and_functions.

Refactor check rows must never go green on the untouched starter notebook,
which already prints the expected output. Each part therefore has two rows:

* the output row also requires the prescribed structure (``structure.py``,
  shared with the pytest suite), so an unchanged cell fails it;
* the parameter row calls the subroutines with values the notebook never uses,
  so a subroutine that reads a main-code variable instead of its parameter is
  reported even when the visible output matches.
"""

from __future__ import annotations

import builtins
import contextlib
from io import StringIO
from typing import Any

from exercise_runtime_support.exercise_framework import (
    exec_tagged_code,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module
from exercise_runtime_support.student_checker.checks.base import (
    ExerciseCheckDefinition,
    build_exercise_check,
    exercise_tag,
)

_EXERCISE_KEY = "ex001_subroutines_refactor_procedures_and_functions"
_PROCEDURE_PARTS = 4
_FUNCTION_PARTS = 8
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")
_structure = load_exercise_test_module(_EXERCISE_KEY, "structure")


# ── Output checks ────────────────────────────────────────────────────────────


def _output_mismatch(expected: str, output: str) -> list[str]:
    """Return the standard expected/got report, or no issues on a match."""
    if output == expected:
        return []
    return [f"Expected: {expected!r}\n     Got: {output!r}"]


def _static_output_issues(exercise_no: int) -> list[str]:
    """Verify a part that does not read input produces the expected output."""
    expected = _ex.EX001_EXPECTED_OUTPUTS[exercise_no]
    try:
        output = run_cell_and_capture_output(
            _EXERCISE_KEY,
            tag=exercise_tag(exercise_no),
        )
    except Exception as exc:  # noqa: BLE001 — report any runtime failure to the student
        return [str(exc)]
    return _output_mismatch(expected, output)


def _input_output_issues(exercise_no: int) -> list[str]:
    """Verify an input-driven part produces the expected transcript."""
    case = _ex.EX001_INPUT_CASES[exercise_no]
    try:
        output = run_cell_with_input(
            _EXERCISE_KEY,
            tag=exercise_tag(exercise_no),
            inputs=list(case["inputs"]),
        )
    except Exception as exc:  # noqa: BLE001 — report any runtime failure to the student
        return [str(exc)]
    return _output_mismatch(case["expected_output"], output)


def _shown_output_issues(exercise_no: int) -> list[str]:
    """Verify the notebook's shown input case (or the static output)."""
    if exercise_no in _ex.EX001_INPUT_CASES:
        return _input_output_issues(exercise_no)
    return _static_output_issues(exercise_no)


# ── Parameter probes ─────────────────────────────────────────────────────────


def _executed_namespace(exercise_no: int) -> tuple[dict[str, Any] | None, list[str]]:
    """Execute the tagged cell with the shown inputs and return its namespace."""
    case = _ex.EX001_INPUT_CASES.get(exercise_no)
    inputs = list(case["inputs"]) if case is not None else []
    original_input = builtins.input
    values = iter(inputs)

    def fake_input(prompt: str = "") -> str:
        try:
            return next(values)
        except StopIteration as exc:
            raise RuntimeError(
                "The cell asked for more input than the checker supplies."
            ) from exc

    builtins.input = fake_input
    try:
        with contextlib.redirect_stdout(StringIO()):
            namespace = exec_tagged_code(
                _EXERCISE_KEY,
                tag=exercise_tag(exercise_no),
            )
    except Exception as exc:  # noqa: BLE001 — report any runtime failure to the student
        return None, [str(exc)]
    finally:
        builtins.input = original_input
    return namespace, []


def _function_probe_issues(exercise_no: int, namespace: dict[str, Any]) -> list[str]:
    """Call each function with novel arguments and compare the return value."""
    issues: list[str] = []
    for name, arguments, expected in _ex.EX001_FUNCTION_PROBES.get(exercise_no, []):
        function = namespace.get(name)
        if not callable(function):
            issues.append(f"Define the function {name} before the main code.")
            continue
        actual = function(*arguments)
        if actual != expected:
            issues.append(
                f"{name} called with {arguments} returned {actual!r}; "
                f"expected {expected!r} — use the parameter, not the main-code variable."
            )
    return issues


def _procedure_probe_issues(exercise_no: int, namespace: dict[str, Any]) -> list[str]:
    """Call each procedure with novel arguments and compare the printed output."""
    issues: list[str] = []
    for name, arguments, expected in _ex.EX001_PROCEDURE_PROBES.get(exercise_no, []):
        procedure = namespace.get(name)
        if not callable(procedure):
            issues.append(f"Define the procedure {name} before the main code.")
            continue
        buffer = StringIO()
        with contextlib.redirect_stdout(buffer):
            procedure(*arguments)
        actual = buffer.getvalue().rstrip("\n")
        if actual != expected:
            issues.append(
                f"{name} called with {arguments} printed {actual!r}; "
                f"expected {expected!r} — use the parameter, not the main-code variable."
            )
    return issues


def _probe_issues(exercise_no: int) -> list[str]:
    """Check the subroutines with novel arguments (structure + parameters)."""
    issues = _structure.issues_for(exercise_no)
    namespace, failures = _executed_namespace(exercise_no)
    if namespace is None:
        return issues + failures
    issues += _function_probe_issues(exercise_no, namespace)
    issues += _procedure_probe_issues(exercise_no, namespace)
    return issues


# ── Combined rows ────────────────────────────────────────────────────────────


def _output_issues(exercise_no: int) -> list[str]:
    """Correct output is only green once the prescribed structure is in place."""
    return _structure.issues_for(exercise_no) + _shown_output_issues(exercise_no)


def _subroutine_word(exercise_no: int) -> str:
    """Return the kind of subroutine the exercise asks students to write."""
    if exercise_no <= _PROCEDURE_PARTS:
        return "procedures"
    if exercise_no <= _FUNCTION_PARTS:
        return "functions"
    return "subroutines"


def _build_checks() -> list[ExerciseCheckDefinition]:
    checks: list[ExerciseCheckDefinition] = []
    for exercise_no in range(1, 11):
        checks.append(
            build_exercise_check(
                exercise_no,
                f"Correct output (and uses the {_subroutine_word(exercise_no)})",
                _output_issues,
            )
        )
        checks.append(
            build_exercise_check(
                exercise_no,
                "Subroutines use their parameters",
                _probe_issues,
            )
        )
    return checks


CHECKS: list[ExerciseCheckDefinition] = _build_checks()
