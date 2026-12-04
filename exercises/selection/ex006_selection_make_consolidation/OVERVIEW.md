# Overview — Selection Make Consolidation

## Prerequisites

Before attempting this exercise, students should be comfortable with:

- `print()` and `input()`, with the prompt written as a separate `print()` line
- Casting with `int()` and `float()`
- Variables, meaningful names and UPPER_CASE constants
- `if`, `if` / `else` and `if` / `elif` / `else` chains
- Comparison operators `==`, `!=`, `<`, `>`, `<=` and `>=`
- Logical operators `and`, `or` and `not`, including brackets around a mixed group
- Arithmetic `+`, `-`, `*`, `/`, `//`, `%` and `**`, plus `round()`
- f-strings for output

Recommended prior exercises: `sequence` `ex002`–`ex015` and `selection` `ex001`–`ex005`.

This notebook is the final selection exercise before the Iteration strand. It deliberately does not use loops, lists, functions or files.

## Expected Progression

| Exercise | Scenario | Selection patterns | Sequence patterns reused | Scaffolding |
|---|---|---|---|---|
| 1 | Cold weather warning | `if` / `else`, `<` | prompt/read/cast, f-string-free output | Step-by-step instructions |
| 2 | Cinema child discount | constants, `<=`, `if` / `else` | prompt/read/cast, f-string | Step-by-step instructions |
| 3 | Exam grade bands | constants, `>=`, `if` / `elif` / `elif` / `else` | prompt/read/cast | Step-by-step instructions |
| 4 | Safe temperature range | constants, `and`, `>=`, `<=`, `if` / `else` | prompt/read/cast | Required constructs stated |
| 5 | Museum free entry | constants, `or`, `<`, `>=`, `if` / `else` | prompt/read/cast | Required constructs stated |
| 6 | Uniform check | `!=`, `not` with `==`, `if` / `elif` / `else` | two string inputs | Required constructs stated |
| 7 | Shop discount | constants, `and` with bracketed `or`, `if` / `else` | `*`, `//`, `-`, four inputs | Scenario, output contract and a short construct checklist |
| 8 | Coach trip | constants, `==`, `if` / `elif` / `else`, a second `if` for the last coach | `+`, ceiling `//`, `%` | Scenario, output contract and a narrower construct checklist |
| 9 | Garden turf order | constants, `>=`, `if` and `if` / `elif` / `else` | `float()`, `**`, `*`, `/`, `round()` | Scenario, output contract and broad technique reminders |
| 10 | Leisure centre booking | constants, `not`, `and` with bracketed `or`, `if` / `elif` / `else` | `*`, `+`, `-`, `//`, three inputs | Scenario, output contract and bare construct requirements only |

## WJEC Command-Word Mapping

Each phrase below is woven into the exercise's **Task** text rather than listed on a separate labelled line.

| Exercise | WJEC phrasing woven into the task |
|---|---|
| 1 | *"warn the user if the temperature is below 18"* |
| 2 | *"if a child discount has been earned, output the discounted ticket price"* |
| 3 | *"output the grade that has been earned"* |
| 4 | *"warn the user if the temperature is outside the safe range"* |
| 5 | *"if free entry has been earned, output the free-entry message"* |
| 6 | *"warn the user if the shirt is not white"* |
| 7 | *"if a discount has been earned, output the discounted total"* |
| 8 | *"output the total number of coaches needed"* |
| 9 | *"output the total cost of the turf"* |
| 10 | *"output the total cost and the pass type"* |

The command word is task wording only. Students should recognise the phrase and map it to the Python pattern; no pseudocode translation is required.

## Common Misconceptions

1. **Leaving out the prompt line.** Students who write `int(input("Enter your age: "))` produce the right value but the wrong transcript. The notebook uses the WJEC prompt pattern of `print("…")`, then `input()`, then a cast on its own line.

2. **Casting too early or too late.** Strings must be converted before comparison or arithmetic. Watch for `TypeError` when a student compares `age_input` (text) with a number.

3. **Boundary errors.** Exercise 2 uses "12 or under", exercise 3 uses "80 or more", and exercise 4 includes both ends of the range. Encourage students to test the exact boundary value as well as one value either side.

4. **`=` instead of `==`.** This is common in `if` conditions. A syntax error points at the condition line, so ask students to read that line aloud.

5. **`and` / `or` confusion.** Exercise 4 needs both checks to pass (`and`); exercise 5 needs either check to pass (`or`). Ask: "Is one enough, or do both have to be true?"

6. **Missing brackets.** In exercises 7 and 10, `member == "yes" and total >= 40 or age >= 60` gives the wrong result because `and` binds more tightly than `or`. The bracket group is part of the requirement, not decoration.

7. **Applying a discount to the wrong value.** In exercise 7 the tenth is taken from the total, and the discounted total is printed. In exercise 10 the discount is calculated after the booking fee has been added, so a non-member never receives it.

8. **Ceiling division and modulus.** Exercise 8 uses `(total + seats - 1) // seats` to round up, then `%` to find the last coach. Model both with a small number before students code them. The `if last_coach == 0` step is needed because a full coach should report 50, not 0.

9. **Float output.** Exercise 9 accepts a decimal side length, so the area prints as `64.0`, not `64`. `round(cost, 2)` also removes trailing zeros, so `£259.2` is correct and `£259.20` is not.

10. **Cells are independent.** A variable created in exercise 3 is not available in exercise 4. Each tagged cell is run on its own.

## Suggested Teaching Approach

### Lesson outline (50–60 minutes)

| Phase | Time | Activity |
|---|---|---|
| Recall | 5 min | Quickly rehearse `if` / `elif` / `else`, constants and the three logical operators using the cheat sheets |
| Model | 10 min | Work through exercise 1 together, modelling the prompt/read/cast sequence and the two branches |
| Guided practice | 20 min | Students complete exercises 2–6; circulate and check boundary values |
| Independent practice | 15 min | Students attempt exercises 7–9; encourage planning on paper before typing |
| Challenge and review | 10 min | Exercise 10 as a challenge; run the self-check and discuss any failures as a class |

### Scaffolding and hints

- **Exercise 1:** Point to the four steps in the task. Ask "Which line reads the text?" and "Which line turns it into a number?" before "Which line decides?"
- **Exercise 2:** Ask students to test age 12 and age 13. The boundary is the learning point.
- **Exercise 3:** Ask why the highest mark must be checked first. A student who checks `PASS_MARK` first will award a Pass to a Distinction score.
- **Exercise 4:** Ask "Does the temperature have to be both at least 18 and at most 25, or is one enough?" Then connect the answer to `and`.
- **Exercise 5:** Ask the same question for "under 5 or 65 and over" to contrast `or` with `and`.
- **Exercise 6:** Remind students that `not trainers_clean == "yes"` is the same idea as `trainers_clean != "yes"`, but the task asks them to practise `not`.
- **Exercise 7:** Get students to write the condition in words first: "member AND (spend enough OR senior)". Then translate each capitalised word.
- **Exercise 8:** Work through 63 people on the board: two coaches, 13 in the last coach. Then try 50 and 100 to show the exact-full case.
- **Exercise 9:** Remind students that `** 2` is squaring and that `float()` is needed because the side length may be a decimal.
- **Exercise 10:** Suggest three separate stages: total cost, discount, pass type. Test a non-member and a member separately before combining.

### Extension ideas

- Ask students to add a second warning to exercise 6, so both uniform problems are reported instead of only the first.
- Ask students to change exercise 8 so it also reports the cost of the coaches at a given price per coach.
- Ask students to write a new exercise 11 for a scenario of their choice that uses at least one `and`, one `or` and one `elif`.
- For students who finish early, ask them to rewrite one decision using the opposite condition and swap the branches, then explain why the behaviour is unchanged.

## Worked Examples (board-ready)

### Worked Example A — Bracketed condition (Exercise 7)

A member spends £50 and is 30 years old.

- `total = 10 * 5 = 50`
- Member is `yes`.
- `total >= 40` is true, so the bracket group is true.
- The whole condition is true, so the discount is earned.
- `discount = 50 // 10 = 5`
- `total = 50 - 5 = 45`
- Output: `Discount applied: £45`

### Worked Example B — Ceiling division and last coach (Exercise 8)

55 pupils and 8 adults give 63 people.

- `coaches_needed = (63 + 50 - 1) // 50 = 112 // 50 = 2`
- `last_coach = 63 % 50 = 13`
- 13 is not 0, so it stays 13.
- Output: `Total people: 63`, `Two coaches needed`, `People in the last coach: 13`

With 150 people, the same steps give `(150 + 49) // 50 = 3` coaches and `150 % 50 = 0`, so the last coach reports 50 people and the output uses `3 coaches needed`.

### Worked Example C — Two-stage calculation (Exercise 9)

A lawn has side 8 m.

- `area = 8.0 ** 2 = 64.0`
- `cost = 64.0 * 4.5 = 288.0`
- `area >= 50`, so `discount = 288.0 / 100 * 10 = 28.8`
- `cost = 288.0 - 28.8 = 259.2`
- `259.2 >= 200`, so the band is `Large order`
- Output: `Area: 64.0 square metres`, `Total cost: £259.2`, `Order band: Large order`
