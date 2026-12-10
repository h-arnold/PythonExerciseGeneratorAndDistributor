# Iteration Make For and While Loops — ex006

## Learning Objective

Write complete programs from scratch that combine `for` loops and `while` loops with everything learned in the earlier strands: prompts written as `print()` then `input()`, `int()` casting, accumulators, `if` statements inside loops, compound conditions with `and`, rogue-value sentinel loops, nested loops, and arithmetic and logical operators.

## Notebook Path

- Student: `notebooks/student.ipynb`
- Solution: `notebooks/solution.ipynb`

## Tests Path

- Canonical tests: `tests/test_ex006_iteration_make_for_and_while.py`
- Exercise-local expectations: `tests/expectations.py`
- Student self-check definitions: `tests/student_checker_support.py`

The test module checks every part against the primary and edge cases in `expectations.py`, enforces the required loop constructs per part, and structurally verifies the nested loop, selection, logical operators and arithmetic required by exercise 10.

## Summary

Ten make exercises that consolidate the iteration strand while reusing sequence and selection patterns. Exercises 1–3 are heavily scaffolded: a star line built with a text accumulator, a times table, and a `while` countdown. Exercises 4–6 state the required constructs: a reading average over a user-decided count, a password-attempt loop with a compound `while` condition, and a rogue-value total. Exercises 7–9 give a scenario and an output contract with progressively less detail: a hottest-day tracker with an extremum and a warning, a star triangle, and a hollow rectangle that needs selection inside a nested loop. Exercise 10 is the consolidation task and gives only bare requirements: a class marks report that combines a nested loop, selection, logical operators and arithmetic.

## Teacher Notes

- Created: 2026-12-08
- Exercise type: Make (students write each program from scratch)
- Construct: `iteration` (prerequisites: the `sequence` and `selection` strands and iteration `ex001`–`ex005`)
- WJEC command words are woven naturally into the task text where the pattern fits; see `OVERVIEW.md` for the mapping.
- The self-check runs the primary case and the extra edge cases for each part, so a program that only handles the example input fails.
- Verify the solution notebook with:
  `uv run python scripts/run_pytest_variant.py --variant solution exercises/iteration/ex006_iteration_make_for_and_while/tests/test_ex006_iteration_make_for_and_while.py -q`
