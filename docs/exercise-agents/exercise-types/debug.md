# Debugging Exercise Formats

Students should be presented with a mixture of syntactic and logical errors. Where possible, choose mistakes that novice programmers genuinely make when learning the targeted construct. E.g. forgetting to assign the output of a function to a variable, e.g:

``` python
result = 3.14159 * radius ** 2
round(result, 2)
```

**Error count progression**:

- Exercises 1-5: Exactly **one** error per exercise to build confidence and focus attention.
- Exercises 6-10: Increase difficulty gradually; later parts can contain 2-3 coordinated bugs when it supports the learning goal.
- Errors should be **realistic** whenever possible. If a contrived bug is needed to highlight the objective, keep the surrounding code authentic.

**Notebook structure produced by the scaffolder**

- Every debug notebook starts with an orientation markdown cell (title, what to practise, how to work).
- For each exercise part `N`, the generator emits 5 cells:
  1. A markdown cell describing the goal and showing the **expected output**.
  2. A **read-only** buggy code cell (not tested, with `deletable: false` and `editable: false` metadata) that students run to observe the bug.
  3. A markdown reflection cell tagged `explanationN` prompting the student to record what went wrong.
  4. A `### 🐞 Debug this code` markdown header.
  5. A buggy code cell tagged `exerciseN` that students edit and that the self-checker tests.
- After the final exercise, an optional untagged scratch cell can remain for experiments; the grader ignores it.

A shortened JSON excerpt from a finished two-part debug notebook is shown below. It illustrates the exercise-local tag and cell structure that `scripts/new_exercise.py --type debug` scaffolds and that the tests rely on after you replace the generic placeholders with real exercise content:

```json
{
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": { "id": "7a1f4c2d", "language": "markdown" },
      "source": [
        "# Debug Syntax Errors\n",
        "In this notebook, you'll fix common syntax errors...\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": { "id": "1d93b6ef", "language": "markdown" },
      "source": [
        "## Exercise 1 — Print a message\n",
        "**Expected output:**\n",
        "```\n",
        "Hello World!\n",
        "```"
      ]
    },
    {
      "cell_type": "code",
      "metadata": { "id": "e4cb98a1", "language": "python", "deletable": false, "editable": false },
      "execution_count": null,
      "outputs": [],
      "source": [
        "# READ-ONLY — observe the buggy code below\n",
        "print(\"Hello World!\"\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": { "id": "0fb3d217", "language": "markdown", "tags": ["explanation1"] },
      "source": [
        "### What actually happened\n",
        "Describe briefly what happened when you ran the code.\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": { "id": "a1b2c3d4", "language": "markdown" },
      "source": [
        "### 🐞 Debug this code\n"
      ]
    },
    {
      "cell_type": "code",
      "metadata": { "id": "f5ca98b2", "language": "python", "tags": ["exercise1"] },
      "execution_count": null,
      "outputs": [],
      "source": [
        "# BUGGY CODE (students edit this tagged cell)\n",
        "print(\"Hello World!\"\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": { "id": "9a6d50ce", "language": "markdown" },
      "source": [
        "## Exercise 2 — Join two words\n",
        "**Expected output:**\n",
        "```\n",
        "Learning Python\n",
        "```"
      ]
    },
    {
      "cell_type": "code",
      "metadata": { "id": "b7dc09c3", "language": "python", "deletable": false, "editable": false },
      "execution_count": null,
      "outputs": [],
      "source": [
        "# READ-ONLY — observe the buggy code below\n",
        "print(\"Learning\" \"Python\")\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": { "id": "b82a6405", "language": "markdown", "tags": ["explanation2"] },
      "source": [
        "### What actually happened\n",
        "Explain the error or incorrect output you observed.\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": { "id": "c3d4e5f6", "language": "markdown" },
      "source": [
        "### 🐞 Debug this code\n"
      ]
    },
    {
      "cell_type": "code",
      "metadata": { "id": "3f2ab471", "language": "python", "tags": ["exercise2"] },
      "execution_count": null,
      "outputs": [],
      "source": [
        "# BUGGY CODE (students edit this tagged cell)\n",
        "print(\"Learning\" \"Python\")\n"
      ]
    }
  ]
}
```

**Tag requirements**

- Each **editable** buggy code cell that the grader executes **must** carry exactly one `exerciseN` tag. Tests such as [exercises/sequence/ex002_sequence_modify_basics/tests/test_ex002_sequence_modify_basics.py](../../../exercises/sequence/ex002_sequence_modify_basics/tests/test_ex002_sequence_modify_basics.py) and [exercises/sequence/ex004_sequence_debug_syntax/tests/test_ex004_sequence_debug_syntax.py](../../../exercises/sequence/ex004_sequence_debug_syntax/tests/test_ex004_sequence_debug_syntax.py) rely on these tags when calling `run_cell_and_capture_output()`.
- The **read-only** buggy code cell must **not** carry an `exerciseN` tag. It should have `deletable: false` and `editable: false` metadata to prevent editing in Jupyter front-ends.
- The reflection markdown cell after each buggy implementation **must** carry the matching `explanationN` tag. Automated checks use `get_explanation_cell()` to enforce this.
- Tags are case-sensitive; do not use variations like `Exercise1` or `exercise_1`.

**Explanation expectations**

- Students must rewrite the code so it behaves correctly **and** complete the explanation cell with a meaningful summary of the bug. Fresh scaffolds can start with local placeholder explanation-validation constants in the generated test module, but once the exercise contract stabilises, move those values into an exercise-local support module rather than inlining them in individual tests. Ex004 shows the target pattern: the live minimum is `EX004_MIN_EXPLANATION_LENGTH = 50` in [exercises/sequence/ex004_sequence_debug_syntax/tests/expectations.py](../../../exercises/sequence/ex004_sequence_debug_syntax/tests/expectations.py), and [exercises/sequence/ex004_sequence_debug_syntax/tests/test_ex004_sequence_debug_syntax.py](../../../exercises/sequence/ex004_sequence_debug_syntax/tests/test_ex004_sequence_debug_syntax.py) loads that value from the same canonical exercise-local `tests/` directory.
- The student-facing explanation prompt stays neutral. Teacher-facing clarifications belong in the exercise-local solution notebook, which keeps the same tags but may include fuller commentary.

## WJEC command words

A debug part can carry a WJEC command word as the **specification**: the command word states what the program should do, and the buggy code deviates from it.

- Weave the command word into the task statement when the part implements a WJEC pattern. Do not add a separate `**Command word:**` line.
- Put the command word in the task statement, never in the exercise title.
- Do not use the command word to name the bug or the error category. *"Output the total of all numbers entered"* is a specification; *"the total is not cast to a string"* is a spoiler.
- Do not add a command word to a syntax-only part (a missing bracket, an unclosed string, a misspelled variable).
- Keep the `explanationN` prompt neutral. Do not ask "which command word did the program fail?" in the student notebook.
- See [WJEC Algorithm Command Words](../wjec-command-words.md) for the register, construct fit, and prompt/input convention.
- The test checks the corrected behaviour and, where the fix depends on input, that the input variable is used rather than a hard-coded value.

## Critical Principles for Student-Facing Debugging Exercises

### 1. **Never reveal the bug in the exercise title**

Students must discover the issue themselves.

❌ **Bad**: "Exercise 1 — Missing closing parenthesis"

✅ **Good**: "Exercise 1 — Print a message"

### 2. **Keep prompts and `What actually happened` neutral**

The buggy code cell and its surrounding markdown should only define the goal and expected output. Avoid hinting at the fix or naming the error category.

### 3. **Every exercise includes a genuine bug**

The buggy cell must either raise an error or emit incorrect output until the student fixes it. Working code masquerading as a debug exercise fails the learning objective and will cause tests that expect changes to be pointless.

### 4. **No hint comments in the buggy code**

Remove comments that point out the fault (for example, `# missing brackets`). Let the behaviour itself signal the problem.

### 5. **Separate student and teacher messaging**

- Student notebook (`notebooks/student.ipynb` inside the exercise folder): neutral titles and prompts, buggy code, concise reflection prompt.
- Solution notebook (`notebooks/solution.ipynb` inside the same exercise folder): includes the corrected code plus optional teaching notes, keeping the same tag structure so tests can run against either version via the explicit variant contract (`--variant student|solution`). When writing the corrected code, follow the one-thing-per-line contract in `.opencode/agents/exercise-generation.md` §3.9 so students can observe how variables change (for example, use `print("…")` then `age_input = input()` and `age = int(age_input)` on separate lines, then increment with `age = age + 1` on the next, and print the finished value last). Avoid compressing multiple transformations into single, compact expressions which hide intermediate steps — including maths or calls inside `print()` arguments or f-string braces. A compact line may appear in the buggy cell only where compactness is the fault being taught. From ex009 solutions onward (§3.9 boundary), corrected printed messages are direct `print(f"…")` with plain variable names only.

### 6. **Progress difficulty deliberately**

Early parts typically focus on single syntax slips; later parts can combine syntax and logic bugs (for example, a missing cast *and* a string format error) as long as the resulting debugging task stays manageable for Years 9-11.

## Testing guidance (required)

- Use helpers from `exercise_runtime_support.exercise_framework` to execute tagged cells and capture output. They respect the active variant contract so the same checks run against student and solution notebooks.
- Verify both the corrected programme behaviour and the filled-in explanation cells.
- For input-driven exercises, prefer `run_cell_with_input()` to provide deterministic inputs.

Example pattern for a mature debug exercise test module:

```python
import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    get_explanation_cell,
    resolve_exercise_notebook_path,
    run_cell_and_capture_output,
    run_cell_with_input,
)
from exercise_runtime_support.exercise_framework.expectations_helpers import (
    is_valid_explanation,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

EXERCISE_KEY = "ex004_sequence_debug_syntax"
ex004 = load_exercise_test_module(EXERCISE_KEY, "expectations")
NOTEBOOK_PATH = resolve_exercise_notebook_path(EXERCISE_KEY)
CACHE = RuntimeCache()

@pytest.mark.parametrize(
    ("tag", "expected"),
    [
        ("exercise1", ex004.EX004_EXPECTED_SINGLE_LINE[1]),
        ("exercise2", ex004.EX004_EXPECTED_SINGLE_LINE[2]),
    ],
)
def test_exercise_output(tag: str, expected: str) -> None:
    output = run_cell_and_capture_output(NOTEBOOK_PATH, tag=tag, cache=CACHE)
    assert output == expected


def test_exercise7_handles_input() -> None:
    output = run_cell_with_input(
        NOTEBOOK_PATH,
        tag="exercise7",
        inputs=["5"],
        cache=CACHE,
    )
    assert ex004.EX004_PROMPT_STRINGS[7] in output
    assert ex004.EX004_FORMAT_VALIDATION[7] in output


@pytest.mark.parametrize("tag", [f"explanation{i}" for i in range(1, 11)])
def test_explanations_have_content(tag: str) -> None:
    explanation = get_explanation_cell(NOTEBOOK_PATH, tag=tag)
    assert is_valid_explanation(
        explanation,
        min_length=ex004.EX004_MIN_EXPLANATION_LENGTH,
        placeholder_phrases=ex004.EX004_PLACEHOLDER_PHRASES,
    )
```

## Summary checklist for authoring debug exercises

- [ ] Every exercise contains a real bug (syntax, runtime, or logic).
- [ ] Exercise titles and prompts remain neutral (no spoilers, no hints).
- [ ] Each part has a read-only buggy code cell (`deletable: false`, `editable: false`) for students to observe the bug.
- [ ] Each part has an editable buggy code cell tagged `exercise1` … `exerciseN` that students fix.
- [ ] Each part has a `### 🐞 Debug this code` markdown header between the explanation and the editable cell.
- [ ] Reflection markdown cells are tagged `explanation1` … `explanationN` and the default text encourages students to describe what went wrong.
- [ ] Solution notebooks mirror the structure and tags while demonstrating the corrected code.
- [ ] Any WJEC command word is used only where the part implements that pattern, is not in the title, and does not name the bug.
- [ ] Tests verify the corrected behaviour *and* enforce explanation content using the helpers in `exercise_runtime_support.exercise_framework`.
- [ ] Corrected solution code is one thing per line (§3.9 in `.opencode/agents/exercise-generation.md`); any compact line remains only where compactness is the taught fault, and tests reject compact corrected submissions.
