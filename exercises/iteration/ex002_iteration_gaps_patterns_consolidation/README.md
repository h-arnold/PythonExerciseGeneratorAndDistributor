# Iteration - Fill the Gaps — ex002

## Learning Objective
Complete partially written programs so they apply the iteration patterns introduced earlier: fixed-count `for` loops, user-controlled repeat counts, condition-controlled `while` loops, running totals, counters, means, largest values, warnings inside a loop, nested loops and rogue-value sentinel loops.

## Notebook Path
- Student: `notebooks/student.ipynb`
- Solution: `notebooks/solution.ipynb`

## Tests Path
- Canonical tests: `tests/test_ex002_iteration_gaps_patterns_consolidation.py`

## Summary
Ten gap-fill exercises where students write the missing line or block in a partially written program. Exercises 1–3 ask for a single line each: an accumulator update, a mean calculation and a `for` loop header whose repeat count comes from the user. Exercise 4 asks for a complete countdown `while` loop. Exercise 5 asks for the `if` update that tracks a largest value, and exercise 6 asks for a warning inside a loop. Exercises 7–10 combine several patterns: a total and mean, a rogue-value sentinel loop, a nested-loop triangle, and a mean of values above a threshold.

## Teacher notes
- Created: 2026-12-03
- Target concepts: `for` loops with `range()`, `while` loops, accumulators, counters, means, largest values, `if` inside a loop, nested loops, rogue-value sentinel loops
- Prerequisites: Sequence construct (variables, `print()`, `input()`, casting, arithmetic, f-strings) and Selection construct (`if` statements and comparison operators). The preceding iteration lessons must cover `while` loops and the rogue-value sentinel pattern before this exercise. Numeric casts are part of the supplied pattern; exercise 8's repeated read and cast follow the WJEC sentinel shape. They revisit casting taught in sequence ex006 and ex007.
- Exercise type: Gap-fill (students write the missing lines; 10 parts)
- Progression: exercises 1–3 use one-line gaps; 4–6 use multi-line loop or conditional gaps; 7–10 use larger gaps that combine accumulation, counting, selection and sentinel control
- The `int()` casts in the tagged cells are deliberate: every numeric-input iteration pattern needs a cast, and students have already met casting in the sequence strand. The verifier reports these as `data_types` warnings for iteration; that is expected.
