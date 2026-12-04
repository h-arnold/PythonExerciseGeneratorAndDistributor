"""Exercise-local student checker definitions for ex006_selection_make_consolidation."""
from __future__ import annotations

from exercise_runtime_support.exercise_test_support import load_exercise_test_module
from exercise_runtime_support.notebook_grader import run_cell_with_input
from exercise_runtime_support.student_checker.checks.base import (
    ExerciseCheckDefinition,
    build_exercise_check,
    exercise_tag,
)

_EXERCISE_KEY = "ex006_selection_make_consolidation"
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")


def _check_input_output(exercise_no: int) -> list[str]:
    """Verify an interactive exercise cell produces the correct output."""
    primary = _ex.EX006_INPUT_CASES[exercise_no]
    cases = [primary, *_ex.EX006_EDGE_CASES.get(exercise_no, [])]
    for case in cases:
        try:
            output = run_cell_with_input(
                _EXERCISE_KEY,
                tag=exercise_tag(exercise_no),
                inputs=case["inputs"],
            )
        except Exception as exc:  # noqa: BLE001 - report student-facing error text
            return [str(exc)]
        expected = case["expected_output"]
        if output != expected:
            return [
                f"Inputs: {case['inputs']}\n"
                f"Expected: {expected!r}\n"
                f"     Got: {output!r}"
            ]
    return []


def _make_output_check(exercise_no: int, title: str) -> ExerciseCheckDefinition:
    """Build an output-verification check for the given exercise."""
    return build_exercise_check(exercise_no, title, _check_input_output)


CHECKS: list[ExerciseCheckDefinition] = [
    _make_output_check(1, "Cold weather warning"),
    _make_output_check(2, "Cinema child discount"),
    _make_output_check(3, "Exam grade bands"),
    _make_output_check(4, "Safe temperature range"),
    _make_output_check(5, "Museum free entry"),
    _make_output_check(6, "Uniform check"),
    _make_output_check(7, "Shop discount"),
    _make_output_check(8, "Coach trip"),
    _make_output_check(9, "Garden turf order"),
    _make_output_check(10, "Leisure centre booking"),
]
