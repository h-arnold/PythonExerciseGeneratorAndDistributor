# Iteration (For and While Loops) Cheat Sheet

- [Iteration (For and While Loops) Cheat Sheet](#iteration-for-and-while-loops-cheat-sheet)
  - [1. What is Iteration?](#1-what-is-iteration)
  - [2. The `for` Loop Structure](#2-the-for-loop-structure)
  - [3. `range()` — Choosing the Values](#3-range--choosing-the-values)
  - [4. Worked Example — `for` Loop](#4-worked-example--for-loop)
  - [5. Accumulators — Remembering a Result Across the Loop](#5-accumulators--remembering-a-result-across-the-loop)
  - [6. The `while` Loop Structure](#6-the-while-loop-structure)
  - [7. Worked Example — `while` Loop Countdown](#7-worked-example--while-loop-countdown)
  - [8. Which Loop Should I Use?](#8-which-loop-should-i-use)
  - [9. Rogue Values — Stopping `while` Loops with a Sentinel](#9-rogue-values--stopping-while-loops-with-a-sentinel)
  - [10. Putting an `if` Inside a Loop](#10-putting-an-if-inside-a-loop)
  - [11. Nested Loops — A Loop Inside a Loop](#11-nested-loops--a-loop-inside-a-loop)
  - [12. Common Mistakes to Avoid](#12-common-mistakes-to-avoid)

## 1. What is Iteration?

Iteration means repeating a block of code. Instead of writing the same lines again and again, you put them in a **loop** and let the computer run them repeatedly.

Think of a loop like laps in training: a `for` loop is "do exactly 5 laps", while a `while` loop is "keep doing laps until the coach blows the whistle".

There are two types of loop in this cheat sheet:

| **Loop** | **Also called** | **It repeats until…** |
|:---------|:----------------|:----------------------|
| `for` | count-controlled | it has taken every value from a `range()` |
| `while` | condition-controlled | its condition becomes **False** |

The repeated block is called the **loop body**. It must be **indented** underneath the loop line. Code at the same level as the loop line runs only once, after (or before) the loop.

### 2. The `for` Loop Structure

```python
for number in range(1, 6):
    print(number)
```

**Output:**

```text
1
2
3
4
5
```

Key rules:

- The `for` keyword starts the statement.
- The **loop variable** (`number` here) goes after `for`, then `in`, then the values to step through.
- The loop line ends with a colon (`:`).
- The loop body must be **indented** (4 spaces is standard). Only the indented lines repeat — a line at the same level as the `for` runs once, after the loop finishes.
- On each lap, the loop variable takes the next value from `range()` in turn: first `1`, then `2`, and so on up to `5`.

### 3. `range()` — Choosing the Values

`range()` makes a sequence of whole numbers for the loop variable to take, one per lap:

| **Code** | **Values produced** | **Loop runs** |
|:---------|:--------------------|:--------------|
| `range(5)` | `0, 1, 2, 3, 4` | 5 times |
| `range(1, 6)` | `1, 2, 3, 4, 5` | 5 times |
| `range(1, 10, 2)` | `1, 3, 5, 7, 9` | 5 times |
| `range(5, 0, -1)` | `5, 4, 3, 2, 1` | 5 times |

The three forms are `range(stop)`, `range(start, stop)` and `range(start, stop, step)`. The **step** is how much the value changes each lap (1 by default). A negative step counts downwards, so the start must be bigger than the stop value.

> **⚠️ Important:** The **start** value is included, but the **stop** value is **never** included. So `range(1, 5)` gives `1, 2, 3, 4` — it stops **before** `5`. To number readings from 1 up to a count the user entered, use `range(1, count + 1)`.

### 4. Worked Example — `for` Loop

**Program that prints the 7 times table:**

```python
for i in range(1, 11):
    answer = 7 * i
    print(f"7 x {i} = {answer}")
```

**How it works:**

1. `range(1, 11)` produces the values `1` to `10` (the stop value `11` is excluded).
2. On the first lap `i` is `1`, so `answer` is worked out as `7 * 1` on its own line, and then the finished value is printed.
3. Each lap `i` increases by 1, the answer is worked out on its own line, and then it is printed.
4. On the last lap `i` is `10`, so it prints `7 x 10 = 70`, and then the loop ends.

**Task:** Change the program so it prints the multiples of 5 from 5 up to 25.

**Solution:** Use a step of 5 and a stop value just past 25:

```python
for i in range(5, 30, 5):
    print(i)
```

**Expected output:**

```text
5
10
15
20
25
```

### 5. Accumulators — Remembering a Result Across the Loop

An **accumulator** is a variable that is updated on every lap to build up a result — a running total, a count of laps, or a piece of text built up a character at a time:

| **You want to…** | **Start before the loop** | **Update on each lap** |
|:-----------------|:--------------------------|:-----------------------|
| Keep a running total | `total = 0` | `total = total + number` |
| Count the laps | `count = 0` | `count = count + 1` |
| Build up text | `line = ""` | `line = line + "*"` |

The starting value is set **once, before the loop**. Setting it inside the loop would wipe the result back to the start on every lap.

**Program that adds up three numbers the user types in:**

```python
total = 0
for i in range(3):
    print("Enter a number:")
    number_input = input()
    number = int(number_input)
    total = total + number
print(f"Total: {total}")
```

**How it works:**

1. `total` is set to `0` before the loop starts, so it can build up across all three laps.
2. `range(3)` repeats the prompt, input and update three times — the input block is **inside** the loop because a new number is needed each lap.
3. Each number is cast with `int()` before it is added, because `input()` always returns text.
4. After the third lap the loop ends, and the final total is printed once. With inputs `4`, `6` and `5`, the total builds up `4`, then `10`, then `15`.

**Expected output:**

```text
Enter a number: [Input: 4]
Enter a number: [Input: 6]
Enter a number: [Input: 5]
Total: 15
```

To find the **mean** as well, keep a `count` running next to the `total` (start `count = 0` before the loop, then `count = count + 1` each lap), and work out `mean = total / count` **after** the loop.

### 6. The `while` Loop Structure

A `while` loop checks a **condition** before every lap. While the condition is true, the indented body runs; as soon as it is false, the loop ends.

```python
countdown = 3
while countdown > 0:
    print(countdown)
    countdown = countdown - 1
print("Done!")
```

Key rules:

- The condition variable is **initialised before** the loop (`countdown = 3`), so the condition can be tested.
- The condition comes after `while` and ends with a colon (`:`).
- The condition is checked **before the first lap too** — if it is false to start with, the body never runs at all.
- Something inside the body must move the condition towards being false: here `countdown = countdown - 1` brings it closer to `countdown > 0` being false on every lap.
- Only the indented code repeats. Code at the same level as the `while` runs once, after the loop ends.

> **⚠️ Important:** If nothing in the body changes the condition, the loop never ends — an **infinite loop** that runs forever. You will have to interrupt the running cell to get control back.

### 7. Worked Example — `while` Loop Countdown

**Program that counts down from 5:**

```python
countdown = 5
while countdown > 0:
    print(countdown)
    countdown = countdown - 1
print("Liftoff!")
```

**How it works:**

| **Lap** | **`countdown` at the check** | **`countdown > 0`?** | **Body prints** | **`countdown` after the update** |
|:--------|:-----------------------------|:---------------------|:----------------|:----------------------------------|
| 1 | 5 | True | `5` | 4 |
| 2 | 4 | True | `4` | 3 |
| 3 | 3 | True | `3` | 2 |
| 4 | 2 | True | `2` | 1 |
| 5 | 1 | True | `1` | 0 |

After lap 5, the condition is checked again: `0 > 0` is **False**, so the body is skipped, the loop ends, and `"Liftoff!"` is printed once.

**Expected output:**

```text
5
4
3
2
1
Liftoff!
```

### 8. Which Loop Should I Use?

Ask one question: **do I know how many laps there will be before the loop starts?**

| **Situation** | **Loop** | **Why** |
|:--------------|:---------|:--------|
| Repeat a fixed number of times, or print a counting sequence (e.g. `1` to `5`, a times table) | `for` | `range()` gives the exact values and count |
| The user chooses how many readings to enter, and you read that count **before** the loop | `for` | The count is known before the loop starts: `for i in range(count):` |
| Keep going **until** something happens (e.g. until `-1` is entered, until the countdown reaches 0) | `while` | The number of laps depends on values during the loop, so the condition is tested each lap |

A countdown from a known number can be written either way (`while countdown > 0:` or `for i in range(5, 0, -1):`). Choose `while` when the stopping condition depends on something that changes inside the loop, such as a value the user just entered.

### 9. Rogue Values — Stopping `while` Loops with a Sentinel

Sometimes you do not know how many values there will be, because the user decides when to stop. The task tells you a **rogue value** (also called a **sentinel**) that signals "stop" — often `-1`. The rogue value is only a signal: it is **not** processed (never added to a total).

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

print(f"Total: {total}")
```

**How it works:**

1. A number is read **before** the loop, so the `while` line has a value to test on the first lap.
2. `while number != -1:` tests that value. If it is the rogue value, the body is skipped and the loop ends straight away.
3. If it is a real number, it is added to the total, then the **next** number is read at the end of the body — ready for the `while` line to test on the next lap.
4. The rogue value is tested before it can be added, so it never reaches the total.

**What happens with inputs `4`, `7`, then `-1`:**

| **Input** | **`number != -1`?** | **Total afterwards** |
|:----------|:--------------------|:---------------------|
| `4` | True — add it, read the next number | 4 |
| `7` | True — add it, read the next number | 11 |
| `-1` | False — loop ends, nothing added | 11 |

The read block appears twice on purpose: once before the loop (for the first test) and once at the end of the body (for the next test). Forgetting the second read means `number` never changes, and the loop runs forever. In these exercises, write the stopping condition in the `while` line itself, exactly as shown above.

### 10. Putting an `if` Inside a Loop

An `if` statement can sit inside a loop body to make decisions on each lap. The `if` body is indented one more level than the loop body:

```python
for number in range(1, 16):
    if number % 2 == 1:
        print(number)
```

This prints only the odd numbers from 1 to 15: the `print` runs only on laps where the condition is true.

Common uses:

- **Print only matching values** — put the `print` inside the `if`, as above.
- **Warn immediately** — after reading a value inside the loop, `if reading > 100:` can print a warning straight away, before the reading is recorded.
- **Count only matching values** — put the total and count updates inside the `if`, so a mean is worked out over only the values that matched (for example, readings above 10).
- **Track the largest value** — seed `largest` with the first value entered (before the loop), then inside the loop use `if number > largest:` to replace it whenever a bigger number arrives.

### 11. Nested Loops — A Loop Inside a Loop

A loop can be placed inside another loop's body. The inner loop runs **start to finish** for every lap of the outer loop:

```python
for row in range(1, 5):
    line = ""
    for star in range(row):
        line = line + "*"
    print(line)
```

**Output:**

```text
*
**
***
****
```

**How it works:**

1. The outer loop picks the row number (`row` is `1`, then `2`, and so on).
2. `line = ""` resets the built-up text at the start of **each row**, before the inner loop runs.
3. The inner loop adds one star per lap, so it builds a line of `row` stars: 1 star on row 1, 2 stars on row 2, and so on.
4. `print(line)` is indented for the **outer** loop but not the inner one, so each finished row is printed once — not after every star.

### 12. Common Mistakes to Avoid

- **Missing colon or indentation:** Every `for` and `while` line ends with a colon, and the body underneath must be indented or Python will report an error.
- **Expecting the stop value to be included:** `range(1, 5)` ends at `4`, not `5`. Use `range(1, 6)`, or `range(1, count + 1)` when numbering readings from 1.
- **A countdown that never starts:** `range(5, 0)` produces no values at all, because the step defaults to `+1`. Counting down needs a negative step: `range(5, 0, -1)`.
- **Trying to steer a `for` loop by changing the loop variable:** Assigning to the loop variable inside the body does not change the sequence — Python takes the next value from `range()` anyway.
- **Resetting an accumulator inside the loop:** `total = 0` inside the body wipes the total back to zero on every lap. Initialise accumulators **before** the loop (except a per-row reset inside an outer loop, as in §11).
- **Printing the final result inside the loop:** A `print(total)` in the body prints after every lap. If you only want the finished result, dedent it to after the loop.
- **Leaving the prompt or input outside the loop:** If a new value is needed each lap, the prompt, `input()` and cast must all be **inside** the indented body, or the same value is reused every lap.
- **Forgetting to cast input:** `input()` returns text, so `int()` is needed before doing maths with a number or using it in `range()`. Keep the read and the cast on separate lines: `number_input = input()` then `number = int(number_input)`.
- **A `while` loop that never ends:** Somewhere in the body, the condition variable must move towards making the condition false — by counting down, counting up to a limit, or reading the next value (as in the rogue-value pattern in §9).
- **Processing the rogue value:** The rogue value must be tested by the `while` line **before** it is added to anything. If `-1` ends up in the total, the add has been placed before the test.
- **Hiding the stopping condition:** Writing `while True:` and escaping with `break` hides when the loop ends. These exercises expect the stopping condition written in the `while` line, such as `while number != -1:`.
