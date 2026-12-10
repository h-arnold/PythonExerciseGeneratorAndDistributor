# Overview — Iteration Make For and While Loops

## Prerequisites

Before attempting this exercise, students should be comfortable with:

- `print()` and `input()`, with the prompt written as a separate `print()` line
- Casting with `int()`
- `for` loops with `range()`, including a user-supplied count
- `while` loops with a condition that changes inside the loop
- Accumulators for totals and counts, initialised before the loop
- Rogue-value (sentinel) loops with a read before and at the end of the body
- `if`, `if` / `else` and `if` / `elif` / `else` chains inside loops
- Comparison operators `==`, `!=`, `<`, `>`, `<=` and `>=`
- Logical operators `and` and `or`
- Arithmetic `+`, `-`, `*`, `/`, `%` and `//`
- Nested loops (a loop inside a loop) and f-strings for output

Recommended prior exercises: the `sequence` and `selection` strands and `iteration` `ex001`–`ex005`.

This notebook does not use lists, functions, files or external libraries.

## Expected Progression

| Exercise | Scenario | Loop patterns | Earlier constructs reused | Scaffolding |
|---|---|---|---|---|
| 1 | Star line | `for` with `range(star_count)` | prompt/read/cast, text accumulator | Step-by-step instructions |
| 2 | Times table | `for` with `range(1, 11)` | `*`, f-string | Step-by-step instructions |
| 3 | Countdown | `while` with `>` and an update | casting | Step-by-step instructions |
| 4 | Reading average | `for` with a user-decided count | total accumulator, `/` | Required constructs stated |
| 5 | Password attempts | `while` with `and` | counter, `if` / `else` after the loop | Required constructs stated |
| 6 | Rogue value total | sentinel `while` | accumulator, read before and at the end | Required constructs stated |
| 7 | Hottest day | sentinel `while` with two `if`s | extremum, counter | Scenario and output contract |
| 8 | Star triangle | nested `for` | per-row text accumulator | Scenario and output contract |
| 9 | Hollow rectangle | nested `for` with `if` / `or` | per-row text accumulator | Scenario and output contract |
| 10 | Class marks report | nested `for` with selection | `and`, `or`, `+`, `/` | Bare requirements only |

## WJEC Command-Word Mapping

Each phrase below is woven into the exercise's **Task** text rather than listed on a separate labelled line.

| Exercise | WJEC phrasing woven into the task |
|---|---|
| 1 | *"prompt the user to input the number of stars"* |
| 2 | *"accept the input of a whole number"* |
| 4 | *"prompt the user to input how many readings they will enter"* (decided by the user at run time), *"output the total"*, *"output the mean"* |
| 5 | *"warn the user if the password is wrong"* |
| 6 | *"stop when a rogue value of -1 is entered"*, *"output the total of all lengths entered"* |
| 7 | *"output the largest temperature"*, *"warn the user if a reading is above 30"* |
| 10 | *"output the mean mark"*, *"warn the user if a mark is outside 0 to 100"* |

The command word is task wording only. Students should recognise the phrase and map it to the Python pattern; no pseudocode translation is required.

## Common Misconceptions

1. **Prompt, read and cast fused together.** Students write `int(input("Enter …"))`, which produces the right value but the wrong transcript. The notebook uses `print("…")`, then `input()`, then a cast on its own line.

2. **Accumulator reset inside the loop.** `total = 0` inside the body wipes the total on every lap. In nested loops, though, the per-row `line = ""` *must* be inside the outer loop but outside the inner one.

3. **A `while` loop that never ends.** The condition variable must change in the body: `countdown = countdown - 1`, `attempts = attempts + 1`, or the next `input()`.

4. **Off-by-one with `range()`.** `range(1, 11)` gives 1 to 10. For a numbered set of readings, use `range(1, count + 1)`.

5. **Processing the rogue value.** In exercise 6 the read happens again at the end of the body, and the `while` line tests it *before* the total update. A student who adds first will include `-1`.

6. **Forgetting the second read.** Without the read at the end of a sentinel loop, `length` never changes and the loop never stops.

7. **Password attempts off by one.** Exercise 5 reads once before the loop with `attempts = 1`, so the `attempts < MAX_ATTEMPTS` check gives exactly three reads. Ask students to trace three wrong attempts on paper.

8. **Seeding an extremum with 0.** In exercise 7, `largest` is seeded from the first reading, so negative readings are handled correctly. Seeding with `0` is a common exam-pseudocode habit and is wrong here.

9. **Print placement in nested loops.** In exercises 8 and 9, `print(line)` belongs to the outer loop. If it is indented into the inner loop, one row is printed per star.

10. **Cells are independent.** A variable created in exercise 3 is not available in exercise 4. Each tagged cell is run on its own.

## Suggested Teaching Approach

### Lesson outline (50–60 minutes)

| Phase | Time | Activity |
|---|---|---|
| Recall | 5 min | Rehearse `for` / `while`, `range()`, accumulators and the rogue-value pattern with the cheat sheet |
| Model | 10 min | Work through exercise 1 together, modelling accumulator setup, the loop and the print after it |
| Guided practice | 20 min | Students complete exercises 2–6; circulate and check `while` updates and sentinel reads |
| Independent practice | 15 min | Students attempt exercises 7–9; encourage tracing the loop on paper first |
| Challenge and review | 10 min | Exercise 10 as a challenge; run the self-check and compare class means as a group |

### Scaffolding and hints

- **Exercise 1:** Ask "Where must `line` be created so the stars build up instead of resetting?" before students type.
- **Exercise 2:** Point out that the loop variable `i` is used both in the multiplication and in the printed label.
- **Exercise 3:** Trace `countdown = 3` on the board and show the condition check after the last lap.
- **Exercise 4:** Get students to write the numbered prompt first, then the read/cast/add block underneath.
- **Exercise 5:** Ask "How many times will the prompt be read if every attempt is wrong?" and trace it.
- **Exercise 6:** Compare a total with `-1` included and excluded. Ask where the test happens.
- **Exercise 7:** Ask why `largest` starts at the first reading rather than `0`.
- **Exercise 8:** Build row 3 on the board: `line` starts empty, the inner loop adds three stars, then print.
- **Exercise 9:** Write the border condition in words first: "top row OR bottom row OR left column OR right column".
- **Exercise 10:** Suggest three stages inside the inner loop: validate, count a merit, add to the total. Then reset `total` and `merit_count` for each class.

### Extension ideas

- Ask students to add a `while` loop to exercise 1 that re-prompts until the star count is positive.
- Ask students to change exercise 4 so it also outputs the largest reading.
- Ask students to make exercise 8 print a downward triangle, then a pyramid with spaces.
- For students who finish early, ask them to rewrite one `for` loop as an equivalent `while` loop and explain which is clearer.

## Worked Examples (board-ready)

### Worked Example A — Sentinel loop (Exercise 6)

Lengths 10, 15, then `-1`.

- Read `10`: `10 != -1` is true, total becomes 10, read `15`.
- Read `15`: `15 != -1` is true, total becomes 25, read `-1`.
- Read `-1`: `-1 != -1` is false, the body is skipped and the loop ends.
- Output: `Total lengths: 25`. The `-1` was never added.

### Worked Example B — Nested loops (Exercise 8)

Four rows.

- Row 1: `line` starts empty, the inner loop runs once, `line` is `*`, print `*`.
- Row 2: `line` resets, the inner loop runs twice, print `**`.
- Rows 3 and 4 print `***` and `****`.
- The reset happens once per row, so the rows do not keep growing into each other.

### Worked Example C — Class means (Exercise 10)

Class 1 has marks 45 and 85.

- `total` and `merit_count` start at 0 for the class.
- Mark 45: in range, not a merit, `total` becomes 45.
- Mark 85: in range and at least 80, `merit_count` becomes 1, `total` becomes 130.
- `mean = 130 / 2 = 65.0`.
- Output: `Class 1 mean: 65.0`, `Class 1 merits: 1`.
- Both accumulators reset before the next class.
