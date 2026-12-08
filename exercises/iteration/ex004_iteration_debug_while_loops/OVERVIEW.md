# Teaching Notes: Debug While Loops

## Prerequisites

- Sequence construct: variables, `print()`, `input()`, arithmetic, f-strings, and casting read values with `int()` (taught in sequence ex006/ex007)
- Selection construct: `if` statements, comparison operators, the modulus operator `%`, and the logical operators `and` and `or`
- `ex003_iteration_modify_while_loops`: condition-controlled `while` loops, updating a loop variable, running totals, `if` inside a loop, and the rogue-value sentinel pattern
- No `for` loops, lists, dictionaries, or functions are used or required

## Common Misconceptions

- **A `while` header is nearly finished without a colon.** Part 1 raises a `SyntaxError` pointing at the `while` line; students must read the header as a line that ends with `:`.
- **Anything after the loop is part of the loop.** Part 2 shows that indentation decides membership: `print("Done")` at body level runs on every lap instead of once at the end.
- **A loop condition is tested after the body.** Part 3 prints nothing because `count > 3` is already false; the condition is tested before the first lap, so the body never runs.
- **The loop variable is printed with the value it had before the update.** Part 4 increases `count` before printing, so the first value is skipped and an extra value appears at the end.
- **Reading the next value before using the current one is harmless.** Part 5 drops the first value and adds the rogue value because the read block sits before the accumulator update.
- **Resetting and printing inside the loop are harmless.** Part 6 restarts the total on every lap and prints a running total instead of one final total.
- **Text from `input()` can be added to a number.** Part 7 stores the entry as text and replaces the total; the cast and the accumulator update must both be corrected.
- **`or` means "both conditions must hold".** Part 8 uses `or` for an inclusive range, which almost every number passes; `and` is needed for a value that is both at least 10 and at most 20.
- **A counter only needs to exist.** Parts 8 and 9 reset counters inside the loop, so they never grow past the final lap's value.
- **`or` in a `while` condition is interchangeable with `and`.** Part 10 keeps looping while either stopping condition is true, so it overshoots both limits; it also starts the counter at 1.

## Teaching Approach

1. Work through parts 1–5 quickly if needed: each has exactly one fault, and parts 1 and 2 teach students to read the error message and the indentation before hunting through the logic.
2. Insist on a trace for parts 3, 4 and 5: students write the value of the loop variable or total at the start and end of each lap, then say which line changes it.
3. For part 5, make students point at the read-before-loop and read-at-end-of-body pattern. The repeated read is deliberate; moving the read block is the fix, not deleting the first read.
4. For parts 6–9, fix the faults in the order they reveal themselves and re-run after each single fix. Part 9 is the three-bug capstone: remove the reset, change `or` to `and`, then accumulate instead of replace.
5. Save part 10 for a guided walkthrough. Trace the two stopping conditions separately, then show how `and` stops at the first false condition while `or` waits for both to be false.

## Notes for the teacher

- The student notebook titles and task text define the goal and expected output without describing the code change; the catalogue in `README.md` and the solution notebook's teacher notes are the only places the faults are named.
- Part 1 raises a `SyntaxError` in both the read-only and the editable cells until fixed — that is the expected scaffold failure, not a notebook mistake.
- Part 4 is graded on behaviour plus statement order: an output-only workaround such as starting the count at 0 would mask the ordering misconception, so the self-check also asks for the print before the update.
- Part 5 is graded on behaviour plus read/update order so that a student cannot pass by hard-coding the total.
- Part 8 expects the two range comparisons to be joined with `and` because this part recaps the logical-operator work from selection; both endpoints are covered by the alternate input case.
- Revisiting `or`-versus-`and` in parts 8, 9 and 10 is deliberate spacing: the same logical-operator misconception appears first inside an `if`, then inside an `if` in a sentinel loop, then in a compound `while` condition.

## Phase 2 testing notes

- Route parts 5, 7, 8 and 9 through `run_cell_with_input`; never run them with `run_cell_and_capture_output`, or the checks will block on `input()`.
- Give parts 5, 7, 8 and 9 a second input case with different values so a hard-coded result fails. The alternate cases in `tests/expectations.py` already do this.
- Enforce the intended constructs with AST checks where output alone can be faked: a `while` loop in every part, print-before-update in part 4, accumulate-before-read in part 5, no accumulator reset and no in-loop total print in part 6, an `int()` cast and accumulator in part 7, `and` plus no counter reset in part 8, `and` plus no reset and an accumulator in part 9, and `and` plus a counter initialised to 0 in part 10.
- Keep the explanation checks (`explanation1` … `explanation10`, minimum length 50) alongside the behaviour checks, as in the other debug sets.
- Enforce one thing per line with `tests/construct_checks.py` in both the pytest suite and the self-checker. Compact-but-correct fixes such as `number = int(input())` must fail the style row even though the output is right.

## WJEC command words

The notebook uses command words only where the corrected program genuinely implements that pattern, woven into the task text and never in a title:

- part 5: *"output the total of all numbers entered"* with *"stop when a rogue value…"*
- part 7: *"prompt the user to input three numbers"* and *"output the total of all numbers entered"*
- part 9: *"output the total…"* with *"stop when a rogue value…"*

Prompts are written as `print("…")` followed by `input()` on separate lines, and expected output shows each entry as `[Input: value]`.

## Worked Example

For part 10, trace the corrected program:

```python
value = 1
doubles = 0
while value < 20 and doubles < 4:
    value = value * 2
    doubles = doubles + 1
print(f"Value: {value}")
print(f"Doubles: {doubles}")
```

| Lap | `value` at condition | `doubles` at condition | Condition | Value after lap | Doubles after lap |
|---|---|---|---|---|---|
| 1 | 1 | 0 | True | 2 | 1 |
| 2 | 2 | 1 | True | 4 | 2 |
| 3 | 4 | 2 | True | 8 | 3 |
| 4 | 8 | 3 | True | 16 | 4 |
| 5 | 16 | 4 | False (`doubles < 4` is false) | 16 | 4 |

The `and` needs both conditions to be true. With `or`, the loop would keep going because `value < 20` is still true after four doublings, producing 32 and 6 instead of 16 and 4.
