# Teaching Notes: Procedures and Functions Refactor

## Prerequisites

- Students should know: `print()` prompts followed by `input()` on separate lines, casting with `int()` and `float()`, f-string output with plain variable names, and the arithmetic operators `*`, `/` and `//`.
- Selection: `if` / `else` with comparisons such as `>=` and `<`.
- Iteration: `for` loops over `range()`, with the loop body indented.
- Subroutine syntax introduced in class beforehand: `def`, calling a subroutine, passing arguments into parameters, and `return` in functions. This notebook consolidates that syntax through refactoring rather than teaching it from scratch.

## Common Misconceptions

- **"Defining the subroutine is enough."** Students define the procedure or function and forget to call it, so nothing prints. Every task states where the call belongs; parts 3 and 10 additionally require a call on every lap of a loop.
- **Procedures and functions swapped.** Printing inside a function that should return a value (parts 5–8), or returning a value from a procedure that should print (parts 1–4). The procedure/function contrast is the teaching point of the whole set: procedures print, functions return.
- **Using the main-code variable inside the subroutine** instead of the parameter. For example, `calculate_double` reading the global `number`. The parameter is the same name in most tasks, which hides this error in visible output — the tests probe the subroutines with novel arguments in Phase 2 precisely to catch it.
- **Skipping the named intermediate step.** Returning a calculation directly, or printing a calculation inside an f-string. Solutions calculate into a named variable first (`total_price = ...`, then `return total_price` or `print(...)`), in line with the one-thing-per-line rule used throughout the course.
- **Exercise 2:** "correcting" `age // 2` to `age / 2`. The prompt states the conversion ignores any leftover year, and the tests use ages that expose the difference.
- **Exercise 8:** leaving a ticket price or the multiplication in a main-code branch, or calling the child function for adults. Each function owns its price and its multiplication.

## Teaching Approach

1. **Establish the baseline.** Students run each starter cell first and note that it already works. The rules for every part: the output must not change, names and signatures are prescribed exactly, and input-driven parts will be checked with different inputs.
2. **Demonstrate exercise 1 live.** Move the two print lines into `print_greeting(student_name, classroom)`, call it once passing the main-code variables, and run the cell against the baseline output. Emphasise that the procedure prints itself and returns nothing.
3. **Exercise 2 as guided practice.** One age input, then two procedures. Ask why the human-years line stays in the main code: it needs no calculation, so it is not part of either procedure's job.
4. **Exercises 3 and 4 introduce one integration at a time.** Exercise 3 keeps the loop in the main code and calls the procedure each lap; exercise 4 keeps the selection in the main code and calls a different procedure per branch. Do not let students combine both in these parts.
5. **Exercises 5–8 mirror 1–4 with functions.** The key classroom question at exercise 5 is: "What changed? The prints stayed in the main code — now the function hands a value back." Use the self-check's unseen inputs to show why the parameter, not the global variable, must be used.
6. **Exercises 9–10 combine the two kinds.** Exercise 9 is straight-line code (function calculates, procedure prints). Exercise 10 puts both inside a loop the students have already met in exercises 3 and 7.
7. **Finish with the self-check cell.** Every row combines correct output with the required structure, so an unchanged starter cell cannot pass.

## Deliberate Prescribed Shapes (graded contract)

Two tasks prescribe a shape that a confident student might "improve" — both are intentional and the Phase 2 tests grade them as written:

- **Exercise 4:** both `print_hot_message(temperature)` and `print_cold_message(temperature)` print the `Temperature: ...` line. The duplicated line is relocated into the procedures rather than hoisted into the main code, because the learning goal is "selection in the main code calls a different procedure per branch".
- **Exercise 8:** `calculate_child_total` and `calculate_adult_total` are near-identical except for the ticket price. Parameterising the price into one function would also preserve output, but the task deliberately practises calling a different function per branch, mirroring exercise 4.
- Subroutine names and parameter names stay prescribed through exercise 10 (rather than fading to student-chosen names). This is so tests can call each subroutine directly with novel arguments; it also keeps early modularisation practice unambiguous.

## WJEC Link

The focus principle is **modularity** (WJEC GCSE 1.5.1): breaking a program into smaller subroutines that each do one job — a calculation, or a print — coordinated by the main code. Exercises 5–8 also touch maintainability, because each calculation lives in exactly one place. No command word is bolted onto the refactor tasks; where the original programs prompt the user to input a value, that preserved behaviour is described in passing in the task text.

## Worked Example (Exercise 1)

Original code prints a greeting from two variables in the main code. The refactored shape:

```python
def print_greeting(student_name, classroom):
    print(f"Hello, {student_name}!")
    print(f"Your classroom is {classroom}")

student_name = "Aisha Khan"
classroom = "Room 14"
print_greeting(student_name, classroom)
```

The definition comes first, the main code keeps the assignments, and the single call passes those variables as arguments. The output is byte-for-byte the output of the starter cell.
