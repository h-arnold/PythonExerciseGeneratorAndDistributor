# Teaching Notes: Refactoring — Procedures and Functions (ex001)

## Prerequisites

- Students should know: variables, `print()`, `input()`, `int()`/`float()` casting, arithmetic, `if`/`elif`/`else`, `for` loops and condition-controlled `while` loops.
- Previous constructs: Sequence, Selection, Iteration.
- No prior knowledge of `def` is assumed; the orientation cell and the two worked examples teach it from scratch.

## Common Misconceptions

- **A procedure must not `return`.** Students may add `return` because they have seen it in the function parts. The task wording ("must not use `return`") is deliberate; a procedure's effect is its printing.
- **A function must not print the value it works out.** Students often print inside the function and also at the call site, so the value appears twice. The caller stores the returned value and prints it.
- **Calling before defining.** The `def` block must appear above the first call, otherwise Python raises `NameError`.
- **Arguments vs parameters.** The names in the `def` line are parameters; the values at the call are arguments. Students may hard-code values inside the body instead of using the parameters, which breaks the "tested with different values" requirement.
- **Forgetting to call at all.** After extracting code into a subroutine, students sometimes delete the old block but forget the call, so output disappears.
- **Wrong number/order of arguments.** Watch for calls that pass values in the wrong order, especially `print_bar(label, amount)` and `calculate_final_cost(quantity, price_per_ticket)`.
- **"Why not just use a loop?"** Each part deliberately needs the same job at two sites, a loop inside the subroutine, or the sentinel priming pattern, so a loop alone cannot remove the duplication. The orientation explains this; the loops stay unless a task says otherwise.
- **Printing inside a function that reads input.** Exercise 5's `read_length()` prints a *prompt*, which is allowed; the rule is that a function must not print the value it returns.
- **Changing the output.** Refactoring means identical output. Students may "improve" messages or formatting; the expected output must match exactly.

## Teaching Approach

1. Run the orientation worked example ("Stock warnings") on screen: show the duplicated decision, then the procedure version. Ask which version is easier to change if the reorder threshold changes.
2. Run worked example 2 ("Shelf areas") to show a function used inside a loop and again after it, and that the function itself prints nothing.
3. Let students attempt Exercises 1–4 (procedures). Stop after Exercise 3 to compare `print_advice` being called inside the loop and again on the mean — the same job at two sites.
4. Teach the function rule before Exercise 5: work out a value, `return` it, print at the call site. Exercise 5 is the exception where the function prints a prompt as part of reading.
5. Exercises 6–8 add parameters and decisions. Exercise 8 (discount) is the hardest function part; check the `>= 50` boundary is inside the function only.
6. Exercises 9–12 combine both. Exercise 12 is the capstone: students choose names, so check the structure (one function with `return`, one procedure without) rather than the names.
7. Finish by asking students to explain, in one sentence each, why Exercise 4's advice could not simply stay as a loop-only solution.

## Exercise Guidance

| # | Program | Subroutine(s) | Key learning point |
|---|---------|---------------|--------------------|
| 1 | Stock chart | `print_bar(label, amount)` (procedure) | A loop inside a subroutine; one call per item |
| 2 | Till totals | `print_total(label, total)` (procedure) | Same total line and warning after two separate loops |
| 3 | Room temperatures | `print_advice(temperature)` (procedure) | Three-way decision used in the loop and again on the mean |
| 4 | Quiz grades | `print_grade(mark)` (procedure) | `if`/`elif` boundary chain moved into one place, two loops |
| 5 | Fence lengths | `read_length()` (function) | Prompt/read/cast extracted; sentinel `while` priming removed |
| 6 | Average temperature | `convert_to_fahrenheit(celsius)` (function) | Three-step calculation used in the loop and on the mean |
| 7 | Calorie counter | `calculate_calories(minutes, calories_per_minute)` (function) | One calculation, two different rates passed as arguments |
| 8 | Ticket costs | `calculate_final_cost(quantity, price_per_ticket)` (function) | Calculation plus discount decision inside the function |
| 9 | Café orders | `calculate_order_total` (function) + `print_receipt_line` (procedure) | Function and procedure collaborating in one loop body |
| 10 | Test results | `calculate_percentage` (function) + `print_result` (procedure) | Two jobs in the loop body split into two subroutines |
| 11 | Gate checks | `is_busy` (function) + `print_gate_status` (procedure) | Function returns a boolean; caller stores it and passes it on |
| 12 | Parcel weights | Student-chosen names | Capstone: criteria-based, sentinel loop, float input, mean |

## WJEC command words

The task statements use WJEC algorithm command-word phrasing where the part implements the pattern: *output the total*, *warn the user if…*, *output the grade*, *prompt the user to input…*, *output the mean…*, *if a discount has been earned…*, *stop when a rogue value (-1) is entered…*. Use these phrases verbally when introducing each part so students connect the exam wording to the Python pattern. Do not add pseudocode listings to the student notebook.

## Worked Example (for teaching)

Show this on the board before students start Exercise 1:

```python
# Original code (duplicated decision)
apples_quantity = 6
print(f"Apples: {apples_quantity} in stock")
if apples_quantity < 10:
    print("Reorder soon")

pears_quantity = 24
print(f"Pears: {pears_quantity} in stock")
if pears_quantity < 10:
    print("Reorder soon")
```

Ask: "What job is repeated?" (the stock line and the reorder decision). Then show the procedure version and ask: "If the reorder threshold changes to 15, how many lines change now?"

## Assessment notes

- Check the solution runs to the **same output** as the original, not just "runs".
- For procedures, check there is no `return`. For functions, check there is a `return` and that the caller prints.
- For Exercise 12, accept any names provided the structure is: exactly one value-returning function, exactly one reporting procedure, and the loop/mean remain in the main program.
