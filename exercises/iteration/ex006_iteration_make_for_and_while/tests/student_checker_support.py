"""Exercise-local student checker definitions for ex006_iteration_make_for_and_while."""
from __future__ import annotations

import ast

from exercise_runtime_support.exercise_framework import extract_tagged_code
from exercise_runtime_support.exercise_test_support import load_exercise_test_module
from exercise_runtime_support.notebook_grader import run_cell_with_input
from exercise_runtime_support.student_checker.checks.base import (
    ExerciseCheckDefinition,
    build_exercise_check,
    exercise_tag,
)

_EXERCISE_KEY = "ex006_iteration_make_for_and_while"
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")
_construct_checks = load_exercise_test_module(_EXERCISE_KEY, "construct_checks")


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


def _check_one_thing_per_line(exercise_no: int) -> list[str]:
    """Verify the part keeps a loop and one thing per line."""
    try:
        code = extract_tagged_code(_EXERCISE_KEY, tag=exercise_tag(exercise_no))
        tree = ast.parse(code)
    except Exception as exc:  # noqa: BLE001 - report student-facing error text
        return [str(exc)]
    if not any(isinstance(node, (ast.For, ast.While)) for node in ast.walk(tree)):
        return ["Use a loop before checking one thing per line."]
    return [
        f"One thing per line: {problem}"
        for problem in _construct_checks.one_thing_per_line_errors(tree)
    ]


CHECKS: list[ExerciseCheckDefinition] = [
    _make_output_check(1, "Star line"),
    build_exercise_check(1, "One thing per line", _check_one_thing_per_line),
    _make_output_check(2, "Times table"),
    build_exercise_check(2, "One thing per line", _check_one_thing_per_line),
    _make_output_check(3, "Countdown"),
    build_exercise_check(3, "One thing per line", _check_one_thing_per_line),
    _make_output_check(4, "Reading average"),
    build_exercise_check(4, "One thing per line", _check_one_thing_per_line),
    _make_output_check(5, "Password attempts"),
    build_exercise_check(5, "One thing per line", _check_one_thing_per_line),
    _make_output_check(6, "Rogue value total"),
    build_exercise_check(6, "One thing per line", _check_one_thing_per_line),
    _make_output_check(7, "Hottest day"),
    build_exercise_check(7, "One thing per line", _check_one_thing_per_line),
    _make_output_check(8, "Star triangle"),
    build_exercise_check(8, "One thing per line", _check_one_thing_per_line),
    _make_output_check(9, "Hollow rectangle"),
    build_exercise_check(9, "One thing per line", _check_one_thing_per_line),
    _make_output_check(10, "Class marks report"),
    build_exercise_check(10, "One thing per line", _check_one_thing_per_line),
]
