# Debug For Loops — ex002

## Learning Objective

Debug count-controlled `for` loops by reading error messages and incorrect output, tracing the values `range()` supplies on each lap, and fixing the common syntax and logic errors beginners make with loop headers, indentation, `range()` bounds and steps, loop variables, accumulators, input inside loops, and nested loops.

## Notebook Path

- Student: `notebooks/student.ipynb`
- Solution: `notebooks/solution.ipynb`

## Tests Path

- Canonical tests: `tests/test_ex002_iteration_debug_for_loops.py`

## Summary

Ten debug exercises where students run a buggy read-only cell, explain what happened, then fix the same code in a tagged cell. Parts 1–5 each contain a single error (a missing colon, an unindented body, an excluded `range()` stop value, a countdown with no negative step, and an assignment to the loop variable inside the body). Parts 6–10 combine two or three coordinated bugs: accumulator/print placement, an uncast count with a replacing accumulator update, an inverted parity test with an excluded stop value, an input block outside the loop with a reset accumulator and a wrong mean divisor, and a nested-loop triangle with three separate faults.

## Teacher notes

- Created: 2026-12-08
- Target concepts: `for` loops, `range(stop)`, `range(start, stop)`, `range(start, stop, step)` with a negative step, indentation of loop bodies, the loop variable, running totals, `if` inside a loop, `input()` inside a loop, nested loops
- Prerequisites: Sequence construct (variables, `print()`, arithmetic, f-strings, casting with `int()` from sequence ex006/ex007) and Selection construct (`if` statements, comparison operators, `%`). Students also need `ex001_iteration_modify_for_loops`, which introduces `for` loops; this notebook deliberately does not use `while` loops, lists, or functions.
- Previous exercise: `ex001_iteration_modify_for_loops`
- Exercise type: Debug (students fix broken code; 10 parts)
- Progression: parts 1–5 are single syntax/logic slips that either raise an immediately readable error or produce visibly wrong output; parts 6–8 combine two coordinated faults (placement, casting and bounds); parts 9–10 are three-bug capstones that can be fixed one fault at a time by re-running the cell.
- Bug catalogue (teacher-facing — the student notebook does not name these):
  1. Missing colon on the `for` line (`SyntaxError`)
  2. Loop body not indented (`IndentationError`)
  3. Stop value excluded: `range(1, 5)` when 5 must be printed
  4. Countdown with no negative step: `range(5, 0)` produces no values
  5. Assigning to the loop variable inside the body, expecting the sequence to change
  6. Accumulator initialised inside the loop, and the final total printed inside the loop
  7. User-supplied count never cast to `int` (`TypeError` from `range()`), and `total = number` replacing rather than accumulating
  8. Parity test inverted (`% 2 == 0` selects evens) plus stop value excluding 15
  9. Prompt/`input()` block placed before the loop instead of inside it, accumulator reset inside the loop, and mean dividing by 3 instead of 4
  10. Nested loop: outer loop starting at 0, inner loop running a fixed 4 times instead of `row` times, and the row `print` placed inside the inner loop
- WJEC command words: parts 7 and 9 weave in *"output the total of all numbers entered"* and *"output the mean of the readings entered"* as specifications only; prompts use the `print(...)` then `input()` convention and expected output shows entries as `[Input: value]`.
- The `int()` casts in parts 7 and 9 are deliberate: numeric input inside a loop needs a cast, and students have already met casting in the sequence strand (`ex006`/`ex007`). The verifier reports these as `data_types` warnings for iteration; that is expected.
