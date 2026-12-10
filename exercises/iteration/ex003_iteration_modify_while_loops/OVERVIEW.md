# Teaching Notes: Iteration Modify While Loops

## Prerequisites

- Students should know: variables, `print()`, `input()`, casting with `int()`, arithmetic, f-strings, `if`/`elif`/`else`, comparison and logical operators, `for` loops, `while` loops, and the rogue-value sentinel pattern.
- Previous exercises: `ex001_iteration_modify_for_loops`, `ex002_iteration_debug_for_loops`. The `while` loop and rogue-value sentinel pattern are taught in teacher-led lessons before this exercise, as noted in `OrderOfTeaching.md`.

## Common Misconceptions

- Forgetting to update the loop variable, so the loop never ends.
- Updating the loop variable before the value is used, so a value is skipped or the last value is lost.
- Treating the rogue value as data, for example adding `-1` to a total.
- Putting the prompt/read block only before the loop, so the loop never reads a new value.
- Using `if` where the repeated action needs `while`, or `while` where a single decision needs `if`.
- Part 5: forgetting that `attempts` starts at `1`, so `attempts < 5` really allows five tries.
- Part 8: counting `0` as positive.
- Part 10: seeding `largest` with `0` instead of the first number, which fails for all-negative input.

## Teaching Approach

1. Recap the shape of a `while` loop: initialise, test, run the body, update, test again.
2. Trace exercise 1 together, writing the value of `count` after each pass.
3. For exercises 4–5, point out that the `if` is *inside* the loop, so it is checked once per repetition.
4. For exercises 6–10, insist on the read-before, read-at-the-end pattern. Ask students to point to the line where the rogue value leaves the loop.
5. Use the expected output as the specification: students should compare their transcript line by line, including prompts.

## WJEC command words

The task statements use WJEC phrasing where the change genuinely matches the pattern: *"output the total"* (part 2), *"warn the user if"* (parts 4 and 7), *"stop when a rogue value (-1) is entered"* (parts 6 and 8), *"output the mean"* (part 9) and *"output the largest"* (part 10). Keep the focus on the Python pattern the phrase implies; no pseudocode translation is needed in the notebook.

## Worked Example

Part 6 changes a sentinel from `0` to `-1`. The important steps are:

1. Change both prompt strings so the user is told which value stops the program.
2. Change the loop condition to `number != -1`.
3. Leave the read block at the end of the body, so the next value is read before the condition is tested again.

The rogue value is never added: the loop body only runs when `number != -1`.
