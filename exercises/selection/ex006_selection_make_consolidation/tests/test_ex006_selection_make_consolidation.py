"""Tests for ex006_selection_make_consolidation — Selection Make Consolidation.

Every part is interactive: the cell prints a prompt and then reads a value with
``input()``. Expected transcripts, prompts and input values live in the
exercise-local ``expectations`` module; this file only drives the runtime.

Each part is graded on two criteria:

* **Output** — the exact transcript for the primary case and every extra branch
  case in ``EX006_EDGE_CASES`` (boundaries, full-price paths, exact-full coach,
  three-coach case, decimal area, non-member booking fee, and so on).
* **Construct** — the operators and decision shape the task statement requires
  (constants, arithmetic/search operators, logical operators, and an
  ``if`` / ``elif`` / ``else`` chain).
"""
from __future__ import annotations

import ast
import re
from typing import Any

import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    extract_tagged_code,
    resolve_exercise_notebook_path,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

_EXERCISE_KEY = "ex006_selection_make_consolidation"
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")
_NOTEBOOK_PATH = resolve_exercise_notebook_path(_EXERCISE_KEY)
_CACHE = RuntimeCache()

_CONSTANT_NAME = re.compile(r"^[A-Z][A-Z0-9_]*$")


# ── Case and runtime helpers ────────────────────────────────────────────────


def _tag(exercise_no: int) -> str:
    """Return the cell tag for *exercise_no*."""
    return f"exercise{exercise_no}"


def _cases(exercise_no: int) -> list[dict[str, Any]]:
    """Return the primary case followed by every extra branch case."""
    return [
        _ex.EX006_INPUT_CASES[exercise_no],
        *_ex.EX006_EDGE_CASES.get(exercise_no, []),
    ]


def _case_id(case: dict[str, Any]) -> str:
    """Return a readable pytest id built from the supplied inputs."""
    return ",".join(str(value) for value in case["inputs"])


def _run(exercise_no: int, case: dict[str, Any]) -> str:
    """Execute the tagged cell with the case's deterministic inputs."""
    return run_cell_with_input(
        _NOTEBOOK_PATH,
        tag=_tag(exercise_no),
        inputs=list(case["inputs"]),
        cache=_CACHE,
    )


def _ast(exercise_no: int) -> ast.AST:
    """Parse the tagged cell's source into an AST."""
    return ast.parse(extract_tagged_code(_NOTEBOOK_PATH, tag=_tag(exercise_no), cache=_CACHE))


# ── AST helpers ─────────────────────────────────────────────────────────────


def _has_operator(tree: ast.AST, op_type: type[ast.operator]) -> bool:
    """Return True when a binary or augmented assignment uses *op_type*."""
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, op_type):
            return True
        if isinstance(node, ast.AugAssign) and isinstance(node.op, op_type):
            return True
    return False


def _has_boolop(tree: ast.AST, op_type: type[ast.boolop]) -> bool:
    """Return True when a boolean operation uses *op_type*."""
    return any(
        isinstance(node, ast.BoolOp) and isinstance(node.op, op_type)
        for node in ast.walk(tree)
    )


def _has_unary_not(tree: ast.AST) -> bool:
    """Return True when the code uses the ``not`` operator."""
    return any(
        isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not)
        for node in ast.walk(tree)
    )


def _has_comparison(tree: ast.AST, op_type: type[ast.cmpop]) -> bool:
    """Return True when a comparison uses *op_type* (for example ``ast.Lt``)."""
    return any(
        isinstance(node, ast.Compare) and any(isinstance(op, op_type) for op in node.ops)
        for node in ast.walk(tree)
    )


def _has_call(tree: ast.AST, name: str) -> bool:
    """Return True when the code calls the built-in *name*."""
    return any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == name
        for node in ast.walk(tree)
    )


def _if_count(tree: ast.AST) -> int:
    """Return the number of ``if`` statements (``elif`` counts as one)."""
    return sum(isinstance(node, ast.If) for node in ast.walk(tree))


def _elif_count(tree: ast.AST) -> int:
    """Return the number of ``elif`` branches in the code."""
    total = 0
    for node in ast.walk(tree):
        if not isinstance(node, ast.If):
            continue
        total += sum(
            isinstance(child, ast.If)
            for child in node.orelse
            if len(node.orelse) == 1
        )
    return total


def _has_else(tree: ast.AST) -> bool:
    """Return True when an ``if`` chain ends in an ``else`` branch."""
    for node in ast.walk(tree):
        if not isinstance(node, ast.If) or not node.orelse:
            continue
        if not (len(node.orelse) == 1 and isinstance(node.orelse[0], ast.If)):
            return True
    return False


def _assigned_number(tree: ast.AST, name: str) -> int | float | None:
    """Return the numeric literal assigned to *name*, or None when absent."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            targets = node.targets
            value = node.value
        elif isinstance(node, ast.AnnAssign):
            targets = [node.target]
            value = node.value
        else:
            continue
        if not any(isinstance(target, ast.Name) and target.id == name for target in targets):
            continue
        if (
            isinstance(value, ast.Constant)
            and isinstance(value.value, (int, float))
            and not isinstance(value.value, bool)
        ):
            return value.value
    return None


def _has_upper_case_constant(tree: ast.AST) -> bool:
    """Return True when the code assigns at least one UPPER_CASE constant."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, ast.AnnAssign):
            targets = [node.target]
        else:
            continue
        if any(
            isinstance(target, ast.Name) and _CONSTANT_NAME.match(target.id)
            for target in targets
        ):
            return True
    return False


def _and_groups_or(tree: ast.AST) -> bool:
    """Return True when an ``and`` expression directly brackets an ``or`` group."""
    for node in ast.walk(tree):
        if isinstance(node, ast.BoolOp) and isinstance(node.op, ast.And):
            for value in node.values:
                if isinstance(value, ast.BoolOp) and isinstance(value.op, ast.Or):
                    return True
    return False


# ── Per-part construct checks ───────────────────────────────────────────────
# These follow the constructs each task statement explicitly requires. They are
# deliberately shallow: the branch cases above grade the decision behaviour, so
# these checks only reject code that ignores a named requirement.


def _assert_ex1_construct() -> None:
    tree = _ast(1)
    assert _has_comparison(tree, ast.Lt), "Exercise 1 must check the temperature with <"
    assert _has_else(tree), "Exercise 1 must use if / else"


def _assert_ex2_construct() -> None:
    tree = _ast(2)
    for name, value in (("FULL_PRICE", 8), ("CHILD_PRICE", 5), ("CHILD_MAX_AGE", 12)):
        assert _assigned_number(tree, name) == value, (
            f"Exercise 2 must store {name} = {value}"
        )
    assert _has_comparison(tree, ast.LtE), "Exercise 2 must check the age with <="
    assert _has_else(tree), "Exercise 2 must set the price in an if / else"


def _assert_ex3_construct() -> None:
    tree = _ast(3)
    for name, value in (
        ("DISTINCTION_MARK", 80),
        ("MERIT_MARK", 60),
        ("PASS_MARK", 40),
    ):
        assert _assigned_number(tree, name) == value, (
            f"Exercise 3 must store {name} = {value}"
        )
    assert _elif_count(tree) >= 2, "Exercise 3 must use an if / elif / elif / else chain"
    assert _has_else(tree), "Exercise 3 must finish the chain with else"


def _assert_ex4_construct() -> None:
    tree = _ast(4)
    assert _assigned_number(tree, "MIN_SAFE") == 18, "Exercise 4 must store MIN_SAFE = 18"
    assert _assigned_number(tree, "MAX_SAFE") == 25, "Exercise 4 must store MAX_SAFE = 25"
    assert _has_boolop(tree, ast.And), (
        "Exercise 4 must require both ends of the range with and"
    )
    assert _has_else(tree), "Exercise 4 must finish with an else branch"


def _assert_ex5_construct() -> None:
    tree = _ast(5)
    assert _assigned_number(tree, "CHILD_MAX_AGE") == 5, (
        "Exercise 5 must store CHILD_MAX_AGE = 5"
    )
    assert _assigned_number(tree, "SENIOR_AGE") == 65, (
        "Exercise 5 must store SENIOR_AGE = 65"
    )
    assert _has_boolop(tree, ast.Or), "Exercise 5 must accept either age group with or"
    assert _has_else(tree), "Exercise 5 must finish with an else branch"


def _assert_ex6_construct() -> None:
    tree = _ast(6)
    assert _has_comparison(tree, ast.NotEq), (
        "Exercise 6 must check the shirt colour with !="
    )
    assert _has_unary_not(tree), "Exercise 6 must use not with == for the trainers"
    assert _elif_count(tree) >= 1, "Exercise 6 must use an if / elif / else chain"
    assert _has_else(tree), "Exercise 6 must finish the chain with else"


def _assert_ex7_construct() -> None:
    tree = _ast(7)
    assert _has_upper_case_constant(tree), "Exercise 7 must store the fixed values as constants"
    for op_type, symbol in ((ast.Mult, "*"), (ast.Sub, "-"), (ast.FloorDiv, "//")):
        assert _has_operator(tree, op_type), (
            f"Exercise 7 must calculate the total and discount with {symbol}"
        )
    assert _and_groups_or(tree), (
        "Exercise 7 must bracket the either-or group inside the and condition"
    )
    assert _has_else(tree), "Exercise 7 must choose between the two totals with if / else"


def _assert_ex8_construct() -> None:
    tree = _ast(8)
    assert _has_upper_case_constant(tree), "Exercise 8 must store the coach size as a constant"
    for op_type, symbol in ((ast.Add, "+"), (ast.FloorDiv, "//"), (ast.Mod, "%")):
        assert _has_operator(tree, op_type), (
            f"Exercise 8 must work out the totals with {symbol}"
        )
    assert _elif_count(tree) >= 1, "Exercise 8 must use an if / elif / else chain"
    assert _has_else(tree), "Exercise 8 must finish the chain with else"
    assert _if_count(tree) >= 2, (
        "Exercise 8 needs a separate if for the exactly full last coach"
    )


def _assert_ex9_construct() -> None:
    tree = _ast(9)
    assert _has_call(tree, "float"), "Exercise 9 must read the side length with float()"
    assert _has_operator(tree, ast.Pow), "Exercise 9 must square the side length with **"
    assert _has_call(tree, "round"), "Exercise 9 must round the total cost with round()"
    assert _elif_count(tree) >= 1, "Exercise 9 must band the order with if / elif / else"
    assert _has_else(tree), "Exercise 9 must finish the band chain with else"
    assert _if_count(tree) >= 2, (
        "Exercise 9 needs an if for the discount and a chain for the order band"
    )


def _assert_ex10_construct() -> None:
    tree = _ast(10)
    assert _has_upper_case_constant(tree), "Exercise 10 must store the fixed values as constants"
    for op_type, symbol in ((ast.Mult, "*"), (ast.Add, "+"), (ast.FloorDiv, "//")):
        assert _has_operator(tree, op_type), (
            f"Exercise 10 must work out the booking with {symbol}"
        )
    assert (
        _has_boolop(tree, ast.And) or _has_boolop(tree, ast.Or) or _has_unary_not(tree)
    ), "Exercise 10 must combine checks with a logical operator"
    assert _elif_count(tree) >= 1, "Exercise 10 must band the pass type with if / elif / else"
    assert _has_else(tree), "Exercise 10 must finish the chain with else"


_CONSTRUCT_CHECKS = {
    1: _assert_ex1_construct,
    2: _assert_ex2_construct,
    3: _assert_ex3_construct,
    4: _assert_ex4_construct,
    5: _assert_ex5_construct,
    6: _assert_ex6_construct,
    7: _assert_ex7_construct,
    8: _assert_ex8_construct,
    9: _assert_ex9_construct,
    10: _assert_ex10_construct,
}


# ── Exercise 1 — Cold weather warning ───────────────────────────────────────


@pytest.mark.parametrize("case", _cases(1), ids=_case_id)
@pytest.mark.task(taskno=1)
def test_exercise1_output(case: dict[str, Any]) -> None:
    expected = case["expected_output"]
    output = _run(1, case)
    assert output == expected, (
        f"Exercise 1 with inputs {case['inputs']}: expected {expected!r} but got {output!r}"
    )


@pytest.mark.task(taskno=1)
def test_exercise1_construct() -> None:
    _CONSTRUCT_CHECKS[1]()


# ── Exercise 2 — Cinema child discount ──────────────────────────────────────


@pytest.mark.parametrize("case", _cases(2), ids=_case_id)
@pytest.mark.task(taskno=2)
def test_exercise2_output(case: dict[str, Any]) -> None:
    expected = case["expected_output"]
    output = _run(2, case)
    assert output == expected, (
        f"Exercise 2 with inputs {case['inputs']}: expected {expected!r} but got {output!r}"
    )


@pytest.mark.task(taskno=2)
def test_exercise2_construct() -> None:
    _CONSTRUCT_CHECKS[2]()


# ── Exercise 3 — Exam grade bands ───────────────────────────────────────────


@pytest.mark.parametrize("case", _cases(3), ids=_case_id)
@pytest.mark.task(taskno=3)
def test_exercise3_output(case: dict[str, Any]) -> None:
    expected = case["expected_output"]
    output = _run(3, case)
    assert output == expected, (
        f"Exercise 3 with inputs {case['inputs']}: expected {expected!r} but got {output!r}"
    )


@pytest.mark.task(taskno=3)
def test_exercise3_construct() -> None:
    _CONSTRUCT_CHECKS[3]()


# ── Exercise 4 — Safe temperature range ─────────────────────────────────────


@pytest.mark.parametrize("case", _cases(4), ids=_case_id)
@pytest.mark.task(taskno=4)
def test_exercise4_output(case: dict[str, Any]) -> None:
    expected = case["expected_output"]
    output = _run(4, case)
    assert output == expected, (
        f"Exercise 4 with inputs {case['inputs']}: expected {expected!r} but got {output!r}"
    )


@pytest.mark.task(taskno=4)
def test_exercise4_construct() -> None:
    _CONSTRUCT_CHECKS[4]()


# ── Exercise 5 — Museum free entry ──────────────────────────────────────────


@pytest.mark.parametrize("case", _cases(5), ids=_case_id)
@pytest.mark.task(taskno=5)
def test_exercise5_output(case: dict[str, Any]) -> None:
    expected = case["expected_output"]
    output = _run(5, case)
    assert output == expected, (
        f"Exercise 5 with inputs {case['inputs']}: expected {expected!r} but got {output!r}"
    )


@pytest.mark.task(taskno=5)
def test_exercise5_construct() -> None:
    _CONSTRUCT_CHECKS[5]()


# ── Exercise 6 — Uniform check ──────────────────────────────────────────────


@pytest.mark.parametrize("case", _cases(6), ids=_case_id)
@pytest.mark.task(taskno=6)
def test_exercise6_output(case: dict[str, Any]) -> None:
    expected = case["expected_output"]
    output = _run(6, case)
    assert output == expected, (
        f"Exercise 6 with inputs {case['inputs']}: expected {expected!r} but got {output!r}"
    )


@pytest.mark.task(taskno=6)
def test_exercise6_construct() -> None:
    _CONSTRUCT_CHECKS[6]()


# ── Exercise 7 — Shop discount ──────────────────────────────────────────────


@pytest.mark.parametrize("case", _cases(7), ids=_case_id)
@pytest.mark.task(taskno=7)
def test_exercise7_output(case: dict[str, Any]) -> None:
    expected = case["expected_output"]
    output = _run(7, case)
    assert output == expected, (
        f"Exercise 7 with inputs {case['inputs']}: expected {expected!r} but got {output!r}"
    )


@pytest.mark.task(taskno=7)
def test_exercise7_construct() -> None:
    _CONSTRUCT_CHECKS[7]()


# ── Exercise 8 — Coach trip ─────────────────────────────────────────────────


@pytest.mark.parametrize("case", _cases(8), ids=_case_id)
@pytest.mark.task(taskno=8)
def test_exercise8_output(case: dict[str, Any]) -> None:
    expected = case["expected_output"]
    output = _run(8, case)
    assert output == expected, (
        f"Exercise 8 with inputs {case['inputs']}: expected {expected!r} but got {output!r}"
    )


@pytest.mark.task(taskno=8)
def test_exercise8_construct() -> None:
    _CONSTRUCT_CHECKS[8]()


# ── Exercise 9 — Garden turf order ──────────────────────────────────────────


@pytest.mark.parametrize("case", _cases(9), ids=_case_id)
@pytest.mark.task(taskno=9)
def test_exercise9_output(case: dict[str, Any]) -> None:
    expected = case["expected_output"]
    output = _run(9, case)
    assert output == expected, (
        f"Exercise 9 with inputs {case['inputs']}: expected {expected!r} but got {output!r}"
    )


@pytest.mark.task(taskno=9)
def test_exercise9_construct() -> None:
    _CONSTRUCT_CHECKS[9]()


# ── Exercise 10 — Leisure centre booking ────────────────────────────────────


@pytest.mark.parametrize("case", _cases(10), ids=_case_id)
@pytest.mark.task(taskno=10)
def test_exercise10_output(case: dict[str, Any]) -> None:
    expected = case["expected_output"]
    output = _run(10, case)
    assert output == expected, (
        f"Exercise 10 with inputs {case['inputs']}: expected {expected!r} but got {output!r}"
    )


@pytest.mark.task(taskno=10)
def test_exercise10_construct() -> None:
    _CONSTRUCT_CHECKS[10]()
