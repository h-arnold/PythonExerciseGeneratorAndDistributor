# Teaching Notes: Iteration Gaps — For and While Loops

## Prerequisites

Students should already know:

- **Sequence:** `print()`, `input()`, variables, casting with `int()`, f-strings, and arithmetic including `%` and `//`.
- **Selection:** `if` / `elif` / `else`, the comparison operators, and the logical operators `and`, `or` and `not`.
- **Iteration:** `for` loops with `range()`, `while` loops and the loop-variable update, accumulators, reading values inside a loop, and the rogue-value sentinel pattern (read before the loop and again at the end of the body).

Previous exercises: `ex001_iteration_modify_for_loops`, `ex002_iteration_debug_for_loops`, `ex003_iteration_modify_while_loops`, `ex004_iteration_debug_while_loops`.

## Common misconceptions

- **`range()` stops before the end value.** When the task says “up to `finish`”, the stop argument needs `finish + 1` (part 1). Counting down needs a negative step (part 3); a positive step silently produces no output.
- **A `while` loop needs the update line.** Without `count = count - 1` the loop never ends (part 5). The update must run on every pass, so it belongs inside the loop body.
- **Accumulator placement.** `total = 0` goes before the loop, and `total = total + value` goes inside it. Students often initialise inside the loop, which resets the total each pass, or update after the loop, which never runs.
- **Reading inside a loop.** The prompt, `input()` and cast belong inside the loop body (part 4). A common error is reading once before the loop and processing the same value four times.
- **Rogue-value read order.** Part 7 needs a read before the loop and another read at the end of the body. Reading only once repeats forever, and adding the sentinel to the total gives `124` instead of `125`.
- **Prompt style.** New prompts are written as `print("…")` followed by `input()` on the next line. Students may try the inline `input("…")` form; redirect them to the taught pattern.
- **Nested loops.** The inner loop body must use the outer loop variable (parts 8–10). In parts 8 and 10, `line` must be reset to `""` at the start of each row, and the star accumulator belongs inside the inner loop.
- **Logical operators.** In part 6, the condition must keep asking while the password is wrong **and** fewer than 3 attempts have been made. Using `or` asks a fourth time.
- **Indentation.** A missing colon or wrong indentation after a loop header is the most common syntax error in this set.

## Teaching approach

1. Ask students to read the expected output first and state how many repetitions are needed before writing any code.
2. **Parts 1–3** practise writing a short `for` loop inside a supplied program. Part 3 is the first three-argument `range()`; trace the printed values together rather than reading the code line by line.
3. **Part 4** adds the input pattern inside a loop. Demonstrate one pass, then let students complete the loop. Point out that `mean` is calculated after the loop, using the final `total`.
4. **Part 5** switches to `while`. Ask what would happen if the update line were missing, and relate it to the rogue-value pattern from the previous lesson.
5. **Part 6** combines `while` with `and`. Draw a trace table with the inputs `alpha`, `beta`, `gamma`, showing the password, the attempt count and the condition on each pass.
6. **Part 7** is the sentinel loop. Trace `5`, `120`, `-1` together: the warning fires for 120, the sentinel is read but not added, and the total is 125. Discuss why the prompt/read block appears twice.
7. **Parts 8–10** are nested loops. Trace rows 1 and 2 only; students can then predict the rest. For part 8, focus on the inner loop bound (`1` to `row`). For part 9, the inner loop prints every column for each row. For part 10, work out `last_column = row - 1` first, then apply the “first or last” test.
8. Use the self-checker to discuss failures. The important boundary cases are: the stop value in `range()`, 3 attempts versus 4, a number of exactly 100 (no warning) versus 101 (warning), and the first row of a nested pattern.

## Worked example

Part 7, with inputs `5`, `120` and `-1`:

| Step | `number` | Warning printed? | `total` |
| --- | --- | --- | --- |
| Read before loop | 5 | – | 0 |
| Pass 1 | 5 | no | 5 |
| Pass 2 | 120 | yes | 125 |
| Pass 3 | −1 | loop ends, sentinel not added | 125 |

The final output is:

```text
Enter a number (-1 to stop):
Enter a number (-1 to stop):
Warning: number is above 100
Enter a number (-1 to stop):
Total: 125
```
