# Refactoring: Procedures and Functions

## Learning objective

Refactor working programs into procedures and functions **without changing their output** — introducing `def`, parameters, calling, and the procedure/function distinction through modularity (WJEC 1.5.1).

## Paths

- Student notebook: `exercises/subroutines/ex001_subroutines_refactor_procedures_and_functions/notebooks/student.ipynb`
- Solution notebook: `exercises/subroutines/ex001_subroutines_refactor_procedures_and_functions/notebooks/solution.ipynb`
- Tests: `exercises/subroutines/ex001_subroutines_refactor_procedures_and_functions/tests/test_ex001_subroutines_refactor_procedures_and_functions.py`

## How to use

1. Students open `notebooks/student.ipynb` and run each tagged cell (`exercise1` … `exercise12`) before editing it. The code already works; the task is to restructure it in place.
2. Each task prescribes the subroutine name, its parameters, what must appear only inside it, which loops stay, and where it is called. Exercise 12 is the only free-naming part, with stated structural criteria.
3. The expected output is shown in each prompt and must be identical before and after the refactor. Parts that read input are also tested with different values, so data must flow through parameters and returned values.
4. Students can use the check link after any part to run the notebook self-checker.

## Exercise structure

- **Exercises 1–4 — procedures.** A procedure carries out a job and never uses `return`. The repeated work is a decision or a report needed at two separate sites, or a loop inside the subroutine. Names: `print_bar`, `print_total`, `print_advice`, `print_grade`.
- **Exercises 5–8 — functions.** A function works out a value and hands it back with `return`; the caller prints it. Names: `read_length`, `convert_to_fahrenheit`, `calculate_calories`, `calculate_final_cost`.
- **Exercises 9–12 — both kinds in one program.** A function calculates, a procedure reports. Exercises 9–11 prescribe names; exercise 12 lets students choose names against criteria (one value-returning function, one reporting procedure, loop and mean left in the main program).

Loop handling is deliberate: loops stay in the main program except in Exercise 1, where the bar-building loop moves inside `print_bar`; Exercise 5 is the sentinel priming pattern, where `read_length()` removes the duplicated prompt/read block.

## Teacher notes

- Created: 2026-12-10
- Target concepts: modularity; `def`; parameters and arguments; calling; `return`; procedure vs function; refactoring without changing behaviour.
- Variable naming and readability are deliberately **not** a focus of this exercise set (a separate topic), so the original variable names may stay.
- Prerequisites: Sequence, Selection and Iteration, including casting and condition-controlled `while` loops.
