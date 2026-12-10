"""Student-checker support for ex003_iteration_modify_while_loops."""

from __future__ import annotations

import ast

from exercise_runtime_support.exercise_framework import (
    extract_tagged_code,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module
from exercise_runtime_support.student_checker.checks.base import (
    ExerciseCheckDefinition,
    build_exercise_check,
    exercise_tag,
)

_EXERCISE_KEY = "ex003_iteration_modify_while_loops"
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")
_construct_checks = load_exercise_test_module(_EXERCISE_KEY, "construct_checks")


def _check_output(exercise_no: int) -> list[str]:
    """Verify the part produces the expected output transcript."""

    try:
        case = _ex.EX003_INPUT_CASES.get(exercise_no)
        if case is None:
            output = run_cell_and_capture_output(
                _EXERCISE_KEY,
                tag=exercise_tag(exercise_no),
            )
            expected = _ex.EX003_EXPECTED_OUTPUTS[exercise_no]
        else:
            output = run_cell_with_input(
                _EXERCISE_KEY,
                tag=exercise_tag(exercise_no),
                inputs=case["inputs"],
            )
            expected = case["expected_output"]
    except Exception as exc:
        return [str(exc)]

    if output != expected:
        return [f"Expected: {expected!r}\n     Got: {output!r}"]
    return []


def _check_one_thing_per_line(exercise_no: int) -> list[str]:
    """Verify the part keeps a while loop and one thing per line."""

    try:
        code = extract_tagged_code(
            _EXERCISE_KEY,
            tag=exercise_tag(exercise_no),
        )
        tree = ast.parse(code)
    except Exception as exc:
        return [str(exc)]

    if not _construct_checks.has_while(tree):
        return ["Keep the while loop for this part."]
    return [
        f"One thing per line: {problem}"
        for problem in _construct_checks.one_thing_per_line_errors(tree)
    ]


CHECKS: list[ExerciseCheckDefinition] = [
    build_exercise_check(1, "Output", _check_output),
    build_exercise_check(1, "One thing per line", _check_one_thing_per_line),
    build_exercise_check(2, "Output", _check_output),
    build_exercise_check(2, "One thing per line", _check_one_thing_per_line),
    build_exercise_check(3, "Output", _check_output),
    build_exercise_check(3, "One thing per line", _check_one_thing_per_line),
    build_exercise_check(4, "Output", _check_output),
    build_exercise_check(4, "One thing per line", _check_one_thing_per_line),
    build_exercise_check(5, "Output", _check_output),
    build_exercise_check(5, "One thing per line", _check_one_thing_per_line),
    build_exercise_check(6, "Output", _check_output),
    build_exercise_check(6, "One thing per line", _check_one_thing_per_line),
    build_exercise_check(7, "Output", _check_output),
    build_exercise_check(7, "One thing per line", _check_one_thing_per_line),
    build_exercise_check(8, "Output", _check_output),
    build_exercise_check(8, "One thing per line", _check_one_thing_per_line),
    build_exercise_check(9, "Output", _check_output),
    build_exercise_check(9, "One thing per line", _check_one_thing_per_line),
    build_exercise_check(10, "Output", _check_output),
    build_exercise_check(10, "One thing per line", _check_one_thing_per_line),
]
