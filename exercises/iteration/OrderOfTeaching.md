# Order of teaching — Iteration

These exercises are intended to be taught in the following order:

1. [**Iteration Modify For Loops**](./ex001_iteration_modify_for_loops/)

[Supporting docs](./ex001_iteration_modify_for_loops/)
[Notebook](./ex001_iteration_modify_for_loops/notebooks/student.ipynb)

- Focus: Count-controlled `for` loops with `range()`. Students change repeat counts, start and stop values, and negative steps; keep running totals and counters; build text and patterns with an accumulator; and place an `if` statement inside a loop.
- Type: Modification exercises (10 parts) where students edit working programs to meet new requirements.
- Purpose: Introduce iteration as a way to repeat code a fixed number of times. The set starts with a single changed number and gradually adds an accumulator, a second print statement, a conditional, a nested loop, and finally a combined loop-with-`if` total.

2. [**Iteration Debug For Loops**](./ex002_iteration_debug_for_loops/)

[Supporting docs](./ex002_iteration_debug_for_loops/)
[Notebook](./ex002_iteration_debug_for_loops/notebooks/student.ipynb)

- Focus: Debugging count-controlled `for` loops — missing colons and indentation, `range()` stop values and negative steps, modifying the loop variable, accumulator and print placement, uncast counts from `input()`, inverted conditions inside a loop, input blocks placed outside a loop, and nested loops.
- Type: Debug exercises (10 parts) where students run buggy code, explain what happened, and fix it. Parts 1–5 contain a single fault each; parts 6–10 combine two or three coordinated faults.
- Purpose: Consolidate correction of the `for` loop patterns introduced in ex001 before students compose those patterns from scratch. The set starts with errors Python reports immediately and ends with placement faults that only show up as wrong output.

3. [**Iteration Modify While Loops**](./ex003_iteration_modify_while_loops/)

> **Prerequisite:** the preceding iteration lessons cover `while` loops and the rogue-value sentinel pattern before this exercise.

[Supporting docs](./ex003_iteration_modify_while_loops/)
[Notebook](./ex003_iteration_modify_while_loops/notebooks/student.ipynb)

- Focus: Condition-controlled `while` loops that build on sequence and selection patterns — changing a loop condition, updating a loop variable, running totals, `if` statements inside a loop, logical operators in a loop condition, and rogue-value sentinel loops that accumulate a total, count values, compute a mean, or track a largest value.
- Type: Modification exercises (10 parts) where students edit working programs to meet new requirements.
- Purpose: Move students from editing fixed-count `for` loops to controlling repetition with a condition. The set starts with a single changed value and gradually adds a warning branch, a compound condition, a rogue-value sentinel, and finally a restructured sentinel loop with an accumulator or an extremum.

4. [**Iteration Debug While Loops**](./ex004_iteration_debug_while_loops/)

[Supporting docs](./ex004_iteration_debug_while_loops/)
[Notebook](./ex004_iteration_debug_while_loops/notebooks/student.ipynb)

- Focus: Debugging condition-controlled `while` loops — missing colons, conditions that never run, loop-variable update order, off-by-one stopping conditions, accumulator and print placement, rogue-value read order, uncast input, and `and`/`or` mistakes inside loops and compound conditions.
- Type: Debug exercises (10 parts) where students run buggy code, explain what happened, and fix it. Parts 1–5 contain a single fault each; parts 6–10 combine two or three coordinated faults.
- Purpose: Consolidate correction of the `while` loop patterns introduced in ex003. The set starts with errors Python reports immediately and ends with logical-operator and compound-condition faults that only show up as wrong output.
