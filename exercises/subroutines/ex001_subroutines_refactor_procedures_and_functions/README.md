# Procedures and Functions Refactor — ex001

## Learning objective

Introduce modular programming through refactoring: move coherent blocks of working code into named procedures and functions without changing the output. Students learn to choose a **procedure** when the subroutine itself prints the output, and a **function** when it calculates and returns a value for the caller to use (WJEC GCSE 1.5.1, modularity).

## Notebook Path

- Student: `notebooks/student.ipynb`
- Solution: `notebooks/solution.ipynb`

## Tests Path

- Canonical tests: `tests/test_ex001_subroutines_refactor_procedures_and_functions.py`
- Exercise-local expectations: `tests/expectations.py`
- Student self-check definitions: `tests/student_checker_support.py`

## Summary

Ten refactor parts in one notebook, deliberately gentle — one new idea at a time, with short starter programs:

- **Exercises 1–4 (procedures):** call a parameterised procedure from literal data; two procedures working on one simple age input; a procedure called on every lap of a `for` loop (loop only); two procedures called from an `if` / `else` (selection only).
- **Exercises 5–8 (functions):** the same four steps mirrored — a single returning function; two functions working on one length input; a function called inside a loop (loop only); child/adult total functions called from an `if` / `else` (selection only).
- **Exercises 9–10 (combined):** a function calculates and returns a value, then a procedure prints the result — first in straight-line code, then inside a `for` loop.

Loop and selection are practised separately in parts 3/4 and 7/8 before appearing in combined contexts, so no early part asks students to combine a loop and a selection statement. Subroutine names and parameter names are prescribed in every task, including parts 8–10, so the tests can call the subroutines by name and probe them with novel arguments.

## Teacher Notes

- Created: 2026-12-11
- Exercise type: Refactor (starter code works; output must not change)
- Construct: `subroutines` (prerequisites: the `sequence`, `selection` and `iteration` strands; `def`, calls, parameters and `return` introduced in class beforehand)
- No docstrings are required in this set, by design.
- Two prescribed shapes are deliberate and form the graded contract (see `OVERVIEW.md`): in exercise 4 both procedures print the temperature line, and in exercise 8 the child/adult functions differ only in ticket price. Output-equivalent alternatives that ignore the prescribed shape will not pass the structural checks.
- Verify the solution notebook with:
  `uv run python scripts/run_pytest_variant.py --variant solution exercises/subroutines/ex001_subroutines_refactor_procedures_and_functions/tests/test_ex001_subroutines_refactor_procedures_and_functions.py -q`
