# Teaching Notes: Iteration Gaps Patterns Consolidation

## Prerequisites
- Sequence construct: `print()`, variables, `input()`, arithmetic, f-strings and casting with `int()`
- Selection construct: `if` statements and comparison operators
- Iteration lessons: fixed-count `for` loops, condition-controlled `while` loops, accumulators, counters, means, largest values, nested loops and rogue-value sentinel loops
- Previous exercise: `ex001_iteration_modify_for_loops`

## Common Misconceptions
- Using `range(count)` when the required output numbers the readings from 1; students need `range(1, count + 1)`.
- Resetting a total or count inside the loop instead of before it.
- Forgetting to update the counter when the mean depends on it.
- Adding the sentinel value to the total, or stopping before reading the sentinel.
- Writing `while True` or using `break` instead of a visible loop condition.
- Losing the indentation of a loop body after adding the missing loop header.
- Seeding a largest value with `0` instead of the first number entered.

## Teaching Approach
1. Let students complete exercises 1–3 quickly to rebuild confidence with single lines.
2. Ask students to trace exercise 4 on paper before typing the `while` loop, so they see the print and decrement steps.
3. Slow down on exercise 5 and ask which value seeds `largest` and why.
4. For exercise 8, point out the read before the loop and the repeated read at the end of the body; the sentinel is tested before it is added.
5. Use exercise 10 as a class discussion: two separate gaps, one inside the loop and one after it.

## Notes for the teacher
- Exercise 3 deliberately leaves the reading block indented with no loop header. An unmodified cell therefore raises `IndentationError: unexpected indent`; that is the expected scaffold failure, not a mistake in the notebook.
- Exercises 1 and 2 use the WJEC fixed-count form `range(count)` because their prompts do not mention the reading number. Exercise 5 uses `range(2, 5)` because the first value seeds `largest`. Exercise 6 uses `range(1, 5)` because its prompt numbers each reading.
- Exercise 5 seeds `largest` from the first value rather than from `0`, so negative inputs still work.

## Phase 2 testing notes
- Route every interactive part through `run_cell_with_input`; do not run those cells with `run_cell_and_capture_output`.
- Add boundary inputs that distinguish `>` from `>=`: part 6 should receive a reading of exactly `100` (no warning), and part 10 should receive a reading of exactly `10` (not included in the mean).
- Enforce the intended constructs with AST checks: `ast.While` for parts 4 and 8, and a nested `ast.For` for part 9.

## WJEC command words
The notebook uses command words only where the gap implements that pattern:
- exercises 1, 2, 5, 7 and 10: totals, means and largest values
- exercise 3: a repeat count decided by the user at run time
- exercise 6: a warning when a reading is above a threshold
- exercise 8: stopping when a rogue value is entered

## Worked Example
For exercise 7, trace the values:

```python
total = 0
count = 0
for reading_number in range(1, number_count + 1):
    print("Enter a number:")
    number_input = input()
    number = int(number_input)
    total = total + number
    count = count + 1
mean = total / count
print(f"Mean: {mean}")
```

With 4, 5 and 6 the total becomes 15 and the count becomes 3, so the mean is 5.0. Emphasise that the total and count are initialised once, before the loop, and updated once per reading.
