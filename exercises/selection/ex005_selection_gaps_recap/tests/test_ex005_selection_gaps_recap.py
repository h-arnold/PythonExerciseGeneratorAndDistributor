from __future__ import annotations

import ast

import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    extract_tagged_code,
    resolve_exercise_notebook_path,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

EXERCISE_KEY = "ex005_selection_gaps_recap"
_NOTEBOOK_PATH = resolve_exercise_notebook_path(EXERCISE_KEY)
_CACHE = RuntimeCache()
_ex = load_exercise_test_module(EXERCISE_KEY, "expectations")


def _tag(exercise_no: int) -> str:
    return f"exercise{exercise_no}"


def _as_ast(exercise_no: int) -> ast.AST:
    return ast.parse(
        extract_tagged_code(_NOTEBOOK_PATH, tag=_tag(exercise_no), cache=_CACHE)
    )


def _assigned_names(tree: ast.AST) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    names.add(target.id)
    return names


def _chain_ends_with_else(node: ast.If) -> bool:
    """Return True when an if/elif chain finishes with a real else branch."""
    current = node
    while len(current.orelse) == 1 and isinstance(current.orelse[0], ast.If):
        current = current.orelse[0]
    return bool(current.orelse)


def _has_else(tree: ast.AST) -> bool:
    return any(
        isinstance(node, ast.If) and _chain_ends_with_else(node)
        for node in ast.walk(tree)
    )


def _has_grouped_and_or(tree: ast.AST) -> bool:
    return any(
        isinstance(node, ast.BoolOp)
        and isinstance(node.op, ast.And)
        and any(
            isinstance(value, ast.BoolOp) and isinstance(value.op, ast.Or)
            for value in node.values
        )
        for node in ast.walk(tree)
    )


# ---------------------------------------------------------------------------
# Output behaviour
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("tag", "inputs", "expected"),
    [
        pytest.param(
            _tag(exercise_no),
            case["inputs"],
            case["expected_output"],
            id=_tag(exercise_no),
            marks=pytest.mark.task(taskno=exercise_no),
        )
        for exercise_no, case in sorted(_ex.EX005_INPUT_CASES.items())
    ],
)
def test_default_output(tag: str, inputs: list[str], expected: str) -> None:
    """Each part produces the expected output for its default input."""
    output = run_cell_with_input(_NOTEBOOK_PATH, tag=tag, inputs=inputs, cache=_CACHE)
    assert output.strip() == expected


@pytest.mark.parametrize(
    ("tag", "inputs", "expected"),
    [
        pytest.param(
            _tag(exercise_no),
            case["inputs"],
            case["expected_output"],
            id=f"{_tag(exercise_no)}-case{index}",
            marks=pytest.mark.task(taskno=exercise_no),
        )
        for exercise_no, cases in sorted(_ex.EX005_EDGE_CASES.items())
        for index, case in enumerate(cases, start=1)
    ],
)
def test_edge_output(tag: str, inputs: list[str], expected: str) -> None:
    """Each part also behaves correctly on the other branches of its decision."""
    output = run_cell_with_input(_NOTEBOOK_PATH, tag=tag, inputs=inputs, cache=_CACHE)
    assert output.strip() == expected


# ---------------------------------------------------------------------------
# Construct checks — only where the task explicitly asks for the construct
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "exercise_no",
    [
        pytest.param(n, id=f"exercise{n}", marks=pytest.mark.task(taskno=n))
        for n in range(1, 11)
    ],
)
def test_every_part_ends_with_an_else_branch(exercise_no: int) -> None:
    assert _has_else(_as_ast(exercise_no)), (
        f"exercise{exercise_no} must finish its decision with an else branch"
    )


@pytest.mark.task(taskno=4)
def test_exercise4_defines_pass_and_merit_constants() -> None:
    names = _assigned_names(_as_ast(4))
    assert {"PASS_MARK", "MERIT_MARK"} <= names, (
        "exercise4 must define PASS_MARK and MERIT_MARK"
    )


@pytest.mark.task(taskno=7)
def test_exercise7_uses_not() -> None:
    tree = _as_ast(7)
    assert any(
        isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not)
        for node in ast.walk(tree)
    ), "exercise7 must use not"


@pytest.mark.task(taskno=8)
def test_exercise8_groups_and_with_a_bracketed_or() -> None:
    assert _has_grouped_and_or(_as_ast(8)), (
        "exercise8 must use and with a bracketed or group"
    )


@pytest.mark.task(taskno=9)
def test_exercise9_defines_delivery_constants() -> None:
    names = _assigned_names(_as_ast(9))
    expected = {"FREE_DELIVERY", "HALF_PRICE", "STANDARD"}
    assert expected <= names, f"exercise9 must define constants {sorted(expected)}"


@pytest.mark.task(taskno=10)
def test_exercise10_uses_floor_division_and_grouped_conditions() -> None:
    tree = _as_ast(10)
    assert any(
        isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv)
        for node in ast.walk(tree)
    ), "exercise10 must use // for the discount"
    assert _has_grouped_and_or(tree), (
        "exercise10 must use and with a bracketed or group"
    )
