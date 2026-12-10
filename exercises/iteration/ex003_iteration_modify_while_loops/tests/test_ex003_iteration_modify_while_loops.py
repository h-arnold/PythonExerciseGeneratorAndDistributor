"""Tests for ex003 iteration modify while loops."""

from __future__ import annotations

import ast

import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    extract_tagged_code,
    resolve_exercise_notebook_path,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

_EXERCISE_KEY = "ex003_iteration_modify_while_loops"
_NOTEBOOK_PATH = resolve_exercise_notebook_path(_EXERCISE_KEY)
ex003 = load_exercise_test_module(_EXERCISE_KEY, "expectations")
construct_checks = load_exercise_test_module(_EXERCISE_KEY, "construct_checks")
Ex003InputCase = ex003.Ex003InputCase
_CACHE = RuntimeCache()


def _tag(exercise_no: int) -> str:
    return f"exercise{exercise_no}"


def _run_static(exercise_no: int) -> str:
    """Execute a non-interactive tagged cell and capture its output."""

    return run_cell_and_capture_output(
        _NOTEBOOK_PATH,
        tag=_tag(exercise_no),
        cache=_CACHE,
    )


def _run_input(exercise_no: int, inputs: list[str]) -> str:
    """Execute an interactive tagged cell with predetermined inputs."""

    return run_cell_with_input(
        _NOTEBOOK_PATH,
        tag=_tag(exercise_no),
        inputs=inputs,
        cache=_CACHE,
    )


def _ast(exercise_no: int) -> ast.Module:
    code = extract_tagged_code(
        _NOTEBOOK_PATH,
        tag=_tag(exercise_no),
        cache=_CACHE,
    )
    return ast.parse(code)


def _assert_output(exercise_no: int, output: str, expected: str) -> None:
    assert output == expected, (
        f"Exercise {exercise_no}: expected exact output {expected!r} but got {output!r}."
    )


def _assert_change(exercise_no: int, tree: ast.AST) -> None:
    """Assert the part made the required value changes and keeps a while loop."""

    change = ex003.EX003_CHANGES[exercise_no]
    assert construct_checks.has_while(tree), (
        f"Exercise {exercise_no} must keep a while loop."
    )
    for text in change["required_text"]:
        assert construct_checks.has_string_containing(tree, text), (
            f"Exercise {exercise_no} must include the new text {text!r}."
        )
    for text in change["forbidden_text"]:
        assert not construct_checks.has_string_containing(tree, text), (
            f"Exercise {exercise_no} must remove the old text {text!r}."
        )
    for value in change["required_ints"]:
        assert construct_checks.has_int_literal(tree, value), (
            f"Exercise {exercise_no} must use the new value {value}."
        )
    for value in change["forbidden_ints"]:
        assert not construct_checks.has_int_literal(tree, value), (
            f"Exercise {exercise_no} must remove the old value {value}."
        )


def _assert_one_thing_per_line(exercise_no: int, tree: ast.AST) -> None:
    assert construct_checks.has_while(tree), (
        f"Exercise {exercise_no} must keep a while loop."
    )
    problems = construct_checks.one_thing_per_line_errors(tree)
    assert not problems, f"Exercise {exercise_no}: {problems[0]}"


# ── Exercise 1 — Countdown to liftoff ────────────────────────────────────────


@pytest.mark.task(taskno=1)
def test_exercise1_logic() -> None:
    _assert_output(1, _run_static(1), ex003.EX003_EXPECTED_OUTPUTS[1])


@pytest.mark.task(taskno=1)
def test_exercise1_construct() -> None:
    _assert_change(1, _ast(1))


@pytest.mark.task(taskno=1)
def test_exercise1_one_thing_per_line() -> None:
    _assert_one_thing_per_line(1, _ast(1))


# ── Exercise 2 — Running total ───────────────────────────────────────────────


@pytest.mark.task(taskno=2)
def test_exercise2_logic() -> None:
    _assert_output(2, _run_static(2), ex003.EX003_EXPECTED_OUTPUTS[2])


@pytest.mark.task(taskno=2)
def test_exercise2_construct() -> None:
    _assert_change(2, _ast(2))


@pytest.mark.task(taskno=2)
def test_exercise2_one_thing_per_line() -> None:
    _assert_one_thing_per_line(2, _ast(2))


# ── Exercise 3 — Double until 100 ────────────────────────────────────────────


@pytest.mark.task(taskno=3)
def test_exercise3_logic() -> None:
    _assert_output(3, _run_static(3), ex003.EX003_EXPECTED_OUTPUTS[3])


@pytest.mark.task(taskno=3)
def test_exercise3_construct() -> None:
    _assert_change(3, _ast(3))


@pytest.mark.task(taskno=3)
def test_exercise3_one_thing_per_line() -> None:
    _assert_one_thing_per_line(3, _ast(3))


# ── Exercise 4 — Warning for high readings ───────────────────────────────────


@pytest.mark.task(taskno=4)
def test_exercise4_logic() -> None:
    output = _run_input(4, list(ex003.EX003_INPUT_CASES[4]["inputs"]))
    _assert_output(4, output, ex003.EX003_INPUT_CASES[4]["expected_output"])


@pytest.mark.task(taskno=4)
def test_exercise4_construct() -> None:
    _assert_change(4, _ast(4))


@pytest.mark.task(taskno=4)
def test_exercise4_one_thing_per_line() -> None:
    _assert_one_thing_per_line(4, _ast(4))


@pytest.mark.parametrize(
    "case",
    ex003.EX003_EDGE_CASES[4],
    ids=lambda case: ",".join(case["inputs"]),
)
@pytest.mark.task(taskno=4)
def test_exercise4_edge_cases(case: Ex003InputCase) -> None:
    """The threshold is strictly above 50, so 50 itself does not warn."""

    output = _run_input(4, case["inputs"])
    assert output == case["expected_output"], (
        f"Exercise 4 with inputs {case['inputs']}: "
        f"expected {case['expected_output']!r} but got {output!r}."
    )


# ── Exercise 5 — More password attempts ──────────────────────────────────────


@pytest.mark.task(taskno=5)
def test_exercise5_logic() -> None:
    output = _run_input(5, list(ex003.EX003_INPUT_CASES[5]["inputs"]))
    _assert_output(5, output, ex003.EX003_INPUT_CASES[5]["expected_output"])


@pytest.mark.task(taskno=5)
def test_exercise5_construct() -> None:
    _assert_change(5, _ast(5))


@pytest.mark.task(taskno=5)
def test_exercise5_one_thing_per_line() -> None:
    _assert_one_thing_per_line(5, _ast(5))


@pytest.mark.parametrize(
    "case",
    ex003.EX003_EDGE_CASES[5],
    ids=lambda case: ",".join(case["inputs"]),
)
@pytest.mark.task(taskno=5)
def test_exercise5_edge_cases(case: Ex003InputCase) -> None:
    """Five wrong attempts exhaust the allowance and are denied."""

    output = _run_input(5, case["inputs"])
    assert output == case["expected_output"], (
        f"Exercise 5 with inputs {case['inputs']}: "
        f"expected {case['expected_output']!r} but got {output!r}."
    )


# ── Exercise 6 — Rogue value total ───────────────────────────────────────────


@pytest.mark.task(taskno=6)
def test_exercise6_logic() -> None:
    output = _run_input(6, list(ex003.EX003_INPUT_CASES[6]["inputs"]))
    _assert_output(6, output, ex003.EX003_INPUT_CASES[6]["expected_output"])


@pytest.mark.task(taskno=6)
def test_exercise6_construct() -> None:
    tree = _ast(6)
    _assert_change(6, tree)
    assert construct_checks.has_int_literal(tree, -1), (
        "Exercise 6 must stop on the rogue value -1."
    )


@pytest.mark.task(taskno=6)
def test_exercise6_one_thing_per_line() -> None:
    _assert_one_thing_per_line(6, _ast(6))


@pytest.mark.parametrize(
    "case",
    ex003.EX003_EDGE_CASES[6],
    ids=lambda case: ",".join(case["inputs"]),
)
@pytest.mark.task(taskno=6)
def test_exercise6_edge_cases(case: Ex003InputCase) -> None:
    """The rogue value is read, tested and never added to the total."""

    output = _run_input(6, case["inputs"])
    assert output == case["expected_output"], (
        f"Exercise 6 with inputs {case['inputs']}: "
        f"expected {case['expected_output']!r} but got {output!r}."
    )


# ── Exercise 7 — Warn before adding ──────────────────────────────────────────


@pytest.mark.task(taskno=7)
def test_exercise7_logic() -> None:
    output = _run_input(7, list(ex003.EX003_INPUT_CASES[7]["inputs"]))
    _assert_output(7, output, ex003.EX003_INPUT_CASES[7]["expected_output"])


@pytest.mark.task(taskno=7)
def test_exercise7_construct() -> None:
    tree = _ast(7)
    _assert_change(7, tree)
    assert construct_checks.has_int_literal(tree, -1), (
        "Exercise 7 must keep the rogue value -1."
    )
    assert construct_checks.has_if_inside_while(tree), (
        "Exercise 7 must warn from an if statement inside the while loop."
    )


@pytest.mark.task(taskno=7)
def test_exercise7_one_thing_per_line() -> None:
    _assert_one_thing_per_line(7, _ast(7))


@pytest.mark.parametrize(
    "case",
    ex003.EX003_EDGE_CASES[7],
    ids=lambda case: ",".join(case["inputs"]),
)
@pytest.mark.task(taskno=7)
def test_exercise7_edge_cases(case: Ex003InputCase) -> None:
    """The warning threshold is strictly above 100, so 100 itself is silent."""

    output = _run_input(7, case["inputs"])
    assert output == case["expected_output"], (
        f"Exercise 7 with inputs {case['inputs']}: "
        f"expected {case['expected_output']!r} but got {output!r}."
    )


# ── Exercise 8 — Count the positive numbers ─────────────────────────────────


@pytest.mark.task(taskno=8)
def test_exercise8_logic() -> None:
    output = _run_input(8, list(ex003.EX003_INPUT_CASES[8]["inputs"]))
    _assert_output(8, output, ex003.EX003_INPUT_CASES[8]["expected_output"])


@pytest.mark.task(taskno=8)
def test_exercise8_construct() -> None:
    tree = _ast(8)
    _assert_change(8, tree)
    assert construct_checks.has_int_literal(tree, -1), (
        "Exercise 8 must stop on the rogue value -1."
    )
    assert construct_checks.has_if_inside_while(tree), (
        "Exercise 8 must test values from an if statement inside the while loop."
    )


@pytest.mark.task(taskno=8)
def test_exercise8_one_thing_per_line() -> None:
    _assert_one_thing_per_line(8, _ast(8))


@pytest.mark.parametrize(
    "case",
    ex003.EX003_EDGE_CASES[8],
    ids=lambda case: ",".join(case["inputs"]),
)
@pytest.mark.task(taskno=8)
def test_exercise8_edge_cases(case: Ex003InputCase) -> None:
    """Zero and negative values are not counted as positive numbers."""

    output = _run_input(8, case["inputs"])
    assert output == case["expected_output"], (
        f"Exercise 8 with inputs {case['inputs']}: "
        f"expected {case['expected_output']!r} but got {output!r}."
    )


# ── Exercise 9 — Mean of the readings ───────────────────────────────────────


@pytest.mark.task(taskno=9)
def test_exercise9_logic() -> None:
    output = _run_input(9, list(ex003.EX003_INPUT_CASES[9]["inputs"]))
    _assert_output(9, output, ex003.EX003_INPUT_CASES[9]["expected_output"])


@pytest.mark.task(taskno=9)
def test_exercise9_construct() -> None:
    tree = _ast(9)
    _assert_change(9, tree)
    assert construct_checks.has_int_literal(tree, -1), (
        "Exercise 9 must stop on the rogue value -1."
    )
    assert construct_checks.has_division(tree), (
        "Exercise 9 must calculate the mean with true division."
    )


@pytest.mark.task(taskno=9)
def test_exercise9_one_thing_per_line() -> None:
    _assert_one_thing_per_line(9, _ast(9))


@pytest.mark.parametrize(
    "case",
    ex003.EX003_EDGE_CASES[9],
    ids=lambda case: ",".join(case["inputs"]),
)
@pytest.mark.task(taskno=9)
def test_exercise9_edge_cases(case: Ex003InputCase) -> None:
    """The mean uses the entered readings and excludes the rogue value."""

    output = _run_input(9, case["inputs"])
    assert output == case["expected_output"], (
        f"Exercise 9 with inputs {case['inputs']}: "
        f"expected {case['expected_output']!r} but got {output!r}."
    )


# ── Exercise 10 — Largest number ────────────────────────────────────────────


@pytest.mark.task(taskno=10)
def test_exercise10_logic() -> None:
    output = _run_input(10, list(ex003.EX003_INPUT_CASES[10]["inputs"]))
    _assert_output(10, output, ex003.EX003_INPUT_CASES[10]["expected_output"])


@pytest.mark.task(taskno=10)
def test_exercise10_construct() -> None:
    tree = _ast(10)
    _assert_change(10, tree)
    assert construct_checks.has_int_literal(tree, -1), (
        "Exercise 10 must stop on the rogue value -1."
    )
    assert construct_checks.has_if_inside_while(tree), (
        "Exercise 10 must compare from an if statement inside the while loop."
    )


@pytest.mark.task(taskno=10)
def test_exercise10_one_thing_per_line() -> None:
    _assert_one_thing_per_line(10, _ast(10))


@pytest.mark.parametrize(
    "case",
    ex003.EX003_EDGE_CASES[10],
    ids=lambda case: ",".join(case["inputs"]),
)
@pytest.mark.task(taskno=10)
def test_exercise10_edge_cases(case: Ex003InputCase) -> None:
    """All-negative input fails if largest is seeded with zero."""

    output = _run_input(10, case["inputs"])
    assert output == case["expected_output"], (
        f"Exercise 10 with inputs {case['inputs']}: "
        f"expected {case['expected_output']!r} but got {output!r}."
    )
