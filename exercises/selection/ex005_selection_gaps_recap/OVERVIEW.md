# Teaching Notes: Selection Gaps — Recap

## Prerequisites

Students should already know:

- **Sequence:** `print()`, `input()`, variables, casting with `int()`, f-strings, and arithmetic with `+`, `-`, `*` and `//`.
- **Selection:** `if` / `else`, `if` / `elif` / `else`, the comparison operators `==`, `!=`, `<`, `>`, `<=` and `>=`, UPPER_CASE constants, the logical operators `and`, `or` and `not`, and brackets around a mixed `and` / `or` condition.

Previous exercises: `ex001_selection_modify_basics`, `ex002_selection_debug_if_then_else`, `ex003_selection_modify_elif_boundaries`, `ex004_selection_modify_logical_operators`.

## Common misconceptions

- Leaving out the final `else` branch, so one path prints nothing.
- Using `=` instead of `==` in a condition.
- Mixing up `<` and `<=` at a boundary — for example, treating age 11 as old enough in the cinema task.
- Using `and` where the task needs `or` (museum entry), or forgetting the brackets around the either-or group (member discount).
- `not handed_in == "yes"` works, but many pupils find `not (handed_in == "yes")` easier to read; both behave the same.
- Assuming an `elif` branch runs whenever its condition is true, rather than only when the earlier conditions are false.
- Forgetting to cast `input()` to `int()` before comparing numbers.
- In the sports club task, applying the discount to the wrong value or forgetting that `//` rounds down.

## Teaching approach

1. Read the expected output first and trace which branch should run before writing any code.
2. Ask students to list the branches of each decision in English, then translate the list into `if` / `elif` / `else`.
3. Emphasise the final `else` as the catch-all branch. Every part in this notebook is designed to finish with one.
4. Part 3 is the first `elif`. Pause there and compare the chain with two separate `if` statements.
5. Parts 6–10 revisit the logical operators. Ask students to translate the English “and” and “or” into Python, and to use brackets whenever `and` and `or` are mixed.
6. Use the self-checker to discuss failing edge cases, especially the boundary values: age 11 versus 12, temperature 30 versus 31, spend 19 versus 20, and spend 100 versus 99.
7. In part 10, separate the arithmetic from the decision: work out the discount and total first, then choose the membership tier.

## Worked example

For part 5 (cinema entry), trace the three branches with the students:

- `age <= 11` → `Not allowed: too young`
- otherwise, `accompanied != "yes"` → `Not allowed: adult needed`
- otherwise → `Ticket allowed`

Then test the three boundary cases: age 11 with an adult, age 12 without an adult, and age 12 with an adult.
