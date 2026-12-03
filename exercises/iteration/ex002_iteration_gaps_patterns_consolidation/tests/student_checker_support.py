"""Exercise-local student checker definitions for ex002 iteration gaps."""

from __future__ import annotations

from exercise_runtime_support.exercise_test_support import (
    load_exercise_test_module,
)
from exercise_runtime_support.notebook_grader import (
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.student_checker.checks.base import (
    ExerciseCheckDefinition,
    build_exercise_check,
    exercise_tag,
)

_EXERCISE_KEY = "ex002_iteration_gaps_patterns_consolidation"
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")


def _check_static_output(exercise_no: int) -> list[str]:
    """Verify a non-interactive exercise cell produces the correct output."""
    expected = _ex.EX002_EXPECTED_STATIC_OUTPUTS[exercise_no]
    try:
        output = run_cell_and_capture_output(
            _EXERCISE_KEY,
            tag=exercise_tag(exercise_no),
        )
    except Exception as exc:
        return [str(exc)]
    if output.strip() != expected:
        return [f"Expected: {expected!r}\n     Got: {output.strip()!r}"]
    return []


def _check_input_output(exercise_no: int) -> list[str]:
    """Verify an interactive exercise cell produces the correct output."""
    case = _ex.EX002_INPUT_CASES[exercise_no]
    try:
        output = run_cell_with_input(
            _EXERCISE_KEY,
            tag=exercise_tag(exercise_no),
            inputs=case["inputs"],
        )
    except Exception as exc:
        return [str(exc)]
    expected = case["expected_output"]
    if output.strip() != expected:
        return [f"Expected: {expected!r}\n     Got: {output.strip()!r}"]
    return []


CHECKS: list[ExerciseCheckDefinition] = [
    build_exercise_check(1, "Running total", _check_input_output),
    build_exercise_check(2, "Average reading", _check_input_output),
    build_exercise_check(3, "Readings decided by the user", _check_input_output),
    build_exercise_check(4, "Countdown", _check_static_output),
    build_exercise_check(5, "Largest number", _check_input_output),
    build_exercise_check(6, "Reading warning", _check_input_output),
    build_exercise_check(7, "Total and mean", _check_input_output),
    build_exercise_check(8, "Rogue value", _check_input_output),
    build_exercise_check(9, "Star triangle", _check_static_output),
    build_exercise_check(10, "Mean of the higher readings", _check_input_output),
]
