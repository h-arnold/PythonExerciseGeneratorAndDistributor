"""Exercise-local student checker definitions for ex001 refactor subroutines.

This is a refactor exercise: the untouched student notebook already produces the
expected output. Each row therefore requires the prescribed refactored
structure as well as the unchanged output, so the starter code cannot show
🟢 OK.
"""

from __future__ import annotations

import ast

from exercise_runtime_support.exercise_test_support import load_exercise_test_module
from exercise_runtime_support.notebook_grader import (
    extract_tagged_code,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.student_checker.checks.base import (
    ExerciseCheckDefinition,
    build_exercise_check,
    exercise_tag,
)

_EXERCISE_KEY = "ex001_subroutines_refactor_procedures_and_functions"
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")
_construct_checks = load_exercise_test_module(_EXERCISE_KEY, "construct_checks")
Ex001InputCase = _ex.Ex001InputCase


def _compare(output: str, expected: str) -> list[str]:
    if output != expected:
        return [f"Expected: {expected!r}\n     Got: {output!r}"]
    return []


def _ast(exercise_no: int) -> ast.Module | None:
    code = extract_tagged_code(_EXERCISE_KEY, tag=exercise_tag(exercise_no))
    try:
        return ast.parse(code)
    except SyntaxError:
        return None


def _check_case(exercise_no: int, case: Ex001InputCase) -> list[str]:
    try:
        output = run_cell_with_input(
            _EXERCISE_KEY,
            tag=exercise_tag(exercise_no),
            inputs=list(case["inputs"]),
        )
    except Exception as exc:  # noqa: BLE001 - report any runtime failure to the student
        return [str(exc)]
    return _compare(output, case["expected_output"])


def _check_output(exercise_no: int) -> list[str]:
    """Verify the part's unchanged output on the shown and unseen cases."""
    if exercise_no in _ex.EX001_EXPECTED_OUTPUTS:
        try:
            output = run_cell_and_capture_output(
                _EXERCISE_KEY,
                tag=exercise_tag(exercise_no),
            )
        except Exception as exc:  # noqa: BLE001 - report any runtime failure to the student
            return [str(exc)]
        return _compare(output, _ex.EX001_EXPECTED_OUTPUTS[exercise_no])

    errors = _check_case(exercise_no, _ex.EX001_INPUT_CASES[exercise_no])
    alternate = _ex.EX001_ALTERNATE_INPUT_CASES.get(exercise_no)
    if alternate is not None:
        errors.extend(_check_case(exercise_no, alternate))
    return errors


def _check_part(exercise_no: int) -> list[str]:
    """Verify unchanged output and the prescribed refactored structure."""
    errors = _check_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        errors.append("Could not parse the code — check that it is valid Python.")
        return errors
    errors.extend(_construct_checks.structure_errors(exercise_no, tree))
    return errors


# ---------------------------------------------------------------------------
# Public CHECKS list — one combined check per exercise part, in part order.
# ---------------------------------------------------------------------------

CHECKS: list[ExerciseCheckDefinition] = [
    build_exercise_check(
        1, "Correct output and print_bar procedure", _check_part
    ),
    build_exercise_check(
        2, "Correct output and print_total procedure", _check_part
    ),
    build_exercise_check(
        3, "Correct output and print_advice procedure", _check_part
    ),
    build_exercise_check(
        4, "Correct output and print_grade procedure", _check_part
    ),
    build_exercise_check(
        5, "Correct output and read_length function", _check_part
    ),
    build_exercise_check(
        6, "Correct output and convert_to_fahrenheit function", _check_part
    ),
    build_exercise_check(
        7, "Correct output and calculate_calories function", _check_part
    ),
    build_exercise_check(
        8, "Correct output and calculate_final_cost function", _check_part
    ),
    build_exercise_check(
        9, "Correct output and two subroutines", _check_part
    ),
    build_exercise_check(
        10, "Correct output and two subroutines", _check_part
    ),
    build_exercise_check(
        11, "Correct output and two subroutines", _check_part
    ),
    build_exercise_check(
        12, "Correct output and one function + one procedure", _check_part
    ),
]
