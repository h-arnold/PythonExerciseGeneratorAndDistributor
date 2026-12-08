# Debug While Loops — ex004

## Learning Objective

Debug condition-controlled `while` loops by reading error messages and incorrect output, tracing how a loop condition and loop variable change on each lap, and fixing the common syntax and logic errors beginners make with `while` headers, stopping conditions, update order, accumulator placement, rogue-value reads, and `and`/`or` tests.

## Notebook Path

- Student: `notebooks/student.ipynb`
- Solution: `notebooks/solution.ipynb`

## Tests Path

- Canonical tests: `tests/test_ex004_iteration_debug_while_loops.py`

## Summary

Ten debug exercises where students run a buggy read-only cell, explain what happened, then fix the same code in a tagged cell. Parts 1–5 each contain a single error (a missing colon, a finish message left inside the loop, a condition that is false before the loop starts, the loop variable increased before it is printed, and a rogue-value read placed before the accumulator update). Parts 6–10 combine two or three coordinated bugs: accumulator and print placement, an uncast input with a replacing total, an `or` range test with a counter reset inside the loop, a positive-even sentinel total with three faults, and a compound `while` condition that uses `or` instead of `and` with a counter starting at the wrong value.

## Teacher notes

- Created: 2026-12-08
- Target concepts: `while` loop headers, boolean conditions, comparison operators, updating the loop variable, running totals, `print()` placement inside and outside a loop, rogue-value sentinel loops, casting numeric input with `int()`, and the logical operators `and` and `or`.
- Prerequisites: Sequence construct (variables, `print()`, `input()`, arithmetic, f-strings, casting with `int()` from sequence ex006/ex007), Selection construct (`if` statements, comparison operators, `%`, and `and`/`or`), and `ex003_iteration_modify_while_loops`, which introduces `while` loops and the rogue-value sentinel pattern. This notebook deliberately does not use `for` loops, lists, dictionaries, or functions.
- Previous exercise: `ex003_iteration_modify_while_loops`
- Exercise type: Debug (students fix broken code; 10 parts)
- Progression: parts 1–5 are single faults that either raise an immediately readable error or produce visibly wrong output; parts 6–8 combine two coordinated faults; part 9 is a three-bug sentinel capstone; part 10 revisits logical operators in a compound `while` condition.
- Bug catalogue (teacher-facing — the student notebook does not name these):
  1. Missing colon on the `while` line (`SyntaxError`)
  2. `print("Done")` indented inside the loop, so it repeats on every lap
  3. Loop condition `count > 3` is false before the loop starts, so the body never runs
  4. `count = count + 1` placed before `print(count)`, so the first value is skipped and an extra value appears
  5. Rogue-value read block placed before the accumulator update, so the first value is dropped and the sentinel is added
  6. Accumulator reset inside the loop, and the total printed inside the loop
  7. Input left as text (no `int()` cast), and `total = number` replacing rather than accumulating
  8. `or` used instead of `and` for the inclusive 10–20 test, and the counter reset inside the loop
  9. Total reset inside the loop, `or` used instead of `and`, and the value replacing the total rather than being added
  10. Compound `while` condition uses `or` instead of `and`, and the doubling counter starts at 1 instead of 0
- WJEC command words: parts 5, 7 and 9 weave in *"output the total…"* where the corrected program genuinely accumulates a total; parts 5 and 9 also use the rogue-value sentinel pattern. Prompts use `print(...)` then `input()` on separate lines, and expected output shows entries as `[Input: value]`.
- The `int()` casts in parts 7, 8 and 9 are deliberate: numeric input inside a loop needs a cast, and students have already met casting in the sequence strand (`ex006`/`ex007`). The verifier reports these as `data_types` warnings for iteration; that is expected.
