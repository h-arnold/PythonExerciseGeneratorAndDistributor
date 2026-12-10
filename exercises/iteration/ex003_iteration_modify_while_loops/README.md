# Iteration Modify While Loops

## Student prompt

- Open `notebooks/student.ipynb` in this exercise folder.
- Each exercise shows working code and a new requirement. Modify the code in the tagged cell (`exercise1` … `exercise10`) so the output matches the expected output.
- Run the self-check cell at the end of the notebook to check your work.

## Teacher notes

- Created: 2026-12-08
- Construct: Iteration (condition-controlled `while` loops), revisiting sequence and selection patterns.
- Target concepts: `while` conditions, loop-variable updates, running totals, `if` inside a `while`, compound conditions with `and`, rogue-value sentinel loops, counts, means and largest values.
- Prerequisite: students must have met `while` loops and the rogue-value sentinel pattern in an earlier lesson.
- Parts 6–10 are rogue-value exercises. The rogue value is read, tested and never processed.
- The `int()` casts are needed to read numeric input. The quality verifier flags casting as a later construct in the Iteration strand; this is the same accepted warning as `ex002_iteration_debug_for_loops`, because totals, means and comparisons need numbers.

## Files

- Student notebook: `notebooks/student.ipynb`
- Solution notebook: `notebooks/solution.ipynb`
- Tests: `tests/test_ex003_iteration_modify_while_loops.py`
- Expectations: `tests/expectations.py`
