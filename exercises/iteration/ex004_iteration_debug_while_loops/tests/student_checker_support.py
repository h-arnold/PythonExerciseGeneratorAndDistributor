"""Exercise-local student checker definitions for ex004 debug while loops."""

from __future__ import annotations

import ast
from collections.abc import Callable

from exercise_runtime_support.exercise_test_support import load_exercise_test_module
from exercise_runtime_support.notebook_grader import (
    extract_tagged_code,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.student_checker.checks.base import (
    ExerciseCheckDefinition,
    build_exercise_check,
    check_explanation_cell,
    exercise_tag,
)

_EXERCISE_KEY = "ex004_iteration_debug_while_loops"
_ex004 = load_exercise_test_module(_EXERCISE_KEY, "expectations")
_construct_checks = load_exercise_test_module(_EXERCISE_KEY, "construct_checks")
Ex004InputCase = _ex004.Ex004InputCase


def _compare(output: str, expected: str) -> list[str]:
    if output != expected:
        return [f"Expected: {expected!r}\n     Got: {output!r}"]
    return []


def _ast(exercise_no: int) -> ast.Module | None:
    """Parse the tagged cell, returning None when it is not valid Python."""
    code = extract_tagged_code(_EXERCISE_KEY, tag=exercise_tag(exercise_no))
    try:
        return ast.parse(code)
    except SyntaxError:
        return None


def _contains_call(statement: ast.AST, function_name: str) -> bool:
    return any(
        isinstance(child, ast.Call)
        and isinstance(child.func, ast.Name)
        and child.func.id == function_name
        for child in ast.walk(statement)
    )


def _first_line_with_call(loop: ast.While, function_name: str) -> int | None:
    lines = [
        statement.lineno
        for statement in loop.body
        if _contains_call(statement, function_name)
    ]
    return min(lines) if lines else None


def _first_line_assigning(loop: ast.While, name: str) -> int | None:
    for statement in loop.body:
        for node in ast.walk(statement):
            targets: list[ast.AST] = []
            if isinstance(node, ast.Assign):
                targets.extend(node.targets)
            elif isinstance(node, (ast.AugAssign, ast.AnnAssign)):
                targets.append(node.target)
            if any(
                isinstance(target, ast.Name) and target.id == name for target in targets
            ):
                return statement.lineno
    return None


def _prints_inside_while(tree: ast.AST) -> bool:
    return any(
        _contains_call(statement, "print")
        for loop in _construct_checks.while_loops(tree)
        for statement in loop.body
    )


def _prints_literal_inside_while(tree: ast.AST, text: str) -> bool:
    """Return True when a while body prints the literal string *text*."""
    for loop in _construct_checks.while_loops(tree):
        for statement in loop.body:
            for node in ast.walk(statement):
                if not (
                    isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Name)
                    and node.func.id == "print"
                    and node.args
                ):
                    continue
                first = node.args[0]
                if isinstance(first, ast.Constant) and first.value == text:
                    return True
    return False


def _check_static_output(exercise_no: int) -> list[str]:
    """Verify a non-interactive exercise cell produces the correct output."""
    try:
        output = run_cell_and_capture_output(
            _EXERCISE_KEY,
            tag=exercise_tag(exercise_no),
        )
    except Exception as exc:
        return [str(exc)]
    return _compare(output, _ex004.EX004_EXPECTED_STATIC_OUTPUTS[exercise_no])


def _input_cases(exercise_no: int) -> list[Ex004InputCase]:
    """Return the primary case plus the supplementary alternate case."""
    cases: list[Ex004InputCase] = [_ex004.EX004_INPUT_CASES[exercise_no]]
    alternate = _ex004.EX004_ALTERNATE_INPUT_CASES.get(exercise_no)
    if alternate is not None:
        cases.append(alternate)
    return cases


def _check_input_output(exercise_no: int) -> list[str]:
    """Verify an interactive exercise cell against every input case."""
    errors: list[str] = []
    for case in _input_cases(exercise_no):
        try:
            output = run_cell_with_input(
                _EXERCISE_KEY,
                tag=exercise_tag(exercise_no),
                inputs=case["inputs"],
            )
        except Exception as exc:
            errors.append(str(exc))
            continue
        errors.extend(_compare(output, case["expected_output"]))
    return errors


def _while_construct_errors(tree: ast.AST) -> list[str]:
    """Return construct errors shared by every part's output check."""
    if not _construct_checks.has_while(tree):
        return ["Use a while loop to repeat the code."]
    if _construct_checks.while_condition_holds_at_entry(tree) is False:
        return [
            "The while loop must be able to run at least once: check its condition."
        ]
    return []


def _with_constructs(
    exercise_no: int, check_fn: Callable[[int], list[str]]
) -> list[str]:
    """Run *check_fn* and append the shared while-loop construct errors."""
    errors = check_fn(exercise_no)
    tree = _ast(exercise_no)
    if tree is not None:
        errors.extend(_while_construct_errors(tree))
    return errors


def _check_finish_outside_loop(exercise_no: int) -> list[str]:
    """Part 2: the finish message must print once, after the loop."""
    errors = _check_static_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    if _prints_literal_inside_while(tree, _ex004.EX004_FINISH_MESSAGE):
        errors.append(
            "Part 2: move the finish message outside the loop so it prints once."
        )
    return errors


def _check_print_before_update(exercise_no: int) -> list[str]:
    """Part 4: print the loop variable before it is increased."""
    errors = _check_static_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    loops = _construct_checks.while_loops(tree)
    if not loops:
        return errors
    loop = loops[0]
    print_line = _first_line_with_call(loop, "print")
    update_line = _first_line_assigning(loop, "count")
    if print_line is not None and update_line is not None and print_line > update_line:
        errors.append("Part 4: print the count before you increase it.")
    return errors


def _check_sentinel_order(exercise_no: int) -> list[str]:
    """Part 5: add the current value before reading the next one."""
    errors = _check_input_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    loops = _construct_checks.while_loops(tree)
    if not loops:
        return errors
    loop = loops[0]
    update_line = _first_line_assigning(loop, "total")
    input_line = _first_line_with_call(loop, "input")
    if update_line is not None and input_line is not None and input_line < update_line:
        errors.append(
            "Part 5: add the current value to the total before reading the next one."
        )
    return errors


def _check_total_after_loop(exercise_no: int) -> list[str]:
    """Part 6: keep the total outside the loop and print it once, after it."""
    errors = _check_static_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    if _construct_checks.resets_constant_inside_while(tree, "total"):
        errors.append("Part 6: remove the `total = 0` reset from inside the loop.")
    if _prints_inside_while(tree):
        errors.append("Part 6: print the total once, after the loop has finished.")
    return errors


def _check_total_of_numbers(exercise_no: int) -> list[str]:
    """Part 7: cast each number and add it to a running total."""
    errors = _check_input_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    if not _construct_checks.uses_int_cast(tree):
        errors.append("Part 7: cast each entered number to int before adding it.")
    if not _construct_checks.has_accumulator(tree, "total"):
        errors.append("Part 7: add each number to the total instead of replacing it.")
    return errors


def _check_range_count(exercise_no: int) -> list[str]:
    """Part 8: use and for the range test and do not reset the counter."""
    errors = _check_input_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    if not _construct_checks.condition_uses_and(tree):
        errors.append("Part 8: use and so a number must be at least 10 and at most 20.")
    if _construct_checks.resets_constant_inside_while(tree, "medium_count"):
        errors.append(
            "Part 8: initialise the counter before the loop, not inside it."
        )
    return errors


def _check_positive_even_total(exercise_no: int) -> list[str]:
    """Part 9: combine the tests with and and accumulate without resetting."""
    errors = _check_input_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    if not _construct_checks.condition_uses_and(tree):
        errors.append("Part 9: use and so a number must be positive and even.")
    if _construct_checks.resets_constant_inside_while(tree, "total"):
        errors.append("Part 9: initialise the total before the loop, not inside it.")
    if not _construct_checks.has_accumulator(tree, "total"):
        errors.append("Part 9: add each qualifying number to the total.")
    return errors


def _check_compound_condition(exercise_no: int) -> list[str]:
    """Part 10: combine the two stopping conditions with and."""
    errors = _check_static_output(exercise_no)
    tree = _ast(exercise_no)
    if tree is None:
        return errors
    if not _construct_checks.condition_uses_and(tree):
        errors.append("Part 10: use and so both stopping conditions must be tested.")
    doubles_start = _construct_checks.initial_value_before_while(tree, "doubles")
    if doubles_start != _ex004.EX004_DOUBLES_START:
        errors.append(
            f"Part 10: start the doubling counter at "
            f"{_ex004.EX004_DOUBLES_START} before the loop."
        )
    return errors


def _check_explanation(exercise_no: int) -> list[str]:
    return check_explanation_cell(
        _EXERCISE_KEY,
        exercise_no,
        _ex004.EX004_MIN_EXPLANATION_LENGTH,
        _ex004.EX004_PLACEHOLDER_PHRASES,
    )


def _check_style(exercise_no: int) -> list[str]:
    """Verify the tagged cell keeps one thing per line."""
    tree = _ast(exercise_no)
    if tree is None:
        return [
            "Could not check one-thing-per-line style: the code is not valid Python."
        ]
    return [
        f"One thing per line: {problem}"
        for problem in _construct_checks.one_thing_per_line_errors(tree)
    ]


_INPUT_PARTS = set(_ex004.EX004_INPUT_CASES)
_SPECIAL_CHECKS = {
    2: ("Finish message once", _check_finish_outside_loop),
    4: ("Count then increase", _check_print_before_update),
    5: ("Rogue value total", _check_sentinel_order),
    6: ("Adding one to four", _check_total_after_loop),
    7: ("Total of numbers entered", _check_total_of_numbers),
    8: ("Numbers in a range", _check_range_count),
    9: ("Positive even total", _check_positive_even_total),
    10: ("Two stopping conditions", _check_compound_condition),
}


def _make_output_check(exercise_no: int) -> ExerciseCheckDefinition:
    title, check_fn = _SPECIAL_CHECKS.get(
        exercise_no,
        (
            "Correct output",
            _check_input_output if exercise_no in _INPUT_PARTS else _check_static_output,
        ),
    )

    def check(part: int) -> list[str]:
        return _with_constructs(part, check_fn)

    return build_exercise_check(exercise_no, title, check)


CHECKS: list[ExerciseCheckDefinition] = [
    check
    for exercise_no in range(1, 11)
    for check in (
        _make_output_check(exercise_no),
        build_exercise_check(exercise_no, "Code style", _check_style),
        build_exercise_check(exercise_no, "Explanation", _check_explanation),
    )
]
