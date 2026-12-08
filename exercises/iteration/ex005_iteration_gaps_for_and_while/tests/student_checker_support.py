"""Student-checker support for ex005 iteration gaps for and while loops.

Each part has two checks: the exact stdout must match, and the cell must use
the required loop (two loops for the nested-loop parts). Combining both stops
a hard-coded print of the expected text from showing green.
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

_EXERCISE_KEY = "ex005_iteration_gaps_for_and_while"
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")

# Parts whose intended solution nests one loop inside another.
_NESTED_LOOP_PARTS = frozenset({8, 9, 10})


def _compare(output: str, expected: str) -> list[str]:
    if output == expected:
        return []
    return [f"Expected:\n{expected}\n     Got:\n{output}"]


def _loop_count(exercise_no: int) -> int:
    """Return the number of for/while loops in the tagged cell."""
    code = extract_tagged_code(_EXERCISE_KEY, tag=exercise_tag(exercise_no))
    tree = ast.parse(code)
    return sum(isinstance(node, (ast.For, ast.While)) for node in ast.walk(tree))


def _check_output(exercise_no: int) -> list[str]:
    """Verify the cell produces the exact expected stdout for every case."""
    if exercise_no in _ex.EX005_INPUT_CASES:
        cases = [
            _ex.EX005_INPUT_CASES[exercise_no],
            *_ex.EX005_EDGE_CASES.get(exercise_no, []),
        ]
        errors: list[str] = []
        for case in cases:
            try:
                output = run_cell_with_input(
                    _EXERCISE_KEY,
                    tag=exercise_tag(exercise_no),
                    inputs=list(case["inputs"]),
                )
            except Exception as exc:
                errors.append(str(exc))
                continue
            errors.extend(_compare(output, case["expected_output"]))
        return errors

    try:
        output = run_cell_and_capture_output(
            _EXERCISE_KEY,
            tag=exercise_tag(exercise_no),
        )
    except Exception as exc:
        return [str(exc)]
    return _compare(output, _ex.EX005_EXPECTED_OUTPUTS[exercise_no])


def _check_loops(exercise_no: int) -> list[str]:
    """Verify the cell uses at least one loop, or two for nested-loop parts."""
    try:
        loops = _loop_count(exercise_no)
    except Exception as exc:
        return [str(exc)]
    if loops >= (2 if exercise_no in _NESTED_LOOP_PARTS else 1):
        return []
    if exercise_no in _NESTED_LOOP_PARTS:
        return ["Use a loop inside another loop."]
    return ["Use a loop to repeat the work."]


CHECKS: list[ExerciseCheckDefinition] = [
    check
    for exercise_no in range(1, 11)
    for check in (
        build_exercise_check(exercise_no, "Output", _check_output),
        build_exercise_check(
            exercise_no,
            "Nested loops" if exercise_no in _NESTED_LOOP_PARTS else "Loop",
            _check_loops,
        ),
    )
]
