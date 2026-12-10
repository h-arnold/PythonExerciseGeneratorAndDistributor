# Order of teaching — Iteration

These exercises are intended to be taught in the following order:

1. [**Iteration Modify For Loops**](./ex001_iteration_modify_for_loops/)

[Supporting docs](./ex001_iteration_modify_for_loops/)
[Notebook](./ex001_iteration_modify_for_loops/notebooks/student.ipynb)

- Focus: Count-controlled `for` loops with `range()`. Students change repeat counts, start and stop values, and negative steps; keep running totals and counters; build text and patterns with an accumulator; and place an `if` statement inside a loop.
- Type: Modification exercises (10 parts) where students edit working programs to meet new requirements.
- Purpose: Introduce iteration as a way to repeat code a fixed number of times. The set starts with a single changed number and gradually adds an accumulator, a second print statement, a conditional, a nested loop, and finally a combined loop-with-`if` total.

1. [**Iteration Debug For Loops**](./ex002_iteration_debug_for_loops/)

[Supporting docs](./ex002_iteration_debug_for_loops/)
[Notebook](./ex002_iteration_debug_for_loops/notebooks/student.ipynb)

- Focus: Debugging count-controlled `for` loops — missing colons and indentation, `range()` stop values and negative steps, modifying the loop variable, accumulator and print placement, uncast counts from `input()`, inverted conditions inside a loop, input blocks placed outside a loop, and nested loops.
- Type: Debug exercises (10 parts) where students run buggy code, explain what happened, and fix it. Parts 1–5 contain a single fault each; parts 6–10 combine two or three coordinated faults.
- Purpose: Consolidate correction of the `for` loop patterns introduced in ex001 before students compose those patterns from scratch. The set starts with errors Python reports immediately and ends with placement faults that only show up as wrong output.

1. [**Iteration Modify While Loops**](./ex003_iteration_modify_while_loops/)

> **Prerequisite:** the preceding iteration lessons cover `while` loops and the rogue-value sentinel pattern before this exercise.

[Supporting docs](./ex003_iteration_modify_while_loops/)
[Notebook](./ex003_iteration_modify_while_loops/notebooks/student.ipynb)

- Focus: Condition-controlled `while` loops that build on sequence and selection patterns — changing a loop condition, updating a loop variable, running totals, `if` statements inside a loop, logical operators in a loop condition, and rogue-value sentinel loops that accumulate a total, count values, compute a mean, or track a largest value.
- Type: Modification exercises (10 parts) where students edit working programs to meet new requirements.
- Purpose: Move students from editing fixed-count `for` loops to controlling repetition with a condition. The set starts with a single changed value and gradually adds a warning branch, a compound condition, a rogue-value sentinel, and finally a restructured sentinel loop with an accumulator or an extremum.

1. [**Iteration Debug While Loops**](./ex004_iteration_debug_while_loops/)

[Supporting docs](./ex004_iteration_debug_while_loops/)
[Notebook](./ex004_iteration_debug_while_loops/notebooks/student.ipynb)

- Focus: Debugging condition-controlled `while` loops — missing colons, conditions that never run, loop-variable update order, off-by-one stopping conditions, accumulator and print placement, rogue-value read order, uncast input, and `and`/`or` mistakes inside loops and compound conditions.
- Type: Debug exercises (10 parts) where students run buggy code, explain what happened, and fix it. Parts 1–5 contain a single fault each; parts 6–10 combine two or three coordinated faults.
- Purpose: Consolidate correction of the `while` loop patterns introduced in ex003. The set starts with errors Python reports immediately and ends with logical-operator and compound-condition faults that only show up as wrong output.

1. [**Iteration Gaps For and While Loops**](./ex005_iteration_gaps_for_and_while/)

[Supporting docs](./ex005_iteration_gaps_for_and_while/)
[Notebook](./ex005_iteration_gaps_for_and_while/notebooks/student.ipynb)

- Focus: Gap-fill completion of `for` and `while` loops — writing loop headers, three-argument `range()`, running totals, reading values inside a loop, logical operators in a `while` condition, rogue-value loops with a warning branch, and nested loops, with selection in parts 9–10.
- Type: Gap-fill exercises (10 parts). Parts 1–3 supply setup variables and a closing print and ask for a short `for` loop; parts 4–7 ask for the full loop — a `for` loop that takes readings, a `while` countdown, a compound `while` condition, and a rogue-value `while` loop with a warning branch; parts 8–10 ask for nested loops, with selection added in parts 9–10.
- Purpose: Consolidate the `for` and `while` loop patterns from ex001–ex004 by asking students to compose the missing lines themselves. The set starts with a two-line `for` loop inside a supplied program and ends with nested loops whose inner body contains a logical-operator decision.

1. [**Iteration Make For and While Loops**](./ex006_iteration_make_for_and_while/)

[Supporting docs](./ex006_iteration_make_for_and_while/)
[Notebook](./ex006_iteration_make_for_and_while/notebooks/student.ipynb)

- Focus: Writing complete programs from scratch with `for` and `while` loops — text and numeric accumulators, count-controlled and condition-controlled repetition, compound `while` conditions, rogue-value sentinel loops, `if` statements inside loops, nested loops with selection, and a final consolidation task combining a nested loop, selection, logical operators and arithmetic.
- Type: Make exercises (10 parts) where students write each program from scratch.
- Purpose: Consolidate the whole iteration strand (ex001–ex005) before moving on to data types. The set starts with a single `for` loop and a text accumulator, adds arithmetic and a `while` countdown, then user-decided counts, compound conditions, sentinels, extremum tracking, nested loops, and ends with a nested-loop class report.
