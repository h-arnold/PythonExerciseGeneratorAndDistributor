# WJEC Algorithm Command Words

> **📋 Scope:** This document is the canonical vocabulary for command-word wording in exercise prompts.
>
> **📋 Scope limit:** Command words are a **task-wording convention**. Do not add WJEC pseudocode listings, pseudocode translators, or side-by-side pseudocode blocks to student notebooks. If a teacher wants the exam link made explicit, put a short note in the exercise-local `OVERVIEW.md`, not in the student notebook.

## Why this exists

WJEC GCSE Computer Science exam questions use recurring command words and phrases, such as *"prompt the user to input…"*, *"output the total…"*, *"warn the user if…"*, and *"stop when a rogue value is entered"*. Students who can recognise these phrases and map them to a Python pattern are better prepared to answer the equivalent pseudocode question.

The goal is recognition and transfer, not pseudocode translation. Use the phrase, then teach the Python pattern that the phrase implies.

## When to use a command word

Use a command word when the graded part genuinely implements that pattern.

- Do **not** force a command word into a part that is only practising syntax (a missing bracket, an unclosed string, a misnamed variable).
- Do **not** repeat the same command word in every part of a notebook. Use it where it carries real meaning.
- Do **not** use a command word from a later construct than the exercise's construct (see [Construct fit](#construct-fit)).
- One command word per part is enough. Add plain-English detail after it where the task needs it.

> **⚠️ Important:** a contrived command word is worse than no command word. If the phrase does not describe the task naturally, leave it out.

## Canonical prompt and input convention

For new exercises, write the prompt as a separate `print()` statement, then read with `input()`, then cast on its own line.

```python
print("Enter temperature:")
temperature_input = input()
temperature = int(temperature_input)
```

Do **not** use the inline form for new exercises:

```python
temperature = int(input("Enter temperature:"))   # ❌ do not use in new exercises
```

Reasons:

- It mirrors the WJEC pattern `output "Enter temperature:"` followed by `input temperature`.
- It makes the prompt text an explicit `print()` statement that tests can inspect.
- It keeps the cast step visible, which is where novice errors happen.

The same rule applies to string input, just without the cast:

```python
print("Enter your name:")
name = input()
```

### Expected-output notation

Show the prompt and the simulated user entry using the `[Input: value]` notation:

```text
Enter temperature: [Input: 21]
It's hot today!
```

Rules:

- Put the prompt and its input on the same line.
- Use one line per prompt when there are several.
- Show program output on the lines below.
- Do not use the older `[⌨️: value]` notation in new exercises.

## Rogue values and sentinel loops

Use a **condition-controlled** `while` loop for a rogue value.

```python
total = 0
print("Enter a number (-1 to stop):")
number_input = input()
number = int(number_input)

while number != -1:
    total = total + number
    print("Enter a number (-1 to stop):")
    number_input = input()
    number = int(number_input)

print("Total:", total)
```

Rules:

- Use `while <condition>:`.
- Do **not** use `while True:`.
- Do **not** use `break`. The loop condition should be the single, visible exit.
- Read once before the loop, and read again at the end of the loop body. The repeated read is deliberate: helper functions are not available until the Subroutines construct.
- Do **not** process the sentinel value. Read it, test it, and leave the loop without adding it to the total.
- Introduce rogue-value exercises only after `while` loops have been taught in the Iteration strand.

> **ℹ️ Note:** the repeated prompt/read block is intentional duplication. Replacing it with a helper function would introduce the Subroutines construct too early.

## Command word register

Use the command word that matches the pattern the exercise is actually teaching.

| Command word | What it asks for | Canonical Python pattern | First construct |
| --- | --- | --- | --- |
| *"prompt the user to input…"* | Ask for a value and store it | `print("Enter …:")`; `value_input = input()`; cast if needed | Sequence |
| *"accept the input of…"* / *"inputs…"* | Read one or more values | The same prompt/read/cast pattern, once per value | Sequence |
| *"output the total…"* | Print an accumulated total | `total = 0`; `total = total + value`; `print("Total:", total)` | Sequence for one value; Iteration for a loop |
| *"output the mean…"* | Print an average | Track `total` and `count`; `mean = total / count`; print | Iteration |
| *"warn the user if…"* | Print a warning when a condition holds | `if condition:` then `print("Warning: …")` | Selection |
| *"if a discount has been earned…"* | Apply a conditional result | `if condition:` then the discounted assignment/print | Selection |
| *"output the largest…"* / *"output the smallest…"* | Track and print an extremum | Seed from the first value; `if value > largest: largest = value` | Iteration + Selection |
| *"take [X] readings…"* / *"over a period of [X] hours…"* | Fixed-count repetition | `for i in range(X):` | Iteration |
| *"decided by the user at run time…"* | A count supplied by the user | `print`/`input`/cast; `for i in range(count):` | Iteration |
| *"stop when a rogue value (-1) is entered…"* | Sentinel-controlled repetition | `while value != -1:` with a read before and at the end of the body | Iteration |

### Fixed-count loops

Use `range(count)` when the prompt does not mention the reading number:

```python
for i in range(4):
    print("Enter reading:")
    reading_input = input()
    reading = float(reading_input)
```

Use `range(1, count + 1)` when the prompt includes the reading number:

```python
for reading_number in range(1, 5):
    print(f"Enter reading {reading_number}:")
    reading_input = input()
    reading = float(reading_input)
```

### Largest and smallest

Seed from the first value where possible. Do not seed with `0` or `999` unless the task explicitly guarantees that every value is within that range; those seeds are common in exam pseudocode but can produce a wrong answer for negative values or values above 999.

## Construct fit

Choose a command word only when its pattern belongs to the exercise's construct or an earlier one.

| Construct | Command words that fit |
| --- | --- |
| Sequence | *"prompt the user to input…"*, *"accept the input of…"*, *"output the total…"* for a single calculated value |
| Selection | *"warn the user if…"*, *"if a discount has been earned…"*, conditional output |
| Iteration | *"take [X] readings…"*, *"decided by the user at run time…"*, *"output the total…"*, *"output the mean…"*, *"output the largest/smallest…"*, *"stop when a rogue value…"* |

Do not use an Iteration command word in a Sequence exercise. Do not use a largest/smallest command word before both Iteration and Selection have been taught.

## Applying command words by exercise type

### Make

The command word is the task specification.

- Write the command-word phrase as part of the task statement. Do not add a separate labelled line.
- Phrase the task using the command word, then add any precise values, labels, or examples the student needs.
- The solution notebook must implement the canonical Python pattern, including the separate prompt and input lines.
- If no command word fits the task naturally, omit it.

````markdown
## Exercise 3 — Total cost

**Task:** Ask for three prices, add them together, and output the total of all numbers entered.

**Expected output:**
```text
Enter price: [Input: 2.50]
Enter price: [Input: 3.00]
Enter price: [Input: 1.50]
Total: 7.0
```
````

### Modify

The command word describes the **behavioural change**, not the code change.

- Write the command-word phrase as part of the task statement. Do not add a separate labelled line.
- Keep early parts to one behavioural change. Add a warning branch or a second output only in later parts.
- Do not name the operator, the variable, or the line to edit.
- The test must assert the new prompt text or threshold is present **and** the old one is absent.

````markdown
## Exercise 4 — Fahrenheit prompt

**Working code:**
```python
print("Enter temperature in Celsius:")
celsius_input = input()
celsius = int(celsius_input)
fahrenheit = (celsius * 9 / 5) + 32
print("Temperature in Fahrenheit:", fahrenheit)
```

**Task:** Change the program so it prompts the user to input the temperature in Fahrenheit and converts it to Celsius instead.
The output label should be `Temperature in Celsius:`.

**Expected output** (when the user types `68`):
```text
Enter temperature in Fahrenheit: [Input: 68]
Temperature in Celsius: 20.0
```
````

### Debug

The command word is the **specification**; the buggy code deviates from it.

- Write the command-word phrase as part of the task statement. Do not add a separate labelled line.
- Put the command word in the task statement, never in the exercise title.
- Do not use the command word to name the bug or the error category.
- Do not add a command word to a syntax-only debug part.
- Keep the `explanationN` prompt neutral. Do not ask "which command word did the program fail?" in the student notebook.
- The test checks the corrected behaviour and, where relevant, that the fix uses the input variable rather than a hard-coded value.

````markdown
## Exercise 3 — Output the total

**Task:** The corrected program should output the total of all numbers entered.

**Expected output:**
```text
Enter number: [Input: 5]
Enter number: [Input: 10]
Total: 15
```
````

### Gap-fill

The command word is the goal of the missing line or block.

- Write the command-word phrase as part of the task statement. Do not add a separate labelled line.
- Keep the `# YOUR CODE HERE` comment focused on the result. Do not name the operator or construct.
- Put any exact prompt string in the surrounding code, and show the prompt in the expected output.
- Make the gap the line implied by the command word: the accumulator update, the `input()` assignment, the loop header, the warning condition, or the sentinel comparison.
- Do not ask the student to write `break`. For a rogue-value gap, the gap is the `while` condition or the sentinel comparison.

````markdown
## Exercise 4 — Running total

**Task:** Complete the program so it outputs the total of all numbers entered.

**Expected output:**
```text
Enter number: [Input: 3]
Enter number: [Input: 4]
Total: 7
```
````

```python
total = 0
for i in range(2):
    print("Enter number:")
    number_input = input()
    number = int(number_input)
    # YOUR CODE HERE — add number to the total
print(f"Total: {total}")
```

## Testing implications

Command words are prose. Tests must grade the behaviour, not the phrase.

- Do **not** assert that the command-word phrase appears in the notebook.
- When the command word implies a prompt, assert that the prompt text shown in the expected output appears in the captured output and that the input value is used. A hard-coded result must fail.
- When a modify task changes prompt wording, assert the new string constant is present and the old one is absent.
- When a command word implies a warning, test at least two inputs: one that triggers the warning and one that does not.
- When a command word implies a total, mean, largest, or smallest, test at least two input cases, including one that would fail if the accumulator, count, or seed were wrong.
- When a command word implies a rogue value, include the sentinel in the input list and assert it is excluded from the result.
- Keep the exercise-local expectations module as the single source of prompt text and input cases.

## Coverage

Track new command-word exercises here as they are added. Do not add existing exercises retrospectively.

| Exercise key | Construct | Type | Command word |
| --- | --- | --- | --- |
| ex002_iteration_debug_for_loops | Iteration | debug | *"prompt the user to input…"*, *"output the total of all numbers entered"*, *"output the mean of the readings entered"* |
| ex005_selection_gaps_recap | Selection | gaps | *"warn the user if the temperature is above 30"*, *"if free entry has been earned, output the free-entry message"*, *"warn the user if the homework has not been handed in"*, *"if a discount has been earned, output the discounted message"* |
| ex006_selection_make_consolidation | Selection | make | *"warn the user if…"*, *"if a child discount has been earned…"*, *"output the grade…"*, *"if free entry has been earned…"*, *"if a discount has been earned, output the discounted total"*, *"output the total number of coaches needed"*, *"output the total cost of the turf"*, *"output the total cost and the pass type"* |
| ex003_iteration_modify_while_loops | Iteration | modify | *"output the total…"*, *"warn the user if…"*, *"stop when a rogue value…"*, *"output the mean…"*, *"output the largest…"* |
| ex006_iteration_make_for_and_while | Iteration | make | *"prompt the user to input…"*, *"accept the input of…"*, *"output the total…"*, *"output the mean…"*, *"warn the user if…"*, *"stop when a rogue value (-1) is entered…"*, *"output the largest…"* |
| ex001_subroutines_modify_basics | Subroutines | modify | *"prompt the user to input…"* |
| ex001_subroutines_refactor_procedures_and_functions | Subroutines | refactor | *"output the total…"*, *"warn the user if…"*, *"output the grade…"*, *"prompt the user to input…"*, *"output the mean…"*, *"if a discount has been earned…"*, *"stop when a rogue value (-1) is entered…"* |

## Checklist for new exercises

- [ ] The command word describes the task naturally; it is not contrived.
- [ ] The command word belongs to the exercise's construct or an earlier one.
- [ ] The command-word phrase appears naturally in the task statement; it is not a separate labelled line.
- [ ] The prompt is written as `print("…")` followed by `input()` on separate lines.
- [ ] The expected output uses `[Input: value]`.
- [ ] A rogue-value task uses `while <condition>:` with no `while True` and no `break`.
- [ ] The command word is not used to reveal a debug bug.
- [ ] The test grades the prompt, input use, and output behaviour rather than the phrase.
- [ ] No existing notebook was retrofitted solely to satisfy this contract.
