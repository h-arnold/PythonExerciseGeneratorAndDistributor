# Order of teaching — Selection

These exercises are intended to be taught in the following order:

1. [**Selection Modify Basics**](./ex001_selection_modify_basics/)

[Supporting docs](./ex001_selection_modify_basics/)
[Notebook](./ex001_selection_modify_basics/notebooks/student.ipynb)

- Focus: Simple `if` statements (exercises 1–5) and `if-else` logic (exercises 6–10) with `==`, `!=`, `<`, and `>` comparison operators. Students modify working programs by changing the condition value, comparison operator, threshold number, or output message.
- Type: Modification exercises (10 parts) where students change existing working code to meet new requirements.
- Purpose: Introduce selection as a way to make decisions in code. Students learn how changing a condition or message affects program behaviour without the complexity of writing from scratch.
- Comparison operators covered: `==` (ex1, ex7, ex9), `!=` (ex3, ex5, ex10), `<` (ex4), `>` (ex2, ex6, ex8)

3. [**Selection Modify: Elif Chains, Boundaries and Constants**](./ex003_selection_modify_elif_boundaries/)

[Supporting docs](./ex003_selection_modify_elif_boundaries/)
[Notebook](./ex003_selection_modify_elif_boundaries/notebooks/student.ipynb)
[Constants intro](./additional-resources/constants-intro.md)

- Focus: Introduces the boundary operators `<=` and `>=` and the habit of storing fixed values in UPPER_CASE **constants**, then modifying `if`/`elif`/`else` chains (including multi-`elif` chains) so students change constant values, operators, and messages. All output uses f-strings; arithmetic (`+`, `*`, `//`, `%`, `round()`) is used inside conditions.
- Type: Modification exercises (10 parts). Exercises 1–3 are pure refactors (extract literals into constants, behaviour unchanged); exercises 4–10 keep the constant habit and require changing the constant value and/or operator as difficulty rises. `elif` chains grow from one `elif` (ex6–7) to two (ex8), three (ex9), and a multi-branch chain that also changes the cost formula (ex10).
- Purpose: Extend selection beyond `==`/`!=`/`<`/`>` and build good practice around named constants before students meet functions. Builds directly on `ex001`.
- Prerequisite reading: [Introduction to Constants](./additional-resources/constants-intro.md)

2. [**Selection Debug If Then Else**](./ex002_selection_debug_if_then_else/)

[Supporting docs](./ex002_selection_debug_if_then_else/)
[Notebook](./ex002_selection_debug_if_then_else/notebooks/student.ipynb)

- Focus: Debugging syntax errors, logic errors, and mixed errors in `if-else` statements. Exercises cover missing colons, wrong operators (`=` vs `==`/`>=`/`>`), missing indentation, unquoted strings, swapped branches, off-by-one comparisons, missing `else` clauses, and wrong variable names.
- Type: Debug exercise (20 parts) with graduated difficulty: 1 error → 5 errors per exercise.
- Purpose: Build debugging skills by having students identify and fix common beginner mistakes in selection statements.

4. [**Selection Modify: Logical Operators**](./ex004_selection_modify_logical_operators/)

[Supporting docs](./ex004_selection_modify_logical_operators/)
[Notebook](./ex004_selection_modify_logical_operators/notebooks/student.ipynb)

- Focus: Combines comparisons with the logical operators `and` (ex1, ex5, ex7–10), `or` (ex2–3, ex6, ex9–10), and `not` (ex4, ex8, ex10), including a bracketed `and`/`or` group (ex9). Exercises 1–4 use no constants so the focus stays on the operator; constants return in exercises 5–10 and stay fixed while students change branch logic and messages. All output uses f-strings; arithmetic (`+`, `*`, `//`, `-`) is used for totals and a tenth-off discount (ex7, ex10).
- Type: Modification exercises (10 parts) where students extend a simpler single-check starter into a combined check and rewrite both messages.
- Purpose: Teach pupils to express "both", "either", and "not" conditions in code. Builds directly on `ex001` and `ex003`.

5. [**Selection Gaps: Recap**](./ex005_selection_gaps_recap/)

[Supporting docs](./ex005_selection_gaps_recap/)
[Notebook](./ex005_selection_gaps_recap/notebooks/student.ipynb)

- Focus: A ten-part gap-fill recap of every selection pattern taught so far: `if` / `else` from the first part; `if` / `elif` / `else` from part 3; `==`, `!=`, `<`, `>` and `<=` / `>=`; constants; `and`, `or` and `not`; a bracketed `and` / `or` group; and multi-branch chains with f-strings and arithmetic. WJEC command words are used where the gap naturally implements the pattern.
- Type: Gap-fill exercises (10 parts). Every decision finishes with an `else` branch. Exercises 1–2 are `if` / `else`; 3–5 introduce and extend `if` / `elif` / `else`; 6–10 bring in `or`, `not`, bracketed `and` / `or`, and larger multi-branch chains.
- Purpose: Consolidate the selection strand before moving on to iteration. Students compose complete decision constructs rather than only editing existing ones, and the early introduction of `else` avoids leaving a branch unhandled.
- Prerequisite reading: [Selection cheat sheet](./additional-resources/selection-cheat-sheet.md), [Constants introduction](./additional-resources/constants-intro.md), [Logical operators cheat sheet](./additional-resources/logical-operators-cheat-sheet.md)

6. [**Selection Make: Consolidation**](./ex006_selection_make_consolidation/)

[Supporting docs](./ex006_selection_make_consolidation/)
[Notebook](./ex006_selection_make_consolidation/notebooks/student.ipynb)

- Focus: Writing complete selection programs from scratch while reusing the sequence strand. Exercises move from a single `if` / `else` warning through constants, `if` / `elif` / `else` chains, `and`, `or`, `not`, `!=`, and bracketed `and` / `or`, and finish with multi-step programs that combine selection with arithmetic (`+`, `-`, `*`, `/`, `//`, `%`, `**`), `round()`, `int()` / `float()` casting, and f-strings.
- Type: Make exercises (10 parts). Scaffolding decreases across the notebook: exercises 1–3 give step-by-step instructions, exercises 4–6 state the required constructs, exercises 7–9 give a scenario and output contract with a progressively less detailed construct checklist, and exercise 10 gives only the bare construct requirements needed to succeed.
- Purpose: Complete the selection strand before iteration. Students build independence by composing decisions themselves, and the final parts deliberately require several patterns to be applied together rather than practised in isolation.
- Prerequisite reading: [Selection cheat sheet](./additional-resources/selection-cheat-sheet.md), [Constants introduction](./additional-resources/constants-intro.md), [Logical operators cheat sheet](./additional-resources/logical-operators-cheat-sheet.md)
