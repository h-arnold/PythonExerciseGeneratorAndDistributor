# Exercise Testing Conventions

This document is the canonical reference for testing student notebook exercises. It covers the testing philosophy, core rules, scoring model, common patterns and anti-patterns, self-check cell requirements, the exercise testing framework API, and workflow guidance.

> **ℹ️ Phase 2 note**: Tests are created in **Phase 2** of the exercise creation workflow, after notebooks have been approved by the teacher. Use the **Exercise Test Creator** agent (`.opencode/agents/exercise-test-creator.md`) to generate tests, and the **Exercise Test Reviewer** (`.opencode/agents/exercise-test-reviewer.md`) to verify them.

---

## Quick Navigation

| If you are… | Start here… |
| --- | --- |
| Creating new tests | [Scoring & Test Structure](#scoring--test-structure), [Patterns & Anti-Patterns](#patterns--anti-patterns), [Self-Check Cells](#self-check-cells), [Technical Reference](#technical-reference-exercise-framework) |
| Reviewing existing tests | [Core Testing Rules](#core-testing-rules), [Scoring & Test Structure](#scoring--test-structure), [Patterns & Anti-Patterns](#patterns--anti-patterns) |
| Adding a self-check cell | [Self-Check Cells](#self-check-cells) entirely |
| Adding or renaming an expectations dict | [Expectations Modules](#expectations-modules), [Variant Policy for Self-Check Cells](#variant-policy-for-self-check-cells) |
| Understanding the framework API | [Technical Reference](#technical-reference-exercise-framework) |
| Running tests locally | [Running Tests](#running-tests) |

### Non-negotiable rules — read these first

These rules apply to **every** exercise test and must not be skipped:

- **[Initial-Failure Rule](#3-the-initial-failure-rule)**: All tests must fail before the student writes any code. If a test passes on the untouched notebook, tighten it or remove it.
- **[Construct testing](#5-mandatory-testing-rules)**: If the lesson teaches a specific Python feature (loop, cast, conditional, etc.), you **must** include a test that verifies the construct is present.
- **[`student_checker_support.py` requirement](#required-pattern-student_checker_supportpy)**: Every exercise with expected outputs must provide a self-check module with output-verification checks. The generic fallback (execution-only) is **not sufficient** for debug, modify, gap-fill, make, or refactor exercises. For refactor it is actively misleading: the untouched starter code already produces the expected output, so checker rows must require the structural refactor condition as well as correct output.
- **[Single expectations module](#expectations-modules)**: Expected outputs, prompts, and input data live once in `exercises/<construct>/<exercise_key>/tests/expectations.py`. The test file and the checker both load it; **neither** may re-declare its literals.
- **[`@pytest.mark.task` annotation](#task-markers)**: Every grading test must be annotated with `@pytest.mark.task(taskno=N)`.

---

## Testing Philosophy: "Task Completion" with Good Habits

The goal of our tests is to verify that a student has **achieved the learning objective** while fostering precise coding habits.

We follow a **"Task Completion"** testing model:

1. **Does the code run?** (No syntax/runtime/logic errors)
2. **Does it produce the correct outcome?** (Output matches expectation **strictly** by default)
3. **Does it use the required constructs?** (e.g., If the lesson teaches `for` loops, a `for` loop is mandatory)

---

## Core Testing Rules

### 1. Output Matching: Strict by Default

Developing the habit of precise output (casing, whitespace, punctuation) is critical for programming.

- **Default to Strict Checks**: Require exact matches (or at least `in` checks that preserve case and punctuation) unless there is a strong pedagogical reason not to.
- **Exceptions**: For "Make" tasks or creative exercises, looser checks (case-insensitive, normalized whitespace) are acceptable.
- **Why**: "Close enough" is often a bug in the real world.

**Example:**
*Exercise: Ask for a name and print "Hello <name>!"*

```python
# PREFERRED: Strict logic
# Teaches students that capital letters and punctuation matter.
assert "Hello Alice!" in output
```

### 2. Constraints & Construct Checking

Most exercises are designed to teach specific constructs (Sequence, Selection, Iteration, etc.).

- **Enforce the Lesson Construct**: If the lesson covers **Iteration**, code that manually prints 10 times instead of looping is **incorrect**.
- **Use AST Checks**: Verify that the required syntax (`for`, `if`, etc.) is present.
- **For modify exercises, verify new values**: When the student must change a threshold, message, or comparison target, use `check_has_string_constant` or `check_has_int_constant` to confirm the new value appears in the code — not just the construct type. This ensures the initial-failure rule is met (unmodified code still has the old value).
- **Allow flexibility in "Make" tasks**: "Make" tasks are strictly about the outcome; if they achieve the result using valid code, be more permissive with implementation details.

### 3. The Initial-Failure Rule

A test is only useful for grading if it distinguishes an unattempted notebook from a completed one.

**Before the student writes any code, all tests should fail.** If any test passes in the initial state, it is not a useful test and should be tightened (preferred) or removed.

#### Good examples (useful tests)

- Checking exact required output against scaffold text that is intentionally wrong.

```python
# student starter code
print("Hello from Python!")

# test
assert output == "Hi there!"
```

- Checking an updated input flow with new prompt wording.

```python
# student starter code
print("What is your favourite fruit?")
fruit = input()
print("My favourite fruit is " + fruit)

# test
assert ex003.EX003_EXPECTED_PROMPTS[4][0] in constants
assert ex003.EX003_ORIGINAL_PROMPTS[4] not in constants
```

- Checking explanation quality where the notebook starts with a placeholder prompt.

```python
# markdown starter prompt
"""Describe what error you got and why. Fix the code above."""

# test
assert is_valid_explanation(...)
```

#### Non-examples (useless tests)

- A test that checks only for `print(` when scaffold code already contains `print(...)`.

```python
# bad test (passes immediately)
assert "print(" in code
```

- A test that checks only for a variable name already present in starter code.

```python
# bad test (passes immediately if starter already has price = input())
assert "price" in code
```

- A test that accepts unchanged placeholder output.

```python
# bad test (passes immediately)
assert "Hello from Python!" in output
```

If a test passes on the untouched student notebook, either tighten the assertion (preferred) or remove the test.

### 4. Edge Cases

- **Only test edge cases requested in the prompt.**
- Do not test for defensive coding unless specifically asked for.

### 5. Mandatory Testing Rules

**Rule 1: Always test the taught construct**

If the exercise teaches a specific Python feature, you MUST include a construct test.

Examples:

- Casting lesson → Check for `int()`, `float()`, or `str()` calls
- Input lesson → Check for `input()` assignment and variable usage in print
- Loop lesson → Check for `for` or `while` syntax
- Concatenation lesson → Check variables are used in the print statement
- Arithmetic lesson → Check for the required operator (`+`, `*`, etc.)

**Rule 2: Test for absence of old/incorrect values — and presence of new values**

When modifying existing code, verify the original value is gone. In addition, construct tests must verify that the **new value** the student should introduce is present in the code. A construct test that only checks the construct type (`if`, `for`, etc.) will pass on unmodified code, violating the initial-failure rule.

Use `check_has_string_constant(code, "new value")` for string changes (messages, prompts) and `check_has_int_constant(code, 25)` for numeric changes (thresholds, comparison targets).

Examples:

- Changing `"pasta"` to `"sushi"` → Assert `"pasta"` not in output
- Updating a prompt → Assert old prompt text not in code constants
- Fixing a calculation → Assert the wrong answer doesn't appear

---

## Scoring & Test Structure

We group tests using `@pytest.mark.task(taskno=N)` to align with the classroom grading runner.

### Task Markers

- Annotate every grading test with `@pytest.mark.task(taskno=<int>)`.
- The optional `name="Short title"` argument overrides the label surfaced to students.
- Reuse the same `taskno` for related criteria (logic, formatting, construct checks). The grader totals the scores per task number, so consistency across files is important when exercises span multiple modules.
- If a test omits the `task` marker, the plugin records it with `task=None`. These tests still count for one point but appear in the "Ungrouped" bucket. Use this sparingly (for infrastructure smoke tests, for example).

### Scoring Model: One Test, One Point

The generic autograder model assigns one point per passing pytest case. Keep each assertion focused on a single learning objective so classroom feedback remains clear.

### Authoring Guidance

- Prefer many small tests over one large test.
- Avoid `pytest.skip`, `xfail`, or dynamically generated param ids that obscure the student-facing label.
- Keep failure messages concise and craft assertions with informative `assert ... , "Helpful feedback"` messages.

### Test Count Guidelines

Each exercise should have tests for its **distinct success criteria**. Every test with the same `taskno` contributes to partial credit for that exercise.

**Core criteria (choose applicable):**

1. **Logic**: Does it produce the correct output?
2. **Construct**: Does it use the required syntax? (MANDATORY if lesson teaches specific construct)
3. **Formatting**: Is output precisely formatted? (when exact whitespace/punctuation matters)
4. **Negative checks**: Is old/incorrect code gone? (for modify tasks)

**Test count by exercise type:**

| Exercise Type | Typical Tests | Criteria |
| -------------- | --------------- | ---------- |
| Static output change | 2 | Logic + Construct |
| Input/output with construct | 3 | Logic + Formatting + Construct |
| Debug with explanation | 4+ | Logic + Formatting + Construct + Explanation |
| Pure "Make" task | 1-2 | Logic (+ Construct if applicable) |
| Refactor | 2-3 | Structure (combined with unchanged-output logic) + Construct |

**How Many Tests Should an Exercise Have?**

Ask these questions in order:

1. **Does it teach a specific construct?** → YES = Add construct test
2. **Does it modify existing code?** → YES = Add negative assertion (old value absent) + construct test verifying new value is present
3. **Does output format matter (exact whitespace/punctuation)?** → YES = Add formatting test
4. **Does it accept input?** → YES = Check prompt text + variable usage
5. **Does it produce output?** → YES = Add logic test (always)

**Minimum:** 1 test (output only) for pure "Make" tasks with no construct requirements
**Typical:** 2-3 tests for modify/debug tasks with construct requirements
**Maximum:** 4+ tests only when exercise has distinct explanation/edge cases

---

## Patterns & Anti-Patterns

### Missing Construct Check (INCOMPLETE)

**Exercise:** Cast the input to int and multiply by 2

```python
# Student code
number_input = input()
number_int = int(number_input)
print(number_int * 2)
```

**Inadequate test (only checks output):**

```python
@pytest.mark.task(taskno=1)
def test_exercise1_logic():
    output = run_with_input(["5"])
    assert "10" in output  # ❌ Student could hardcode "10"
```

**Complete test suite:**

```python
@pytest.mark.task(taskno=1)
def test_exercise1_logic():
    output = run_with_input(["5"])
    assert "10" in output  # ✅ Output is correct

@pytest.mark.task(taskno=1)
def test_exercise1_construct():
    tree = _ast(1)
    assert _has_call(tree, "int")  # ✅ Required cast is present
    assert _has_binop(tree, ast.Mult)  # ✅ Multiplication is used
```

### Missing Input Variable Check (INCOMPLETE)

**Exercise:** Ask for name with input() and print it

**Inadequate test:**

```python
@pytest.mark.task(taskno=2)
def test_exercise2_logic():
    output = run_with_input(["Alice"])
    assert "Alice" in output  # ❌ Could be hardcoded: print("Alice")
```

**Complete test:**

```python
@pytest.mark.task(taskno=2)
def test_exercise2_logic():
    output = run_with_input(["Alice"])
    assert "Alice" in output

@pytest.mark.task(taskno=2)
def test_exercise2_construct():
    tree = _ast(2)
    input_vars = _input_assigned_names(tree)  # ✅ Check input() used
    assert len(input_vars) >= 1
    assert any(_print_uses_name(tree, var) for var in input_vars)  # ✅ Variable used in print
```

### Missing Negative Check (INCOMPLETE)

**Exercise:** Change the greeting from "Hello" to "Hi"

**Inadequate test:**

```python
@pytest.mark.task(taskno=3)
def test_exercise3_logic():
    output = _run(3)
    assert "Hi there!" in output  # ❌ Both "Hello" and "Hi" could appear
```

**Complete test:**

```python
@pytest.mark.task(taskno=3)
def test_exercise3_logic():
    output = _run(3)
    assert "Hi there!" in output
    assert "Hello" not in output  # ✅ Old value is gone

@pytest.mark.task(taskno=3)
def test_exercise3_construct():
    tree = _ast(3)
    constants = _string_constants(tree)
    assert "Hi there!" in constants  # ✅ New value in code
    assert "Hello from Python" not in constants  # ✅ Old constant removed
```

### Missing Value Check (INCOMPLETE)

**Exercise:** Change the discount threshold from `30` to `25`

```python
# Student starter code
price = int(input())
if price > 30:
    print("Discount applied!")
```

**Inadequate test (only checks construct type, not the new value):**

```python
@pytest.mark.task(taskno=1)
def test_exercise1_construct():
    code = extract_tagged_code(EXERCISE_KEY, tag="exercise1")
    assert "if " in code  # ❌ Passes on unmodified code — threshold still 30
```

**Complete test:**

```python
@pytest.mark.task(taskno=1)
def test_exercise1_construct():
    code = extract_tagged_code(EXERCISE_KEY, tag="exercise1")
    assert "if " in code                                      # ✅ Construct still required
    assert check_has_int_constant(code, 25)                    # ✅ New threshold value present
```

### WJEC Command-Word Tasks

Some exercises use WJEC command words such as *"prompt the user to input…"*, *"output the total…"*, *"warn the user if…"*, or *"stop when a rogue value is entered"*. The phrase is prose; grade the behaviour it implies, not the phrase itself. The canonical wording contract is [WJEC Command Words](wjec-command-words.md).

- Do **not** assert that the command-word phrase appears in the notebook.
- When the command word implies a prompt, assert the prompt text shown in the expected output appears in the captured output **and** that the input value is used. A hard-coded result must fail.
- When a modify task changes prompt wording, assert the new string constant is present and the old one is absent.
- When the command word implies a warning, test at least two inputs: one that triggers the warning and one that does not.
- When the command word implies a total, mean, largest, or smallest, test at least two input cases, including one that would fail if the accumulator, count, or seed were wrong.
- When the command word implies a rogue value, include the sentinel in the input list and assert it is excluded from the result.

```python
@pytest.mark.task(taskno=3)
def test_exercise3_prompts_and_uses_input() -> None:
    details = ex001.EX001_INPUT_CASES[3]
    output = run_cell_with_input(
        _NOTEBOOK_PATH,
        tag="exercise3",
        inputs=list(details["inputs"]),
        cache=_CACHE,
    )
    assert details["prompt_contains"] in output
    assert details["output_contains"] in output
```

### Real Repository Examples

Apply the decision framework above to determine test count. These examples from the codebase show how different exercise types require different numbers of tests.

#### 1) One-test example (ex006 Exercise 7) — use only when there is a single clear success criterion

**Starter code (student notebook):**

```python
# Exercise 7 — YOUR CODE
print("Enter price:")
price = input()
print("Two items cost: " + price + price)
```

**Grading test:**

```python
@pytest.mark.task(taskno=7)
def test_exercise7_logic() -> None:
    output = _run_with_inputs(7, list(ex006.EX006_INPUT_EXPECTATIONS[7]["inputs"]))
    assert ex006.EX006_INPUT_EXPECTATIONS[7]["prompt_contains"] in output
    expected_output = ex006.EX006_INPUT_EXPECTATIONS[7].get("output_contains")
    assert expected_output is not None
    assert expected_output in output
```

> **ℹ️ Note:** This example is from the current codebase but is actually **incomplete** by our standards. Since this is a casting lesson exercise, it should include a construct test checking for `float()` and addition. Use one test only when there truly is a single criterion (pure output-only "Make" tasks with no required construct).

#### 2) Three-test example (ex003 Exercise 4) — logic, formatting, and construct as distinct learning goals

**Starter code (student notebook):**

```python
# Exercise 4 — YOUR CODE
# Update the prompt to the new wording and the final message
print("What is your favourite fruit?")
fruit = input()
print("My favourite fruit is " + fruit)
```

**Grading tests:**

```python
@pytest.mark.task(taskno=4)
def test_exercise4_logic() -> None:
    fruit = "dragonfruit"
    descriptor = "sweet"
    output = _exercise_output_with_inputs(4, [fruit, descriptor])
    lines = output.splitlines()
    assert lines == [
        ex003.EX003_EXPECTED_PROMPTS[4][0],
        ex003.EX003_EXPECTED_PROMPTS[4][1],
        ex003.EX003_EXPECTED_INPUT_MESSAGES[4].format(value1=fruit, value2=descriptor),
    ]

@pytest.mark.task(taskno=4)
def test_exercise4_formatting() -> None:
    output = _exercise_output_with_inputs(4, ["mango", "tropical"])
    expected = f"{ex003.EX003_EXPECTED_PROMPTS[4][0]}\n{ex003.EX003_EXPECTED_PROMPTS[4][1]}\n{ex003.EX003_EXPECTED_INPUT_MESSAGES[4].format(value1='mango', value2='tropical')}"
    assert output == expected

@pytest.mark.task(taskno=4)
def test_exercise4_construct() -> None:
    tree = _exercise_ast(4)
    constants = _string_constants(tree)
    assert ex003.EX003_EXPECTED_PROMPTS[4][0] in constants
    assert ex003.EX003_EXPECTED_PROMPTS[4][1] in constants
    assert ex003.EX003_ORIGINAL_PROMPTS[4] not in constants
```

#### 3) 4+ test example (ex004 Exercise 1) — only when the task genuinely has extra criteria

**Starter code + explanation prompt (student notebook):**

```python
print("Hello World!")
```

```markdown
### What actually happened
Describe what error you got and why. Fix the code above.
```

**Grading tests:**

```python
@pytest.mark.task(taskno=1)
def test_exercise1_logic() -> None:
    output = _exercise_output(1)
    assert output == ex004.EX004_EXPECTED_SINGLE_LINE[1]

@pytest.mark.task(taskno=1)
def test_exercise1_formatting() -> None:
    output = _exercise_output(1)
    assert output == ex004.EX004_EXPECTED_SINGLE_LINE[1]

@pytest.mark.task(taskno=1)
def test_exercise1_construct() -> None:
    tree = _exercise_ast(1)
    assert _has_print_constant(tree, ex004.EX004_EXPECTED_SINGLE_LINE[1])

@pytest.mark.task(taskno=1)
def test_exercise1_explanation() -> None:
    explanation = get_explanation_cell(_NOTEBOOK_PATH, tag=_explanation_tag(1))
    assert is_valid_explanation(
        explanation,
        min_length=ex004.EX004_MIN_EXPLANATION_LENGTH,
        placeholder_phrases=ex004.EX004_PLACEHOLDER_PHRASES,
    )
```

If you cannot justify extra tests with a clear learning objective, do not add them.

---

## Template for a Good Test Suite

Below is a self-contained template showing the three common criteria (logic, construct, formatting) in a single test suite. Use this as a starting point when creating tests for a new exercise.

```python
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

# Load the exercise's expectations module
_ex = load_exercise_test_module("ex001_slug", "expectations")


@pytest.mark.task(taskno=1)
def test_exercise1_logic():
    """Criteria 1: Arithmetic logic is correct."""
    output = runtime.run_cell_with_input("ex001_slug", tag="exercise1", inputs=["5"])
    assert "25" in output


@pytest.mark.task(taskno=1)
def test_exercise1_construct():
    """Criteria 2: Used the required loop."""
    code = runtime.extract_tagged_code("ex001_slug", tag="exercise1")
    assert "for " in code and " in " in code


@pytest.mark.task(taskno=1)
def test_exercise1_formatting():
    """Criteria 3: Output format is precise."""
    output = runtime.run_cell_with_input("ex001_slug", tag="exercise1", inputs=["5"])
    assert "The square is: 25" in output
```

---

## Self-Check Cells

Every exercise notebook ends with a self-check cell that calls `run_notebook_checks('<exercise_key>')`. This gives students a fast local table showing which exercises pass or fail before they run the full pytest suite.

### How It Works

`run_notebook_checks` takes **two code paths**:

1. **Exercise-specific checks** (preferred): If `tests/student_checker_support.py` exists in the exercise's canonical test directory, it loads the `CHECKS` list from that module and runs each check.
2. **Generic fallback**: If no `student_checker_support.py` exists, it runs a basic execution-only check — the cell is executed and if it doesn't crash it shows 🟢 OK.

### Anti-pattern: Relying on the Generic Fallback

The generic fallback **only verifies execution success**. It cannot detect logic bugs where the code runs without crashing but produces wrong output. For example:

```python
# Buggy student code — runs fine, produces wrong output
full_groups = students / group_size    # uses / instead of //
print(f"Full groups: {full_groups}")   # prints 6.25, not 6
```

This code executes without error, so the generic fallback shows 🟢 OK despite the bug. This is unacceptable for debug, modify, and gaps exercises — all of which rely on the student producing **correct output**, not just crash-free code. For refactor exercises it is worse still: the starter code produces the *expected* output by design, so an execution-only (or output-only) check shows 🟢 OK before the student has refactored anything. Refactor checker rows must combine the output check with the structural condition (see the ex003 pure-refactor precedent).

**Do not ship an exercise without `student_checker_support.py` when any exercise part can produce wrong-but-crash-free output.** This includes:

- **Debug exercises**: logic bugs produce wrong output without crashing
- **Modify exercises**: wrong operator/variable produces wrong output
- **Gap-fill exercises**: wrong expression in the gap produces wrong output
- **Make exercises**: the student writes from scratch; the generic fallback can't know the expected output

The only exercises where the generic fallback is acceptable are those where every bug is guaranteed to produce a runtime error (e.g., exercises that exclusively use uncast `input()` with arithmetic — though even there, `student_checker_support.py` provides better feedback).

### Required Pattern: `student_checker_support.py`

Every exercise that has expected outputs **must** provide a `tests/student_checker_support.py` module. This module exports a `CHECKS` list of `ExerciseCheckDefinition` objects, each defining a named check for one exercise part.

```python
"""Student-checker support for ex013 sequence debug maths operators."""

from __future__ import annotations

from exercise_runtime_support.exercise_test_support import load_exercise_test_module
from exercise_runtime_support.notebook_grader import (
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.student_checker.checks.base import (
    ExerciseCheckDefinition,
    build_exercise_check,
    check_explanation_cell,
)

_EXERCISE_KEY = "ex013_sequence_debug_maths_operators"
_ex = load_exercise_test_module(_EXERCISE_KEY, "expectations")


def _check_static_output(exercise_no: int) -> list[str]:
    """Verify a non-interactive exercise cell produces the correct output."""
    expected = _ex.EX013_EXPECTED_STATIC_OUTPUTS[exercise_no]
    try:
        output = run_cell_and_capture_output(
            _EXERCISE_KEY,
            tag=f"exercise{exercise_no}",
        )
    except Exception as exc:
        return [str(exc)]
    if output != expected:
        return [
            f"Expected: {expected!r}\n"
            f"     Got: {output!r}"
        ]
    return []


def _check_input_output(exercise_no: int) -> list[str]:
    """Verify an interactive exercise cell produces the correct output."""
    case = _ex.EX013_INPUT_CASES[exercise_no]
    try:
        output = run_cell_with_input(
            _EXERCISE_KEY,
            tag=f"exercise{exercise_no}",
            inputs=case["inputs"],
        )
    except Exception as exc:
        return [str(exc)]
    expected = case["expected_output"]
    if output != expected:
        return [
            f"Expected: {expected!r}\n"
            f"     Got: {output!r}"
        ]
    return []


def _check_explanation(exercise_no: int) -> list[str]:
    """Verify the explanation cell has been filled in."""
    return check_explanation_cell(
        _EXERCISE_KEY,
        exercise_no,
        min_length=_ex.EX013_MIN_EXPLANATION_LENGTH,
        placeholder_phrases=_ex.EX013_PLACEHOLDER_PHRASES,
    )


def _make_output_check(exercise_no: int, title: str) -> ExerciseCheckDefinition:
    """Build an output-verification check for the given exercise."""
    if exercise_no in _ex.EX013_INPUT_CASES:
        return build_exercise_check(exercise_no, title, _check_input_output)
    return build_exercise_check(exercise_no, title, _check_static_output)


# ---------------------------------------------------------------------------
# Public CHECKS list — consumed by the student self-check cell
# ---------------------------------------------------------------------------

CHECKS: list[ExerciseCheckDefinition] = [
    _make_output_check(1, "Full groups only"),
    build_exercise_check(1, "Explain what went wrong", _check_explanation),
    _make_output_check(2, "Find the leftover"),
    build_exercise_check(2, "Explain what went wrong", _check_explanation),
    # … remaining exercises follow the same interleaved pattern
]
```

#### Key Rules for `CHECKS` Ordering

**Interleave checks by exercise, not by check type.** Each exercise's output check and explanation check must appear next to each other in the list so the reporting table groups them under a single exercise row:

```text
✅ Correct (interleaved):  Ex1 output, Ex1 explanation, Ex2 output, Ex2 explanation, …
❌ Wrong (batched by type):  Ex1 output, Ex2 output, …, Ex1 explanation, Ex2 explanation, …
```

When batched by type, every exercise number repeats twice in separate blocks, making the table confusing to scan. When interleaved, the renderer groups same-exercise rows so the Exercise column shows the label only once.

#### Loading Expectations from `load_exercise_test_module`

Always use `load_exercise_test_module(exercise_key, "expectations")` to load the exercise-local expectations module. Do **not** use relative imports (`from .expectations import …`) — the module is loaded flat by the framework and relative imports will fail with `ImportError`.

#### Do Not Hardcode `variant="student"`

The `run_exercise_checks` context manager already sets the active variant. Let it propagate — do not pass `variant="student"` explicitly to `run_cell_and_capture_output` or `run_cell_with_input`. Explicit variants override the context manager and cause the solution notebook's self-check to test the student notebook instead.

### Variant Policy for Self-Check Cells

The self-check cell selects which notebook surface the checker reads through `PYTUTOR_ACTIVE_VARIANT`:

| Notebook | Cell content | Verifier (Gate H) |
| --- | --- | --- |
| `notebooks/student.ipynb` | `run_notebook_checks('<exercise_key>')` with **no** assignment | no finding |
| `notebooks/student.ipynb` | assigns `'student'` | no finding |
| `notebooks/student.ipynb` | assigns anything else | `WARN` |
| `notebooks/solution.ipynb` | no assignment | `ERROR` |
| `notebooks/solution.ipynb` | assigns anything other than `'solution'` | `ERROR` |

> **📋 Contract:** the student cell **may** omit the assignment, because `run_exercise_checks` resolves an unset `PYTUTOR_ACTIVE_VARIANT` to `student`. The solution cell **must** assign `'solution'`, or it reads `student.ipynb`. `scripts/exercise_scaffolder/base.py` emits exactly this shape; do not add a redundant student assignment.
>
> **⚠️ Important:** the student default only holds when the variable is unset **in that kernel**. After the solution self-checker has run in a kernel, that kernel keeps `PYTUTOR_ACTIVE_VARIANT=solution`, so re-running the student self-checker in it reads `solution.ipynb` and reports 🟢 OK for unfinished work. Remedy: restart the kernel (or give the solution notebook its own kernel session) and re-run. Never edit the notebook to work around this.

#### Verification Checklist for `student_checker_support.py`

Before considering an exercise complete, verify:

- [ ] `student_checker_support.py` exists in the exercise's `tests/` directory
- [ ] `CHECKS` list exports at least one check per exercise part
- [ ] Output checks compare captured output against expected values (not just "did it run?")
- [ ] Checks are interleaved by exercise, not batched by check type
- [ ] Student variant: **all** checks show 🔴 NO
- [ ] Solution variant: **all** checks show 🟢 OK
- [ ] Expectations are loaded via `load_exercise_test_module`, not relative imports
- [ ] No explicit `variant="student"` is passed to runtime helpers

---

## Technical Reference: Exercise Framework

The testing framework lives under [tests/exercise_framework/](../../tests/exercise_framework/).
Use the runtime helpers and keep exercise-specific support modules beside the canonical exercise-local test file when authoring or updating tests.

### Core Modules and Responsibilities

- `runtime.py`: notebook loading, tag extraction, execution, input simulation.
- `expectations.py`: normalised output and print-call expectations (exercise-level).
- `assertions.py`: consistent error messages for construct checks.
- `constructs.py`: AST-first construct checks (print usage, operators, string/int constant verification via `check_has_string_constant` and `check_has_int_constant`).
- `reporting.py`: table formatting and error normalisation for student-facing output.
- `api.py`: stable entry points for scripts and CLI checks.

Exercise-specific expected outputs, prompt text, and input data should live under each exercise's canonical test directory, for example [exercises/sequence/ex002_sequence_modify_basics/tests/expectations.py](../../exercises/sequence/ex002_sequence_modify_basics/tests/expectations.py).
Treat those exercise-local modules as the canonical source of support data for that exercise.

### Runtime Helpers

> **📋 Trailing newline contract**: Both `run_cell_and_capture_output()` and `run_cell_with_input()`
> strip the trailing `\n` that Python's `print()` always appends. The returned string is
> **already clean** — callers must not call `.strip()` or `.rstrip()` on the output.
> Expected output strings in expectations modules and tests must not include a trailing
> `\n`. This is a deliberate contract change: the trailing newline is a runtime artifact,
> never part of the output a student is asked to produce.

#### Core Helpers

##### `runtime.run_cell_and_capture_output(notebook_path, *, tag) -> str`

**Primary testing function** for notebook exercises. Executes a tagged cell and captures its print output.

- **Parameters**: `notebook_path` (exercise key `str` or canonical `Path`), `tag` (str)
- **Returns**: Captured stdout with the trailing `\n` already stripped. `input()` prompts are included in the output.

```python
output = runtime.run_cell_and_capture_output(
    "ex002_sequence_modify_basics",
    tag="exercise1",
    variant="solution",
)
assert output == "Hello Python!"
```

##### `runtime.run_cell_with_input(notebook_path, *, tag, inputs) -> str`

For exercises requiring user input, this function mocks `input()` with predetermined values while capturing print output.

- **Parameters**: `notebook_path` (exercise key `str` or canonical `Path`), `tag` (str), `inputs` (list[str])
- **Returns**: Captured stdout with the trailing `\n` already stripped (including prompts).
- **Raises**: `RuntimeError` if code calls `input()` more times than provided.

```python
output = runtime.run_cell_with_input(
    "ex003_sequence_modify_variables",
    tag="exercise1",
    inputs=["Alice", "Smith"],
    variant="solution",
)
assert "Alice Smith" in output
```

##### `runtime.get_explanation_cell(notebook_path, *, tag) -> str`

Extracts content from markdown reflection cells.

- **Parameters**: `notebook_path` (exercise key `str` or canonical `Path`), `tag` (str)
- **Returns**: Cell content string.

```python
expl = runtime.get_explanation_cell(
    "ex004_sequence_debug_syntax",
    tag="explanation1",
    variant="solution",
)
assert len(expl.strip()) > 10
```

#### Advanced Helpers

##### `runtime.extract_tagged_code(notebook_path, *, tag="student") -> str`

Extracts raw source code from tagged cells. Useful for **AST checks** (verifying constructs).

```python
code = runtime.extract_tagged_code(
    "ex002_sequence_modify_basics",
    tag="exercise1",
    variant="solution",
)
assert "for " in code, "Must use a for loop"
```

##### `runtime.exec_tagged_code(notebook_path, *, tag="student", filename_hint=None) -> dict`

Low-level executor. Returns the variable namespace (dict). Useful if you need to inspect variable values directly (rarely needed).

#### Environment & Paths

##### `runtime.resolve_notebook_path(notebook_path) -> Path`

Most tests use an `EXERCISE_KEY` constant. This function resolves that key, or an explicit canonical notebook `Path`, using the active variant contract and current resolver settings.

Path-like strings such as `"notebooks/ex001_slug.ipynb"` are rejected; use the exercise key instead.

**Usage in tests**:
Tests generally define a constant at the top:

```python
EXERCISE_KEY = "ex001_slug"
```

The runtime helpers call `resolve_notebook_path` internally, so you usually don't need to call this directly.

### Expectations Modules

Exercise expectations live in the exercise-local module
`exercises/<construct>/<exercise_key>/tests/expectations.py`. It is the **single
source** of expected outputs, prompt text and input data for that exercise.

1. The canonical test file **must** load it with `load_exercise_test_module(exercise_key, "expectations")`.
2. `tests/student_checker_support.py` **must** load the same module and **must not** re-declare its literals in a private dict.
3. **Do not** maintain two hand-written declarations of the same expected output. Two tables for one part drift apart and the part silently acquires two different truths.

Reference shape:
`exercises/sequence/ex011_sequence_gaps_consolidation/tests/expectations.py` declares
static expectations for parts 1, 2, 4, 5, 6, 7 and input cases for 3, 8, 9, 10;
both its checker and its test file read it.

Example for ex002:

```python
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

ex002 = load_exercise_test_module("ex002_sequence_modify_basics", "expectations")

assert ex002.EX002_EXPECTED_SINGLE_LINE
```

#### Naming conventions the quality verifier recognises

Expectation dicts are module-level names matching `EX<N>_<CONVENTION>`, where `N`
is the exercise number (`ex011` → `EX011_…`). Gate G counts the **union** of the
part keys of every recognised dict, ignoring reference aliases (see below), so an
exercise may split its expectations across several shape-specific dicts as long as
parts `1..parts` are covered.

| Family | Recognised suffixes |
| --- | --- |
| Static — what a part prints without reading input | `EXPECTED_OUTPUTS`, `EXPECTED_STATIC_OUTPUT`, `EXPECTED_STATIC_OUTPUTS`, `EXPECTED_SINGLE_LINE`, `EXPECTED_MULTI_LINE`, `EXPECTED_NUMERIC`, `EXPECTED_PRINT_CALLS` |
| Interactive — a runnable input case, or the prompts/inputs/post-input message it is driven with, for a part whose code calls `input()` | `INPUT_CASES`, `INPUT_EXPECTATIONS`, `INTERACTIVE_CASES`, `EXPECTED_PROMPTS`, `PROMPT_STRINGS`, `INPUT_PROMPTS`, `EXERCISE_INPUTS`, `FORMAT_VALIDATION` |

Dicts in neither family — supplementary `EX<N>_EDGE_CASES` or
`EX<N>_ORIGINAL_PROMPTS` data, and reference aliases — provide neither coverage
nor a runnable input case, and **must not** be used as the only declaration for a
part whose code calls `input()`.

> **📋 Classification contract:** a part whose notebook code calls `input()`
> **must** be declared by an interactive dict; a part that does not call
> `input()` **must not** be declared interactive. Declaring a part in both
> families is reported, and a static value is never allowed to be an empty
> placeholder. Both rules are enforced for every exercise by
> `tests/test_exercise_expectation_data.py`.

#### Derived reference outputs

An entirely interactive exercise **may** publish a quick-reference
`EX<N>_EXPECTED_OUTPUTS` as a single expected-output lookup for its tests and for
the quality verifier. Derive it from the input cases instead of writing it out
again:

```python
EX002_EXPECTED_OUTPUTS: Final[dict[int, str]] = {
    exercise_no: case["expected_output"]
    for exercise_no, case in EX002_INPUT_CASES.items()
}
```

A dict built this way is a **reference alias**, not a second static declaration,
and is accepted. It also declares no part of its own: it republishes the input
cases it is derived from, so Gate G counts those parts once, through the input-case
dict. Because an alias contributes no coverage, it cannot close a missing-part
report — deriving one with transformed keys (`case_no + 1`) still leaves the part
without an input case reported. Only a value-for-value mirror qualifies: a
hand-written literal dict, or a comprehension that derives anything else (a
concatenation, a different case field), is an independent declaration and is still
reported. Shipped examples:
`exercises/selection/ex002_selection_debug_if_then_else/tests/expectations.py`
and `exercises/selection/ex004_selection_modify_logical_operators/tests/expectations.py`.

The verifier gate set for these rules is documented in
[../developers/exercise-quality-verifier.md](../developers/exercise-quality-verifier.md).

### Reporting Helpers

Student-facing check tables should be generated via [exercise_runtime_support/exercise_framework/reporting.py](../../exercise_runtime_support/exercise_framework/reporting.py)
so formatting and error normalisation stay consistent across exercises.

The per-exercise rows produced for ex002 (columns `Exercise`, `Check`, `Status`, `Error`) are now the same grouped output shown in the final check-your-answers cells for ex003 through ex007. Each self-check cell now imports `exercise_runtime_support.student_checker` and calls `run_notebook_checks('<exercise_key>')`, which runs the specialised printers so every check gets its own row instead of the older single summary entry that appeared for ex003 and later. Treat this grouped layout as the canonical student-facing summary for all multi-part notebooks.

`render_grouped_table_with_errors` keeps long error text inside the Error column, so wrapped lines appear as continuation text without inserting extra grid separators. When reading new checker output you will therefore see multi-line errors indented in a single Error cell while the Exercise/Check/Status columns remain blank on the continuation lines.

---

## Running Tests

### Locally

```bash
# Run all tests
uv run pytest -q

# Run specific test file
uv run pytest exercises/sequence/ex002_sequence_modify_basics/tests/test_ex002_sequence_modify_basics.py -v

# Run and show output (debug prints)
uv run pytest exercises/sequence/ex002_sequence_modify_basics/tests/test_ex002_sequence_modify_basics.py -s
```

### Local Validation

This repository has no GitHub Actions workflows and no CI runner; there is no `.github/` tree or workflow configuration. Validate changes locally against the authoring contract:

```bash
uv run pytest --collect-only -q
uv run python scripts/run_pytest_variant.py --variant solution -q
```

`uv run pytest -q` runs the default solution-variant suite. Student-variant runs fail until the exercise is completed, which is expected. See [Infrastructure Testing Framework](../developers/testing-framework.md).

---

## Cell Tagging

Students write code in cells pre-tagged by the generator.

- **Tag format**: `exerciseN` (e.g., `exercise1`).
- **Matching**: Tags must match exactly.
- **Marker comments**: `# STUDENT` comments are **deprecated** and ignored. Only metadata tags are used.

---

## Summary Checklist

- [ ] **Strictness**: Does the test enforce correct casing/whitespace (unless explicitly checking for loose constraints)?
- [ ] **Constructs**: If this is a `for` loop lesson, does the test fail if no loop is used?
- [ ] **Granularity**: Are logic, constructs, and formatting tested separately (where appropriate) for better partial credit?
- [ ] **Grouping**: Is every test marked with `@pytest.mark.task(taskno=N)`?
- [ ] **Failure**: Do all tests fail before the student writes code?
- [ ] **Self-check cell**: Does `tests/student_checker_support.py` exist with output-verification checks, interleaved by exercise?
