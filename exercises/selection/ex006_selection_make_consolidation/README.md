# Selection Make Consolidation — ex006

## Learning Objective

Write complete programs from scratch that make decisions using the full selection strand: `if` / `else`, `if` / `elif` / `else`, the comparison operators, UPPER_CASE constants, and the logical operators `and`, `or` and `not` (including bracketed groups). The programs also reuse sequence skills: `print()` then `input()` prompts, `int()` and `float()` casting, arithmetic (`+`, `-`, `*`, `/`, `//`, `%`, `**`), `round()` and f-strings.

## Notebook Path

- Student: `notebooks/student.ipynb`
- Solution: `notebooks/solution.ipynb`

## Tests Path

- Canonical tests: `tests/test_ex006_selection_make_consolidation.py`
- Exercise-local expectations: `tests/expectations.py`
- Student self-check definitions: `tests/student_checker_support.py`

The test module is completed in Phase 2 by the Exercise Test Creator. The expectations module and self-check definitions are already populated so the notebook self-check and the quality gates work during authoring.

## Summary

Ten make exercises that build independence across the selection strand while deliberately reusing sequence patterns. Exercises 1–3 are heavily scaffolded: a cold-weather warning (`if` / `else`, `<`), a cinema child discount (constants, `<=`, arithmetic-free price choice), and exam grade bands (`if` / `elif` / `else`, `>=`). Exercises 4–6 state the required constructs: a safe temperature range with `and`, museum free entry with `or`, and a uniform check using `!=` and `not`. Exercises 7–9 give a scenario plus an output contract with a progressively less detailed construct checklist: a member discount with a bracketed `and` / `or` group and `//`, a coach trip using `+`, ceiling `//` and `%` with an `if` / `elif` / `else` chain, and a garden turf order using `float()`, `**`, `*`, `/`, `round()` and banded `elif` decisions. Exercise 10 is the consolidation task and gives only the bare requirements: a leisure centre booking that combines logical operators, arithmetic, constants and a final `if` / `elif` / `else` band.

## Teacher Notes

- Created: 2026-12-04
- Exercise type: Make (students write each program from scratch)
- Construct: `selection` (prerequisites: the full `sequence` strand and selection `ex001`–`ex005`)
- WJEC command words are woven naturally into the task text of every part where the pattern fits; see `OVERVIEW.md` for the mapping.
- The self-check runs the primary case and the edge cases for each part, so a program that only handles the example input fails.
- Verify the solution notebook with:
  `uv run python scripts/run_pytest_variant.py --variant solution exercises/selection/ex006_selection_make_consolidation/tests/test_ex006_selection_make_consolidation.py -q`
