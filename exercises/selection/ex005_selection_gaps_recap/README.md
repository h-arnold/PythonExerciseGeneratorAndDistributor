# Selection - Fill the Gaps (Recap)

## Student prompt

- Open `notebooks/student.ipynb` in this exercise folder.
- Each tagged cell contains a partially written program. Replace each `# YOUR CODE HERE` comment with the missing code.
- Every decision should finish with an `else` branch, even when an earlier branch catches the common case.
- Check your work with the self-checker at the end of the notebook.

## Teacher notes

- Created: 2026-12-03
- Exercise type: gap-fill, 10 parts.
- Target concepts: `if` / `else`, `if` / `elif` / `else`, the comparison operators `==`, `!=`, `<`, `>`, `<=` and `>=`, constants, the logical operators `and`, `or` and `not`, brackets, and f-strings and arithmetic used to work out a total.
- Notebook: `notebooks/student.ipynb` (solution mirror: `notebooks/solution.ipynb`).
- Tests: `tests/test_ex005_selection_gaps_recap.py`.
- Solution check:

  ```bash
  uv run python scripts/run_pytest_variant.py --variant solution exercises/selection/ex005_selection_gaps_recap/tests/test_ex005_selection_gaps_recap.py -q
  ```

- Student check:

  ```bash
  uv run python scripts/run_pytest_variant.py --variant student exercises/selection/ex005_selection_gaps_recap/tests/test_ex005_selection_gaps_recap.py -q
  ```

  The student variant is expected to fail until the gaps are completed.
- Teaching notes: see `OVERVIEW.md`.
