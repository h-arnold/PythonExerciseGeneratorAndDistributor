# Teaching Notes: Iteration Modify For Loops

## Prerequisites

- Sequence construct: variables, `print()`, arithmetic, f-strings, and casting with `str()`.
- Selection construct: `if` statements, comparison operators, and the modulus operator `%`.
- No prior iteration experience is assumed: `for` and `range()` are introduced in this notebook.

## Common Misconceptions

- **The stop value is excluded.** Students often write `range(1, 10)` when they want 1 to 10 inclusive. Point them back to the `range()` table in the notebook introduction.
- **The loop variable is not the output.** In `range(4)` the variable takes `0, 1, 2, 3`; that is why exercise 2 prints `count + 1`.
- **Indentation controls what repeats.** A line after the loop, dedented to the left margin, runs once. Exercise 5 is the first place this matters.
- **An accumulator must start before the loop.** In exercises 4, 8, 9 and 10, `total`, `progress` and `line` are created before the loop that updates them.
- **Changing the repeat count does not change the step.** Exercise 6 needs both the range stop and the displayed table changed, because the loop is producing the multiplier as well as the count.
- **Nested loops need two different variables.** Exercise 9 keeps `row` for the outer loop and `repeat` for the inner loop; reusing one name causes confusing output.

## Teaching Approach

1. Run the working code for exercise 1 and count the lines of output together, then ask which number controls the repeats.
2. Introduce the `range()` table before exercise 3, and insist students say the produced values aloud: `range(5, 10)` gives 5, 6, 7, 8, 9.
3. For exercise 5, demonstrate the two-part change: first the countdown, then a dedented print after the loop.
4. For exercises 4, 8 and 10, trace the accumulator on paper: write the variable's value at the end of each pass. For exercise 9, trace the `line` builder row by row.
5. Save exercises 9 and 10 for a guided walkthrough. Both are deliberate step-ups, and exercise 9 is the first nested loop students see.

## Worked Example

Exercise 9 solution:

```python
for row in range(1, 6):
    line = ""
    for repeat in range(row):
        line = line + "*"
    print(line)
```

Trace the first two rows:

| Pass | `row` | Inner values of `repeat` | `line` when printed |
|---|---|---|---|
| 1 | 1 | 0 | `*` |
| 2 | 2 | 0, 1 | `**` |

The outer loop controls how many rows are printed; the inner loop controls how many stars each row receives.

## Marking Notes

All ten parts are graded on exact stdout, with no input. The solution notebook passes; the untouched student notebook fails every part by design, so a learner can see progress part-by-part in the self-check table.

Exercise 7 accepts either an `if` test for odd numbers or a `range()` that steps through the odd numbers directly; both produce the required output. The lesson focus is the result, so do not require one fixed implementation.
