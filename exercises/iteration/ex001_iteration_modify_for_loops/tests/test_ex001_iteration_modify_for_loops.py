"""Tests for ex001 iteration modify for loops."""

from __future__ import annotations

import ast
import operator
from collections.abc import Callable
from typing import TypeGuard

import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    extract_tagged_code,
    run_cell_and_capture_output,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

_EXERCISE_KEY = "ex001_iteration_modify_for_loops"
ex001 = load_exercise_test_module(_EXERCISE_KEY, "expectations")
_CACHE = RuntimeCache()

_INT_OPS: dict[type[ast.operator], Callable[[int, int], int]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.FloorDiv: operator.floordiv,
}
_STEP_ARG_COUNT = 3
_STEP_OF_TWO = 2


def _tag(exercise_no: int) -> str:
    return f"exercise{exercise_no}"


def _run(exercise_no: int) -> str:
    return run_cell_and_capture_output(
        _EXERCISE_KEY,
        tag=_tag(exercise_no),
        cache=_CACHE,
    )


def _ast(exercise_no: int) -> ast.Module:
    code = extract_tagged_code(
        _EXERCISE_KEY,
        tag=_tag(exercise_no),
        cache=_CACHE,
    )
    return ast.parse(code)


# ── AST helpers ──────────────────────────────────────────────────────────────


def _has_for(tree: ast.AST) -> bool:
    """Return True when the AST contains a for loop."""
    return any(isinstance(node, ast.For) for node in ast.walk(tree))


def _has_int_constant(tree: ast.AST, value: int) -> bool:
    """Return True when the AST contains the integer constant *value*."""
    return any(
        isinstance(node, ast.Constant)
        and isinstance(node.value, int)
        and not isinstance(node.value, bool)
        and node.value == value
        for node in ast.walk(tree)
    )


def _string_constants(tree: ast.AST) -> set[str]:
    """Return every string constant in the AST."""
    return {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }


def _has_string_containing(tree: ast.AST, text: str) -> bool:
    """Return True when a string constant in the AST contains *text*."""
    return any(text in value for value in _string_constants(tree))


def _literal_int(node: ast.AST) -> int | None:
    """Return the value of a constant integer expression, or None."""
    if (
        isinstance(node, ast.Constant)
        and isinstance(node.value, int)
        and not isinstance(node.value, bool)
    ):
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        operand = _literal_int(node.operand)
        if operand is not None:
            return -operand if isinstance(node.op, ast.USub) else operand
    elif isinstance(node, ast.BinOp) and type(node.op) in _INT_OPS:
        left = _literal_int(node.left)
        right = _literal_int(node.right)
        if left is not None and right is not None:
            try:
                return _INT_OPS[type(node.op)](left, right)
            except ZeroDivisionError:
                return None
    return None


def _range_length(node: ast.AST) -> int | None:
    """Return the iteration count of a literal range() call, or None."""
    if not (
        isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "range"
    ):
        return None
    arguments: list[int] = []
    for argument in node.args:
        value = _literal_int(argument)
        if value is None:
            return None
        arguments.append(value)
    try:
        match arguments:
            case [stop]:
                return len(range(stop))
            case [start, stop]:
                return len(range(start, stop))
            case [start, stop, step]:
                return len(range(start, stop, step))
            case _:
                return None
    except (TypeError, ValueError):
        return None


def _for_range_lengths(tree: ast.AST) -> set[int]:
    """Return the literal iteration counts of every for loop driven by range()."""
    lengths: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.For):
            length = _range_length(node.iter)
            if length is not None:
                lengths.add(length)
    return lengths


def _is_range_call(node: ast.AST) -> TypeGuard[ast.Call]:
    """Return True when *node* is a range(...) call."""
    return (
        isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "range"
    )


def _for_uses_range(tree: ast.AST) -> bool:
    """Return True when a for loop iterates directly over a range() call."""
    return any(isinstance(node, ast.For) and _is_range_call(node.iter) for node in ast.walk(tree))


def _has_step_two_range(tree: ast.AST) -> bool:
    """Return True when a for loop steps through every other value with range()."""
    for node in ast.walk(tree):
        if not isinstance(node, ast.For):
            continue
        iter_call = node.iter
        if not _is_range_call(iter_call):
            continue
        if len(iter_call.args) != _STEP_ARG_COUNT:
            continue
        if _literal_int(iter_call.args[_STEP_ARG_COUNT - 1]) == _STEP_OF_TWO:
            return True
    return False


def _has_if_inside_for(tree: ast.AST) -> bool:
    """Return True when a for loop body contains an if statement."""
    for loop in (node for node in ast.walk(tree) if isinstance(node, ast.For)):
        for statement in loop.body:
            if any(isinstance(child, ast.If) for child in ast.walk(statement)):
                return True
    return False


def _has_nested_for(tree: ast.AST) -> bool:
    """Return True when a for loop contains another for loop."""
    for outer in (node for node in ast.walk(tree) if isinstance(node, ast.For)):
        for statement in outer.body:
            if any(isinstance(child, ast.For) for child in ast.walk(statement)):
                return True
    return False


def _has_accumulator(tree: ast.AST) -> bool:
    """Return True when a loop body accumulates into one of its own variables."""
    for loop in (node for node in ast.walk(tree) if isinstance(node, ast.For)):
        for statement in loop.body:
            for node in ast.walk(statement):
                if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Add):
                    return True
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name) and any(
                            isinstance(child, ast.Name) and child.id == target.id
                            for child in ast.walk(node.value)
                        ):
                            return True
    return False


def _is_print_call(node: ast.AST) -> TypeGuard[ast.Call]:
    """Return True when *node* is a print(...) call expression."""
    return (
        isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print"
    )


def _constant_string(node: ast.AST) -> str | None:
    """Return the value of a constant string expression, or None."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr):
        parts: list[str] = []
        for value in node.values:
            if not isinstance(value, ast.Constant):
                return None
            const_value = value.value
            if not isinstance(const_value, str):
                return None
            parts.append(const_value)
        return "".join(parts)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left = _constant_string(node.left)
        right = _constant_string(node.right)
        if left is not None and right is not None:
            return left + right
    return None


def _string_values(
    node: ast.AST,
    assigned: dict[str, set[str]] | None = None,
) -> set[str]:
    """Return candidate string values an expression could produce."""
    assigned = assigned or {}
    literal = _constant_string(node)
    if literal is not None:
        return {literal}
    if isinstance(node, ast.Name):
        return assigned.get(node.id, set())
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left = _string_values(node.left, assigned)
        right = _string_values(node.right, assigned)
        return {first + second for first in left for second in right}
    if isinstance(node, ast.JoinedStr):
        values: set[str] = set()
        for value in node.values:
            values |= _string_values(value, assigned)
        return values
    return {
        child.value
        for child in ast.walk(node)
        if isinstance(child, ast.Constant) and isinstance(child.value, str)
    }


def _assigned_string_values(tree: ast.AST) -> dict[str, set[str]]:
    """Return the latest string values assigned to each variable name."""
    assigned: dict[str, set[str]] = {}
    assignments = sorted(
        (node for node in ast.walk(tree) if isinstance(node, ast.Assign)),
        key=lambda node: (node.lineno, node.col_offset),
    )
    for node in assignments:
        values = _string_values(node.value, assigned)
        for target in node.targets:
            if isinstance(target, ast.Name):
                assigned[target.id] = values
    return assigned


def _print_call_contains(call: ast.Call, text: str, assigned: dict[str, set[str]]) -> bool:
    """Return True when one of the print arguments could contain *text*."""
    return any(
        text in value for argument in call.args for value in _string_values(argument, assigned)
    )


def _has_printed_string_from_output(tree: ast.AST, expected_output: str) -> bool:
    """Return True when a string printed by the code appears in *expected_output*."""
    assigned = _assigned_string_values(tree)
    return any(
        value and value in expected_output
        for node in ast.walk(tree)
        if _is_print_call(node)
        for argument in node.args
        for value in _string_values(argument, assigned)
    )


def _has_print_after_loop(tree: ast.Module, text: str) -> bool:
    """Return True when *text* is printed by a top-level statement after a for loop."""
    assigned = _assigned_string_values(tree)
    statements = tree.body
    for index, statement in enumerate(statements):
        if not isinstance(statement, ast.For):
            continue
        for later in statements[index + 1 :]:
            if not isinstance(later, ast.Expr):
                continue
            call = later.value
            if _is_print_call(call) and _print_call_contains(call, text, assigned):
                return True
    return False


def _has_print_after_inner_loop(tree: ast.AST) -> bool:
    """Return True when an outer for loop prints after its nested inner loop."""
    for outer in (node for node in ast.walk(tree) if isinstance(node, ast.For)):
        for index, statement in enumerate(outer.body):
            if not isinstance(statement, ast.For):
                continue
            for later in outer.body[index + 1 :]:
                if isinstance(later, ast.Expr) and _is_print_call(later.value):
                    return True
    return False


def _has_mod_eq_zero(tree: ast.AST) -> bool:
    """Return True when the code compares a modulus result with zero using ==."""
    for node in ast.walk(tree):
        if not (
            isinstance(node, ast.Compare)
            and isinstance(node.left, ast.BinOp)
            and isinstance(node.left.op, ast.Mod)
        ):
            continue
        for comparison_operator, comparator in zip(node.ops, node.comparators, strict=False):
            if (
                isinstance(comparison_operator, ast.Eq)
                and isinstance(comparator, ast.Constant)
                and comparator.value == 0
            ):
                return True
    return False


def _assert_strict_output(exercise_no: int, output: str, expected: str) -> None:
    assert output == expected, (
        f"Exercise {exercise_no}: expected exact output {expected!r} but got {output!r}."
    )


# ── Exercise 1 — Repeat the message five times ───────────────────────────────


@pytest.mark.task(taskno=1)
def test_exercise1_logic() -> None:
    output = _run(1)
    _assert_strict_output(1, output, ex001.EX001_EXPECTED_OUTPUTS[1])


@pytest.mark.task(taskno=1)
def test_exercise1_construct() -> None:
    tree = _ast(1)
    expected_repeats = len(ex001.EX001_EXPECTED_OUTPUTS[1].splitlines())
    assert _has_for(tree), "Exercise 1 must use a for loop"
    assert _for_uses_range(tree), "Exercise 1 must drive the for loop with range()"
    assert expected_repeats in _for_range_lengths(tree), (
        f"Exercise 1 must repeat the loop {expected_repeats} times"
    )


# ── Exercise 2 — Count to six ────────────────────────────────────────────────


@pytest.mark.task(taskno=2)
def test_exercise2_logic() -> None:
    output = _run(2)
    _assert_strict_output(2, output, ex001.EX001_EXPECTED_OUTPUTS[2])


@pytest.mark.task(taskno=2)
def test_exercise2_construct() -> None:
    tree = _ast(2)
    expected_count = len(ex001.EX001_EXPECTED_OUTPUTS[2].splitlines())
    assert _has_for(tree), "Exercise 2 must use a count-controlled for loop"
    assert _for_uses_range(tree), "Exercise 2 must use range() as the loop counter"
    assert expected_count in _for_range_lengths(tree), (
        f"Exercise 2 must repeat the loop {expected_count} times"
    )


# ── Exercise 3 — Start from five ─────────────────────────────────────────────


@pytest.mark.task(taskno=3)
def test_exercise3_logic() -> None:
    output = _run(3)
    _assert_strict_output(3, output, ex001.EX001_EXPECTED_OUTPUTS[3])


@pytest.mark.task(taskno=3)
def test_exercise3_construct() -> None:
    tree = _ast(3)
    expected_count = len(ex001.EX001_EXPECTED_OUTPUTS[3].splitlines())
    assert _has_for(tree), "Exercise 3 must use a for loop"
    assert _for_uses_range(tree), "Exercise 3 must drive the for loop with range()"
    assert expected_count in _for_range_lengths(tree), (
        f"Exercise 3 must repeat the loop {expected_count} times"
    )
    assert not _has_int_constant(tree, 3), "Exercise 3 must not keep the old start value 3"
    assert not _has_int_constant(tree, 6), "Exercise 3 must not keep the old stop value 6"


# ── Exercise 4 — Running total ───────────────────────────────────────────────


@pytest.mark.task(taskno=4)
def test_exercise4_logic() -> None:
    output = _run(4)
    _assert_strict_output(4, output, ex001.EX001_EXPECTED_OUTPUTS[4])


@pytest.mark.task(taskno=4)
def test_exercise4_construct() -> None:
    tree = _ast(4)
    assert _has_for(tree), "Exercise 4 must use a for loop"
    assert _for_uses_range(tree), "Exercise 4 must drive the for loop with range()"
    assert _has_accumulator(tree), "Exercise 4 must keep a running total inside the loop"
    assert _has_int_constant(tree, 10) or _has_int_constant(tree, 11), (
        "Exercise 4 must extend the loop to include 10"
    )


# ── Exercise 5 — Countdown ───────────────────────────────────────────────────


@pytest.mark.task(taskno=5)
def test_exercise5_logic() -> None:
    output = _run(5)
    _assert_strict_output(5, output, ex001.EX001_EXPECTED_OUTPUTS[5])


@pytest.mark.task(taskno=5)
def test_exercise5_construct() -> None:
    liftoff_message = ex001.EX001_EXPECTED_OUTPUTS[5].splitlines()[-1]
    chained_literals = " + ".join(f'"{character}"' for character in liftoff_message)
    chained_tree = ast.parse(f"for i in range(1):\n    print(i)\nprint({chained_literals})")
    assert _has_print_after_loop(chained_tree, liftoff_message)
    chained_statement = chained_tree.body[1]
    assert isinstance(chained_statement, ast.Expr)
    chained_call = chained_statement.value
    assert _is_print_call(chained_call)
    assert _string_values(chained_call.args[0], {}) == {liftoff_message}

    tree = _ast(5)
    assert _has_for(tree), "Exercise 5 must use a for loop for the countdown"
    assert _for_uses_range(tree), "Exercise 5 must drive the loop with range()"
    assert _has_print_after_loop(tree, liftoff_message), (
        f"Exercise 5 must print '{liftoff_message}' once after the loop has finished"
    )


# ── Exercise 6 — Seven times table ──────────────────────────────────────────


@pytest.mark.task(taskno=6)
def test_exercise6_logic() -> None:
    output = _run(6)
    _assert_strict_output(6, output, ex001.EX001_EXPECTED_OUTPUTS[6])


@pytest.mark.task(taskno=6)
def test_exercise6_construct() -> None:
    tree = _ast(6)
    assert _has_for(tree), "Exercise 6 must use a for loop"
    assert _for_uses_range(tree), "Exercise 6 must drive the for loop with range()"
    assert not _has_string_containing(tree, "2 x"), "Exercise 6 must remove the old 2 times table"


# ── Exercise 7 — Only the odd numbers ───────────────────────────────────────


@pytest.mark.task(taskno=7)
def test_exercise7_logic() -> None:
    output = _run(7)
    _assert_strict_output(7, output, ex001.EX001_EXPECTED_OUTPUTS[7])


@pytest.mark.task(taskno=7)
def test_exercise7_construct() -> None:
    tree = _ast(7)
    assert _has_for(tree), "Exercise 7 must use a for loop"
    assert _for_uses_range(tree), "Exercise 7 must drive the for loop with range()"
    uses_if = _has_if_inside_for(tree)
    assert uses_if or _has_step_two_range(tree), (
        "Exercise 7 must either put an if statement inside the loop or step through odd numbers"
    )
    if uses_if:
        assert any(
            isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod) for node in ast.walk(tree)
        ), "Exercise 7 must test odd numbers with the modulus operator"
    assert not _has_mod_eq_zero(tree), (
        "Exercise 7 must not keep the old even-number test number % 2 == 0"
    )


# ── Exercise 8 — Build a loading message ────────────────────────────────────


@pytest.mark.task(taskno=8)
def test_exercise8_logic() -> None:
    output = _run(8)
    _assert_strict_output(8, output, ex001.EX001_EXPECTED_OUTPUTS[8])


@pytest.mark.task(taskno=8)
def test_exercise8_construct() -> None:
    tree = _ast(8)
    done_message = ex001.EX001_EXPECTED_OUTPUTS[8].splitlines()[-1]
    assert _has_for(tree), "Exercise 8 must use a for loop to build the dots"
    assert _for_uses_range(tree), "Exercise 8 must drive the for loop with range()"
    assert _has_print_after_loop(tree, done_message), (
        f"Exercise 8 must print '{done_message}' after the loop has finished"
    )


# ── Exercise 9 — Star triangle ──────────────────────────────────────────────


@pytest.mark.task(taskno=9)
def test_exercise9_logic() -> None:
    output = _run(9)
    _assert_strict_output(9, output, ex001.EX001_EXPECTED_OUTPUTS[9])


@pytest.mark.task(taskno=9)
def test_exercise9_construct() -> None:
    tree = _ast(9)
    assert _has_nested_for(tree), "Exercise 9 must use a loop inside another loop"
    assert _for_uses_range(tree), "Exercise 9 must drive the loops with range()"
    assert _has_print_after_inner_loop(tree), (
        "Exercise 9 must print each row after the inner loop has finished"
    )
    assert not _has_int_constant(tree, 3), "Exercise 9 must not keep the old row count 3"
    assert not _has_int_constant(tree, 4), "Exercise 9 must not keep the old star count 4"


# ── Exercise 10 — Multiples of five ─────────────────────────────────────────


@pytest.mark.task(taskno=10)
def test_exercise10_logic() -> None:
    output = _run(10)
    _assert_strict_output(10, output, ex001.EX001_EXPECTED_OUTPUTS[10])


@pytest.mark.task(taskno=10)
def test_exercise10_construct() -> None:
    tree = _ast(10)
    expected_message = ex001.EX001_EXPECTED_OUTPUTS[10]
    assert _has_for(tree), "Exercise 10 must use a for loop"
    assert _for_uses_range(tree), "Exercise 10 must drive the for loop with range()"
    assert _has_if_inside_for(tree), "Exercise 10 must put an if statement inside the loop"
    assert _has_accumulator(tree), "Exercise 10 must keep running totals inside the loop"
    assert _has_printed_string_from_output(tree, expected_message), (
        "Exercise 10 must report multiples of 5 in the final message"
    )
    assert not _has_string_containing(tree, "even numbers"), (
        "Exercise 10 must remove the old even-numbers message"
    )
