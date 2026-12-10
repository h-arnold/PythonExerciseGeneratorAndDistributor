# Teaching Notes: Debug For Loops

## Prerequisites

- Sequence construct: variables, `print()`, `input()`, arithmetic, f-strings, and casting read values with `int()` (taught in sequence ex006/ex007)
- Selection construct: `if` statements, comparison operators, and the modulus operator `%`
- `ex001_iteration_modify_for_loops`: count-controlled `for` loops, `range(start, stop, step)`, running totals, and nested loops
- No `while` loops, lists, dictionaries, or functions are used or required

## Common Misconceptions

- **The loop header is "nearly finished" without a colon.** Part 1 raises a `SyntaxError` pointing at the `for` line; students must learn to read the header as a line that ends with `:`.
- **Any line after a `for` line is the body.** Part 2 shows that only indented lines belong to the loop; without indentation Python raises an `IndentationError` instead of guessing.
- **The stop value is included.** Part 3 (`range(1, 5)` printing only to 4) revisits the most persistent `range()` misconception, this time as missing output rather than a wrong count.
- **A descending range works by swapping start and stop.** Part 4 produces no output at all because `range(5, 0)` steps upwards; students must supply the negative step, not just reorder the bounds.
- **Changing the loop variable changes the loop.** Part 5 taps the belief that `lap_number = lap_number + 1` will shift the sequence; `range()` supplies the next value regardless, so the assignment only corrupts the value being printed.
- **Initialising and printing inside the loop are harmless.** Parts 6 and 9 both reset the accumulator inside the loop (`total = 0` in the body); part 6 also prints the running total on every lap — placement relative to the loop is the bug, not the arithmetic.
- **Text from `input()` can drive `range()` directly.** Part 7 fails with a `TypeError` until the count is cast with `int()` on its own line. The second fault, `total = number`, shows the difference between replacing a total and accumulating onto it.
- **`% 2 == 0` means "odd".** Part 8 inverts the parity test; combined with an excluded stop value, fixing only one fault still leaves wrong output, which is deliberate.
- **Asking once before the loop is enough.** Part 9 reuses the first reading on every lap because the prompt/input block sits outside the loop; the whole prompt/input block must move inside the loop — changing the divisor alone will not fix it.
- **Nested loops only need different bounds.** Part 10 separates the three nested-loop faults — outer start, inner count, and print placement — so students fix them one at a time and re-run to see each partial improvement.

## Teaching Approach

1. Work through parts 1–5 quickly as a class if needed: each has exactly one fault, and parts 1, 2 and 7-style crashes teach students to read the error message before hunting through the code.
2. Insist on a trace for parts 3, 4 and 5: students write the values `range()` produces beside the values actually printed, and say aloud which value is supplied by `range()` and which is changed in the body.
3. For parts 6 and 9, trace the accumulator lap by lap in a table (`total` at the end of each lap). The reset-inside-the-loop fault is obvious once the table shows the total restarting.
4. For part 9, fix the faults in the order they reveal themselves: move the prompt/input block inside the loop first (one reading per lap), then move the reset before the loop, then correct the divisor. Re-running after each single fix is the intended strategy for parts 6–10.
5. Save part 10 for a guided walkthrough. Trace row 1 and row 2 separately, and make students point at the exact indentation level of the `print(line)` line before and after the fix.

## Notes for the teacher

- The student notebook never names a bug or an error category in its titles, task text, or explanation prompts; the catalogue above and the solution notebook's teacher notes are the only places the faults are named.
- Parts 1 and 2 raise `SyntaxError`/`IndentationError` in both the read-only and the editable cells until fixed — that is the expected scaffold failure, not a notebook mistake. The self-checker reports these parts as failing until the code runs.
- Part 5 is graded on behaviour plus the explanation, but an output-only workaround (starting `range()` at 0 and keeping the `+ 1`) would mask the misconception; the tests therefore also check that the corrected code no longer assigns to the loop variable.
- Part 8 accepts either `number % 2 != 0` or `number % 2 == 1`; the lesson focus is selecting odd numbers up to and including 15.
- Revisiting earlier faults in harder contexts (excluded stop value in parts 3 and 8; accumulator reset in parts 6 and 9) is deliberate spacing, not repetition for its own sake.
- The `int()` casts in parts 7 and 9 are deliberate: numeric input inside a loop needs a cast, and students have already met casting in the sequence strand. The verifier reports these as `data_types` warnings for iteration; that is expected.

## Phase 2 testing notes

- Route parts 7 and 9 through `run_cell_with_input`; never run them with `run_cell_and_capture_output`, or the checks will block on `input()`.
- Give parts 7 and 9 a second input case with different values (for example a different count/total and different readings) so a hard-coded result fails.
- Enforce the intended constructs with AST checks where output alone can be faked: no assignment to the loop variable in part 5, a nested `for` plus a row print after the inner loop in part 10, and an `if` inside the loop in part 8.
- Keep the explanation checks (`explanation1` … `explanation10`, minimum length 50) alongside the behaviour checks, as in the other debug sets.
- Enforce one thing per line (§3.9) with the exercise-local `tests/construct_checks.py` helper in both the pytest suite and the self-checker. Compact-but-correct fixes such as `number_count = int(input())` or `print("Total: " + str(total))` must fail the style row even though the output is right.
- The `Code style` rows pass on the untouched scaffold for parts 3–10 because the buggy code is already stepwise; the behaviour and explanation rows remain the initial-failure signal for those parts. Expect eight initially-green style rows under partial credit.

## WJEC command words

The notebook uses command words only where the corrected program genuinely implements that pattern, woven into the task text and never in a title:

- part 7: *"output the total of all numbers entered"* (with *"prompt the user to input…"* for the count and each number)
- part 9: *"output the mean of the readings entered"* over four readings

Prompts are written as `print("…")` followed by `input()` on separate lines, and expected output shows each entry as `[Input: value]`. No rogue-value part is included, so no `while` loop is needed.

## Worked Example

For part 10, trace the first two rows of the corrected program:

```python
for row in range(1, 5):
    line = ""
    for star in range(row):
        line = line + "*"
    print(line)
```

| Pass | `row` | Inner values of `star` | `line` when printed |
|---|---|---|---|
| 1 | 1 | 0 | `*` |
| 2 | 2 | 0, 1 | `**` |

The outer loop controls how many rows are printed; the inner loop controls how many stars each row receives; and the `print(line)` line must sit after the inner loop but still inside the outer loop, so each finished row prints exactly once.
