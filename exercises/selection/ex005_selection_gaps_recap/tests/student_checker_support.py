"""Exercise-local student checker definitions for ex005_selection_gaps_recap."""
from __future__ import annotations

from exercise_runtime_support.exercise_test_support import load_exercise_test_module
from exercise_runtime_support.notebook_grader import run_cell_with_input
from exercise_runtime_support.student_checker.checks.base import (
    ExerciseCheckDefinition,
    build_exercise_check,
    exercise_tag,
)

_EXERCISE_KEY = "ex005_selection_gaps_recap"
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")


def _check_input_output(exercise_no: int) -> list[str]:
    """Verify an interactive exercise cell produces the correct output."""
    case = _ex.EX005_INPUT_CASES[exercise_no]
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
        return [
            f"Expected: {expected!r}\n"
            f"     Got: {output.strip()!r}"
        ]
    return []


def _make_output_check(exercise_no: int, title: str) -> ExerciseCheckDefinition:
    """Build an output-verification check for the given exercise."""
    return build_exercise_check(exercise_no, title, _check_input_output)


CHECKS: list[ExerciseCheckDefinition] = [
    _make_output_check(1, "Quiz answer"),
    _make_output_check(2, "Heat warning"),
    _make_output_check(3, "PIN check"),
    _make_output_check(4, "Pass or merit"),
    _make_output_check(5, "Cinema entry"),
    _make_output_check(6, "Free museum entry"),
    _make_output_check(7, "Homework check"),
    _make_output_check(8, "Member discount"),
    _make_output_check(9, "Delivery charges"),
    _make_output_check(10, "Sports club membership"),
]
