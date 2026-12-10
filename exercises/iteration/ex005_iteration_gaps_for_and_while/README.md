# Iteration: Fill the Gaps — For and While Loops

## Student prompt

- Open `notebooks/student.ipynb` in this exercise folder.
- Each tagged cell contains a partially written program. Replace each `# YOUR CODE HERE` comment with the missing code.
- The missing code in every part is a loop. Parts 8–10 need a loop inside a loop.
- Read the expected output before writing anything, and keep the supplied lines in place.
- Check your work with the self-checker at the end of the notebook.

## Teacher notes

- Created: 2026-12-08
- Exercise type: gap-fill, 10 parts.
- Target concepts: `for` loops with `range()` (including a start value, a stop value and a negative step), `while` loops and the loop-variable update, reading values inside a loop, running totals, a mean, logical operators in a `while` condition, a rogue-value sentinel loop with a warning branch, and nested loops, with selection in parts 9–10.
- Notebook: `notebooks/student.ipynb` (solution mirror: `notebooks/solution.ipynb`).
- Tests: `tests/test_ex005_iteration_gaps_for_and_while.py`.
- The tests require the exact output and at least one loop in the cell (at least two in parts 8–10), so a hard-coded answer with no loop fails. The loop check is structural only.
- Solution check:

  ```bash
  uv run python scripts/run_pytest_variant.py --variant solution exercises/iteration/ex005_iteration_gaps_for_and_while/tests/test_ex005_iteration_gaps_for_and_while.py -q
  ```

- Student check:

  ```bash
  uv run python scripts/run_pytest_variant.py --variant student exercises/iteration/ex005_iteration_gaps_for_and_while/tests/test_ex005_iteration_gaps_for_and_while.py -q
  ```

  The student variant is expected to fail until the gaps are completed.
- Teaching notes: see `OVERVIEW.md`.
