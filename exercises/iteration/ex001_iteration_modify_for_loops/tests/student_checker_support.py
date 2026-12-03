"""Exercise-local student checker definitions for ex001_iteration_modify_for_loops."""

from __future__ import annotations

from exercise_runtime_support.exercise_test_support import load_exercise_test_module
from exercise_runtime_support.notebook_grader import run_cell_and_capture_output
from exercise_runtime_support.student_checker.checks.base import (
    ExerciseCheckDefinition,
    build_exercise_check,
    exercise_tag,
)

_EXERCISE_KEY = "ex001_iteration_modify_for_loops"
ex001 = load_exercise_test_module(_EXERCISE_KEY, "expectations")


def _check_static_output(exercise_no: int) -> list[str]:
    errors: list[str] = []
    expected = ex001.EX001_EXPECTED_OUTPUTS[exercise_no]
    try:
        output = run_cell_and_capture_output(_EXERCISE_KEY, tag=exercise_tag(exercise_no))
    except Exception as exc:  # noqa: BLE001 — report any runtime failure to the student
        return [f"Exercise {exercise_no}: {exc}"]
    if output != expected:
        errors.append(f"Exercise {exercise_no}: expected '{expected}' but got '{output}'.")
    return errors


def _build_checks() -> list[ExerciseCheckDefinition]:
    checks: list[ExerciseCheckDefinition] = []
    for exercise_no in sorted(ex001.EX001_EXPECTED_OUTPUTS):
        checks.append(build_exercise_check(exercise_no, "Static output", _check_static_output))
    return checks


CHECKS: list[ExerciseCheckDefinition] = _build_checks()
