"""Tests for ex004 iteration debug while loops."""

from __future__ import annotations

import ast
from functools import cache

import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    extract_tagged_code,
    get_explanation_cell,
    resolve_exercise_notebook_path,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_framework.expectations_helpers import (
    is_valid_explanation,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

_EXERCISE_KEY = "ex004_iteration_debug_while_loops"
_NOTEBOOK_PATH = resolve_exercise_notebook_path(_EXERCISE_KEY)
ex004 = load_exercise_test_module(_EXERCISE_KEY, "expectations")
construct_checks = load_exercise_test_module(_EXERCISE_KEY, "construct_checks")
Ex004InputCase = ex004.Ex004InputCase
_CACHE = RuntimeCache()


def _tag(exercise_no: int) -> str:
    return f"exercise{exercise_no}"


def _run(exercise_no: int) -> str:
    return run_cell_and_capture_output(
        _NOTEBOOK_PATH,
        tag=_tag(exercise_no),
        cache=_CACHE,
    )


def _run_with_case(exercise_no: int, case: Ex004InputCase) -> str:
    return run_cell_with_input(
        _NOTEBOOK_PATH,
        tag=_tag(exercise_no),
        inputs=case["inputs"],
        cache=_CACHE,
    )


@cache
def _ast(exercise_no: int) -> ast.Module:
    code = extract_tagged_code(_NOTEBOOK_PATH, tag=_tag(exercise_no), cache=_CACHE)
    return ast.parse(code)


def _check_explanation(exercise_no: int) -> None:
    explanation = get_explanation_cell(
        _NOTEBOOK_PATH,
        tag=f"explanation{exercise_no}",
    )
    assert is_valid_explanation(
        explanation,
        min_length=ex004.EX004_MIN_EXPLANATION_LENGTH,
        placeholder_phrases=ex004.EX004_PLACEHOLDER_PHRASES,
    )


def _assert_one_thing_per_line(exercise_no: int) -> None:
    problems = construct_checks.one_thing_per_line_errors(_ast(exercise_no))
    assert not problems, f"Exercise {exercise_no}: {problems[0]}"


def _loop_body_index(
    loop: ast.While,
    *,
    call: str | None = None,
    assigns: str | None = None,
) -> int | None:
    """Return the index of the first body statement matching *call* or *assigns*."""
    for index, statement in enumerate(loop.body):
        for node in ast.walk(statement):
            if (
                call is not None
                and isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == call
            ):
                return index
            targets: list[ast.AST] = []
            if isinstance(node, ast.Assign):
                targets.extend(node.targets)
            elif isinstance(node, (ast.AugAssign, ast.AnnAssign)):
                targets.append(node.target)
            if assigns is not None and any(
                isinstance(target, ast.Name) and target.id == assigns
                for target in targets
            ):
                return index
    return None


def _prints_inside_while(tree: ast.AST) -> bool:
    """Return True when a while body contains a print() call."""
    return any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "print"
        for loop in construct_checks.while_loops(tree)
        for statement in loop.body
        for node in ast.walk(statement)
    )


def _prints_literal_inside_while(tree: ast.AST, text: str) -> bool:
    """Return True when a while body prints the literal string *text*."""
    return any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "print"
        and node.args
        and isinstance(node.args[0], ast.Constant)
        and node.args[0].value == text
        for loop in construct_checks.while_loops(tree)
        for statement in loop.body
        for node in ast.walk(statement)
    )


def _assert_while_constructs(exercise_no: int) -> ast.Module:
    """Return the parsed cell after checking the while loop can actually run."""
    tree = _ast(exercise_no)
    assert construct_checks.has_while(tree), (
        f"Exercise {exercise_no} must use a while loop"
    )
    holds = construct_checks.while_condition_holds_at_entry(tree)
    assert holds is not False, (
        f"Exercise {exercise_no}'s loop must be able to run at least once"
    )
    return tree


# ── Exercise 1 — Missing colon ──────────────────────────────────────────────


@pytest.mark.task(taskno=1)
def test_exercise1_logic() -> None:
    assert _run(1) == ex004.EX004_EXPECTED_STATIC_OUTPUTS[1]
    _assert_one_thing_per_line(1)


@pytest.mark.task(taskno=1)
def test_exercise1_construct() -> None:
    _assert_while_constructs(1)


@pytest.mark.task(taskno=1)
def test_exercise1_explanation() -> None:
    _check_explanation(1)


# ── Exercise 2 — Finish message outside the loop ────────────────────────────


@pytest.mark.task(taskno=2)
def test_exercise2_logic() -> None:
    assert _run(2) == ex004.EX004_EXPECTED_STATIC_OUTPUTS[2]
    _assert_one_thing_per_line(2)


@pytest.mark.task(taskno=2)
def test_exercise2_construct() -> None:
    tree = _assert_while_constructs(2)
    assert not _prints_literal_inside_while(tree, ex004.EX004_FINISH_MESSAGE), (
        "Exercise 2 must print the finish message once, after the loop"
    )


@pytest.mark.task(taskno=2)
def test_exercise2_explanation() -> None:
    _check_explanation(2)


# ── Exercise 3 — Condition false before the loop starts ─────────────────────


@pytest.mark.task(taskno=3)
def test_exercise3_logic() -> None:
    assert _run(3) == ex004.EX004_EXPECTED_STATIC_OUTPUTS[3]
    _assert_one_thing_per_line(3)


@pytest.mark.task(taskno=3)
def test_exercise3_construct() -> None:
    _assert_while_constructs(3)


@pytest.mark.task(taskno=3)
def test_exercise3_explanation() -> None:
    _check_explanation(3)


# ── Exercise 4 — Print before increasing ─────────────────────────────────────


@pytest.mark.task(taskno=4)
def test_exercise4_logic() -> None:
    assert _run(4) == ex004.EX004_EXPECTED_STATIC_OUTPUTS[4]
    _assert_one_thing_per_line(4)


@pytest.mark.task(taskno=4)
def test_exercise4_construct() -> None:
    tree = _assert_while_constructs(4)
    loop = construct_checks.while_loops(tree)[0]
    print_index = _loop_body_index(loop, call="print")
    update_index = _loop_body_index(loop, assigns="count")
    assert print_index is not None, "Exercise 4 must print the count inside the loop"
    assert update_index is not None, "Exercise 4 must increase the count inside the loop"
    assert print_index < update_index, (
        "Exercise 4 must print the count before it is increased"
    )


@pytest.mark.task(taskno=4)
def test_exercise4_explanation() -> None:
    _check_explanation(4)


# ── Exercise 5 — Rogue value read after the accumulator update ──────────────


@pytest.mark.task(taskno=5)
def test_exercise5_logic() -> None:
    case = ex004.EX004_INPUT_CASES[5]
    assert _run_with_case(5, case) == case["expected_output"]
    _assert_one_thing_per_line(5)


@pytest.mark.task(taskno=5)
def test_exercise5_uses_entered_values() -> None:
    case = ex004.EX004_ALTERNATE_INPUT_CASES[5]
    assert _run_with_case(5, case) == case["expected_output"]


@pytest.mark.task(taskno=5)
def test_exercise5_construct() -> None:
    tree = _assert_while_constructs(5)
    loop = construct_checks.while_loops(tree)[0]
    update_index = _loop_body_index(loop, assigns="total")
    input_index = _loop_body_index(loop, call="input")
    assert update_index is not None, "Exercise 5 must update the total inside the loop"
    assert input_index is not None, "Exercise 5 must read the next number inside the loop"
    assert update_index < input_index, (
        "Exercise 5 must add the current value to the total before reading the next one"
    )


@pytest.mark.task(taskno=5)
def test_exercise5_explanation() -> None:
    _check_explanation(5)


# ── Exercise 6 — Accumulator and print placement ────────────────────────────


@pytest.mark.task(taskno=6)
def test_exercise6_logic() -> None:
    assert _run(6) == ex004.EX004_EXPECTED_STATIC_OUTPUTS[6]
    _assert_one_thing_per_line(6)


@pytest.mark.task(taskno=6)
def test_exercise6_construct() -> None:
    tree = _assert_while_constructs(6)
    assert not construct_checks.resets_constant_inside_while(tree, "total"), (
        "Exercise 6 must initialise the total before the loop, not inside it"
    )
    assert not _prints_inside_while(tree), (
        "Exercise 6 must print the total once, after the loop has finished"
    )


@pytest.mark.task(taskno=6)
def test_exercise6_explanation() -> None:
    _check_explanation(6)


# ── Exercise 7 — Cast and accumulate entered numbers ────────────────────────


@pytest.mark.task(taskno=7)
def test_exercise7_logic() -> None:
    case = ex004.EX004_INPUT_CASES[7]
    assert _run_with_case(7, case) == case["expected_output"]
    _assert_one_thing_per_line(7)


@pytest.mark.task(taskno=7)
def test_exercise7_uses_entered_values() -> None:
    case = ex004.EX004_ALTERNATE_INPUT_CASES[7]
    assert _run_with_case(7, case) == case["expected_output"]


@pytest.mark.task(taskno=7)
def test_exercise7_construct() -> None:
    tree = _assert_while_constructs(7)
    assert construct_checks.uses_int_cast(tree), (
        "Exercise 7 must cast each entered number with int()"
    )
    assert construct_checks.has_accumulator(tree, "total"), (
        "Exercise 7 must add each number to the total instead of replacing it"
    )


@pytest.mark.task(taskno=7)
def test_exercise7_explanation() -> None:
    _check_explanation(7)


# ── Exercise 8 — Inclusive range test with and ──────────────────────────────


@pytest.mark.task(taskno=8)
def test_exercise8_logic() -> None:
    case = ex004.EX004_INPUT_CASES[8]
    assert _run_with_case(8, case) == case["expected_output"]
    _assert_one_thing_per_line(8)


@pytest.mark.task(taskno=8)
def test_exercise8_uses_entered_values() -> None:
    case = ex004.EX004_ALTERNATE_INPUT_CASES[8]
    assert _run_with_case(8, case) == case["expected_output"]


@pytest.mark.task(taskno=8)
def test_exercise8_construct() -> None:
    tree = _assert_while_constructs(8)
    assert construct_checks.condition_uses_and(tree), (
        "Exercise 8 must use and so a number is at least 10 and at most 20"
    )
    assert not construct_checks.resets_constant_inside_while(tree, "medium_count"), (
        "Exercise 8 must initialise the counter before the loop, not inside it"
    )


@pytest.mark.task(taskno=8)
def test_exercise8_explanation() -> None:
    _check_explanation(8)


# ── Exercise 9 — Positive even sentinel total ───────────────────────────────


@pytest.mark.task(taskno=9)
def test_exercise9_logic() -> None:
    case = ex004.EX004_INPUT_CASES[9]
    assert _run_with_case(9, case) == case["expected_output"]
    _assert_one_thing_per_line(9)


@pytest.mark.task(taskno=9)
def test_exercise9_uses_entered_values() -> None:
    case = ex004.EX004_ALTERNATE_INPUT_CASES[9]
    assert _run_with_case(9, case) == case["expected_output"]


@pytest.mark.task(taskno=9)
def test_exercise9_construct() -> None:
    tree = _assert_while_constructs(9)
    assert construct_checks.condition_uses_and(tree), (
        "Exercise 9 must use and so a number is positive and even"
    )
    assert not construct_checks.resets_constant_inside_while(tree, "total"), (
        "Exercise 9 must initialise the total before the loop, not inside it"
    )
    assert construct_checks.has_accumulator(tree, "total"), (
        "Exercise 9 must add each qualifying number to the total"
    )


@pytest.mark.task(taskno=9)
def test_exercise9_explanation() -> None:
    _check_explanation(9)


# ── Exercise 10 — Compound condition with and ───────────────────────────────


@pytest.mark.task(taskno=10)
def test_exercise10_logic() -> None:
    assert _run(10) == ex004.EX004_EXPECTED_STATIC_OUTPUTS[10]
    _assert_one_thing_per_line(10)


@pytest.mark.task(taskno=10)
def test_exercise10_construct() -> None:
    tree = _assert_while_constructs(10)
    assert construct_checks.condition_uses_and(tree), (
        "Exercise 10 must use and so both stopping conditions must be tested"
    )
    doubles_start = construct_checks.initial_value_before_while(tree, "doubles")
    assert doubles_start == ex004.EX004_DOUBLES_START, (
        f"Exercise 10 must start the doubling counter at "
        f"{ex004.EX004_DOUBLES_START} before the loop"
    )


@pytest.mark.task(taskno=10)
def test_exercise10_explanation() -> None:
    _check_explanation(10)
