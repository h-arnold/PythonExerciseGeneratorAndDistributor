# Refactoring Exercise Formats

Refactoring exercises present students with **working** code that is written
in a less-than-ideal manner and ask them to rewrite it in a more ideal manner
**without changing what the program does**. The output before and after the
refactor must be identical. Each part has a **singular focus** — one code
smell, removed in one named way — so students concentrate on a single
principle from WJEC 1.5.1 (readability, extensibility, maintainability, or
modularity) rather than "tidying up" in general.

Refactor sits between modify and make in the progression of independence:

| Type | Starter code | Behaviour after the task | What is graded |
| --- | --- | --- | --- |
| Debug | Broken | Changed (fixed) | Corrected behaviour |
| Modify | Working | Changed (new requirement) | New behaviour |
| **Refactor** | **Working** | **Unchanged** | **Same behaviour, better structure** |
| Gaps | Incomplete | Completed | Behaviour of the missing lines |
| Make | None (placeholder) | Created | Behaviour of new code |

Do not blur refactor with its neighbours:

- If the required output **differs** from the starter code, the task is a
  modify exercise, not a refactor. (The first three parts of
  [ex003_selection_modify_elif_boundaries](../../../exercises/selection/ex003_selection_modify_elif_boundaries/README.md)
  are pure refactors living in a modify notebook; refactor parts deserve
  their own type so the notebook, the scaffolder, and the tests all say so.)
- If the starter code **does not run or runs wrongly**, the task is a debug
  exercise. Refactor starter code must run cleanly and produce the expected
  output before the student touches it — students run it first to establish
  the baseline they must preserve.
- If only **part** of the code is given, the task is gap-fill.

## Where refactor exercises sit

Refactor exercises are introduced **alongside functions and procedures**,
when students have the constructs needed to rewrite code structurally. There
is no fixed construct placement and no per-focus "earliest construct" rule:
the teacher asks for refactor-style exercises when a focus is appropriate,
and the set is filed under the construct matching the focus being
consolidated, as requested. The standing rule is construct isolation as
usual — starter code and required rewrite may only use constructs students
have been taught by that point. Confirm the focus fits the students in
front of you, rather than assuming a placement from this guide.

## Refactor foci, mapped to WJEC 1.5.1 principles

One notebook keeps **one focus family** across all its parts (see Progression
below). Choose the family from this table, or ask for the focus that fits the
current teaching point.

| Focus (the smell) | Principle | Required rewrite |
| --- | --- | --- |
| Single-letter / vague names (`a`, `x`, `temp1`) | Readability | Meaningful names for variables and parameters |
| Magic numbers (bare `50`, `0.2` buried in calculations and comparisons) | Readability, extensibility | Named constants (UPPER_CASE) or meaningfully named variables, used everywhere the literal was |
| One dense line hiding several steps | Readability | Stepwise named intermediates, one thing per line (§3.9) |
| Repeated literal in several places | Maintainability | One named variable/constant, referenced everywhere |
| Vague boolean flag (`f`, `ok`) | Readability | Self-documenting boolean name (e.g. `is_valid_password`) |
| Threshold literal in a comparison | Maintainability | UPPER_CASE constant in the comparison (the ex003 pattern) |
| The same lines repeated for item 1, item 2, item 3 | Maintainability (DRY) | A loop (`for`/`while`) over the varying data |
| Repeated calculation block with different values | Modularity, maintainability | Extract a function/procedure and call it at each site |
| Hard-coded values inside a calculation | Extensibility | Parameters: pass the varying values in |
| One long function doing several jobs | Maintainability (single responsibility), modularity | Split into small functions, each with one job, coordinated by the caller |
| Function reading a global instead of being passed what it needs | Modularity (low coupling, in GCSE terms) | Accept the values as parameters |

Formats that look plausible but are **not** good graded refactor foci:

- **Pure formatting/indentation.** AST checks cannot judge layout, and the
  starter code in this repository is already formatted. Do not author a part
  whose only improvement is whitespace.
- **Adding comments.** Comment presence is a weak proxy for comment quality
  and cannot be auto-graded beyond "some text exists". Teach commenting
  through normal classroom discussion and, where functions have been taught,
  docstrings on extracted functions — not as a standalone graded focus.

## Progression within a notebook

A refactor notebook has **10 parts** (`exercise1` through `exercise10`), as
with debug and modify notebooks. If a specific set genuinely needs fewer
parts, the teacher asks for that explicitly; do not default to a shorter
notebook. Parts escalate inside the one focus family. Resist mixing families
in a single notebook until a later consolidation set.

- **Parts 1–3:** Tiny code (3–6 lines), one instance of the smell, and the
  exact target is prescribed in the task — the constant name, the variable
  names, or the function name and signature. The learning goal is the
  mechanics of the transformation and the discovery that output must not
  change.
- **Parts 4–7:** The smell occurs two or three times, or the code reads user
  input (so behaviour preservation must be checked with more than the one
  shown example). Target names are still prescribed where the test must
  refer to them.
- **Parts 8–10:** Larger code, the student chooses their own names, and the
  task states the *criteria* a good name/signature must meet ("each repeated
  calculation must happen in one place"). Tests for these parts must be
  structural invariants that do not depend on the student's chosen names
  (e.g. "the multiplication appears exactly once", "no bare literal `50`
  remains outside the constant definition"). If a criterion cannot be
  expressed without prescribing a name, prescribe the name — do not weaken
  the test to match.

**One smell per part.** The starter code is deliberately *not* bad in any
other way: names other than the target are meaningful, layout is clean, and
the code is one thing per line (§3.9) apart from the taught smell itself. A
part that simultaneously demands renaming, de-duplication, and extraction
teaches none of them. The one exception to §3.9 in starter code is where
compactness *is* the smell (a dense line students expand into steps), in the
same spirit as the debug exception; the refactored solution must comply
fully.

## Notebook structure produced by the scaffolder

Every refactor notebook starts with an orientation markdown cell (title, what
refactoring means here — same output, better code — and how to work). For
each exercise part `N`, the generator emits 2 cells:

1. A markdown cell with a neutral heading, the **original code** in a fenced
   `python` block, the **task** (which names the required end state
   explicitly), and the **expected output (unchanged)** in a plain fenced
   block.
2. A code cell tagged `exerciseN` containing the original code verbatim,
   under a `# Exercise N — REFACTOR THIS CODE` comment. This is the cell
   students edit in place, as in modify exercises; there is no separate
   read-only copy, because the original is already shown in the markdown
   above and runs correctly.
3. A markdown check-link cell — `🏁️ **Finished?** ✅ [Check your work](#check-your-work).`
   — immediately after the code cell, linking to the self-checker at the
   end of the notebook. Every exercise part ends with this link, exactly as
   in debug notebooks, so students can jump to the checker after any part
   rather than only at the end. (The scaffolder's base class appends this
   cell after each part; do not remove it when authoring.)

There are **no reflection/explanation cells** in refactor notebooks.
Written reflection on what went wrong belongs to debug exercises; refactor
notebooks stay focused on the rewrite itself. Do not add `explanationN`
tags to a refactor notebook.

After the final exercise, the shared untagged scratch cell and the
auto-appended self-check cell follow, as with every other type.

A shortened JSON excerpt from a two-part refactor notebook is shown below.
Both parts extract the repeated calculation into the same function shape;
part 2 varies the values, which is what makes parameterisation testable.

```json
{
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": { "id": "7a1f4c2d", "language": "markdown" },
      "source": [
        "# Refactoring: Shopping Totals\n",
        "In each exercise the code already works. Your job is to make it better **without changing its output**.\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": { "id": "1d93b6ef", "language": "markdown" },
      "source": [
        "## Exercise 1 — Shop totals\n",
        "\n",
        "**Original code:**\n",
        "```python\n",
        "apples_total = 6 * 2\n",
        "oranges_total = 4 * 2\n",
        "bananas_total = 8 * 2\n",
        "print(f\"Apples cost: {apples_total}\")\n",
        "print(f\"Oranges cost: {oranges_total}\")\n",
        "print(f\"Bananas cost: {bananas_total}\")\n",
        "```\n",
        "\n",
        "**Task:** Refactor the code so the calculation `quantity * price_per_item` happens in **one place**, inside a function called `calculate_total(quantity, price_per_item)` that returns the total. Call the function once for each fruit. The output must not change.\n",
        "\n",
        "**Expected output (unchanged):**\n",
        "```\n",
        "Apples cost: 12\n",
        "Oranges cost: 8\n",
        "Bananas cost: 16\n",
        "```\n"
      ]
    },
    {
      "cell_type": "code",
      "metadata": { "id": "e4cb98a1", "language": "python", "tags": ["exercise1"] },
      "execution_count": null,
      "outputs": [],
      "source": [
        "# Exercise 1 — REFACTOR THIS CODE\n",
        "# Run it first: the output must stay exactly the same after your refactor.\n",
        "apples_total = 6 * 2\n",
        "oranges_total = 4 * 2\n",
        "bananas_total = 8 * 2\n",
        "print(f\"Apples cost: {apples_total}\")\n",
        "print(f\"Oranges cost: {oranges_total}\")\n",
        "print(f\"Bananas cost: {bananas_total}\")\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": { "id": "a1b2c3d4", "language": "markdown" },
      "source": [
        "🏁️ **Finished?** ✅ [Check your work](#check-your-work).\n"
      ]
    }
  ]
}
```

**Tag requirements**

- Each editable code cell that the grader executes **must** carry exactly
  one `exerciseN` tag (case-sensitive: `exercise1`, not `Exercise1` or
  `exercise_1`), and `metadata.language` of `"python"`.
- Do **not** add `explanationN` reflection cells or tags; those are reserved
  for debug exercises.
- The original code appears in a markdown fenced block and in the tagged
  cell, but in **no other** executable cell. Any scratch cell stays untagged
  so the grader ignores it.

**Title and prompt rules**

- Exercise **titles stay neutral** — name the program's purpose
  ("Exercise 1 — Shop totals"), never the technique ("Extract a function",
  "Remove duplication"). This matches debug/modify practice and keeps the
  habit of describing behaviour, not mechanism.
- The **task is the opposite**: it must name the required end state
  precisely, because the tests grade structure. State every prescribed name
  (constant, variable, function and its parameters) and every absence the
  tests will check ("the bare number 50 must not appear in any comparison").
  Unlike debug, there is nothing to hide — an unannounced structural
  requirement graded by AST is unfair, and "make it better" without a stated
  target cannot be graded at all.
- Always state that the **output must not change**, and show that output.
  For input-driven parts, warn that the program will also be tested with
  different inputs.

#### WJEC command words

Refactoring parts do not, as a rule, carry WJEC algorithm command words:
the command-word register describes what a program should *do* ("output the
total…", "prompt the user to input…"), and a refactor task is about how the
code is *written*, not new behaviour. Do not bolt a command word onto a part
to make it look WJEC-flavoured.

- If the **original** program implements a command-word pattern, the task
  may refer to that behaviour in passing ("…so the program still outputs the
  total of all numbers entered"), woven into the task text as usual — never
  as a separate `**Command word:**` line, and never in the title.
- Do not use a command word to name the transformation ("extract a
  subroutine" is not a command word in the register; it is the task).
- Keeping the original behaviour includes its prompts: where prompts are
  present, keep them as `print("…")` then `input()` on separate lines in
  both the original and the solution, and show entries as `[Input: value]`
  in the expected output. See [WJEC Algorithm Command Words](../wjec-command-words.md).

## Critical Principles for Student-Facing Refactoring Exercises

### 1. **The starter code works — and looks like it**

Students run the tagged cell before touching it and see success. That
baseline run is the point: refactoring is only safe if you can prove the
output did not change. Never ship starter code that crashes or misbehaves;
that is debug, and it teaches students that "refactor" means "fix".

### 2. **Exactly one smell per part**

The original code exhibits the single focus of the part and is otherwise
exemplary: meaningful names (except where naming *is* the smell), clean
layout, one thing per line (§3.9). Comments in the starter code must not
point at the smell (`# TODO: extract a function from this` gives away the
task). If a part needs two improvements, it is two parts.

### 3. **The task prescribes the graded end state**

Every name, signature, and absence the tests check must be stated in the
task. Prescription is scaffolding, and it fades: exact names in early parts,
criteria-based structural requirements in later parts (see Progression).
What never fades is the requirement that the task and the tests describe
the *same* end state — author them together, part by part.

### 4. **Behaviour preservation is demonstrated, not asserted**

Show the expected output in the markdown, and where the part takes input,
test with at least one input case beyond the shown example. A student who
hard-codes the shown output, or whose extraction only works for the
original values, must fail. For parameterised functions this is mechanical:
call the function with novel arguments (see Testing).

### 5. **Separate student and teacher messaging**

- Student notebook: neutral titles, the original code, the exact task, and
  the unchanged expected output.
- Solution notebook: the same tags and structure with the refactored code,
  plus optional teacher-facing commentary naming the WJEC 1.5.1 principle
  the part improves. Refactored solution cells follow §3.9 fully — an
  extracted function body expands its calculation into a named variable
  before `return`, and printed messages are direct `print(f"…")` with plain
  variable names from the ex009 boundary onward.

## Testing Guidance (required)

Refactor inverts the usual test emphasis. For every other type, output is
the primary signal and structure is supporting; here **the untouched starter
code already produces the correct output**, so an output test on its own
passes before the student does anything — violating the initial-failure
rule in [Exercise Testing](../exercise-testing.md). The structural checks
are therefore primary, and each part's tests must combine both signals:

1. **Behaviour preserved (regression guard).** Run the tagged cell and
   compare stdout exactly against the expected output — the same output the
   starter code produces. For input-driven parts, use
   `run_cell_with_input()` with the shown case **and** at least one unseen
   case, so preservation is demonstrated rather than asserted.
2. **Structure changed (the refactor itself).** AST checks over
   `extract_tagged_code()` proving the required end state and the removal
   of the smell:
   - *Presence:* the prescribed constant/function/variable exists, is
     defined once, and is actually used/called (`calculate_total` called
     three times, not merely defined).
   - *Absence:* the old pattern is gone — the bare literal no longer appears
     in comparisons/calculations outside its constant definition, the old
     vague names no longer appear as identifiers, the duplicated
     multiplication now appears exactly once.
   - *Signature, where prescribed:* parameter names/count for extracted
     functions, so `exec_tagged_code()` can call the function with novel
     arguments and check the returned value. This is the strongest
     parameterisation test available: a hard-coded function body fails it
     even though its printed output matches.

**Combine the signals in the logic test.** Following the ex003 refactor
precedent, a part's behaviour test should assert the structural condition
*and* the output, so no test passes on the untouched notebook and a
correct-output-but-unrefactored submission scores nothing for that part.
Keep the pure structure test as its own `@pytest.mark.task(taskno=N)` test
as well, for partial credit and a clearer failure message.

**Mirror the combination in the self-checker.** The classic refactor trap
is a self-check row that goes green on the starter code because the output
matches. In `student_checker_support.py`, each part's output row must
require the structural condition too — label it honestly, e.g.
`"Correct output (and uses constants)"` — exactly as
`ex003_selection_modify_elif_boundaries` does for its pure-refactor parts.
Interleave checks by exercise as usual.

Example pattern for an extract-and-parameterise part:

```python
import ast

import pytest

from exercise_runtime_support.exercise_framework import (
    RuntimeCache,
    exec_tagged_code,
    extract_tagged_code,
    resolve_exercise_notebook_path,
    run_cell_and_capture_output,
)
from exercise_runtime_support.exercise_test_support import load_exercise_test_module

EXERCISE_KEY = "ex099_functions_refactor_extract_function"
ex099 = load_exercise_test_module(EXERCISE_KEY, "expectations")
NOTEBOOK_PATH = resolve_exercise_notebook_path(EXERCISE_KEY)
CACHE = RuntimeCache()


def _tree(tag: str) -> ast.Module:
    return ast.parse(extract_tagged_code(NOTEBOOK_PATH, tag=tag, cache=CACHE))


def _function(tree: ast.Module, name: str) -> ast.FunctionDef:
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    raise AssertionError(f"function {name!r} not defined")


@pytest.mark.task(taskno=1)
def test_exercise1_output_unchanged_and_extracted() -> None:
    tree = _tree("exercise1")
    fn = _function(tree, "calculate_total")
    assert [a.arg for a in fn.args.args] == ["quantity", "price_per_item"]
    calls = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "calculate_total"
    ]
    assert len(calls) == 3, "calculate_total must be called once per fruit"
    multiplications = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mult)
    ]
    assert len(multiplications) == 1, "the calculation must happen in one place only"
    output = run_cell_and_capture_output(NOTEBOOK_PATH, tag="exercise1", cache=CACHE)
    assert output == ex099.EX099_EXPECTED_OUTPUTS[1]


@pytest.mark.task(taskno=1)
def test_exercise1_function_is_parameterised() -> None:
    namespace = exec_tagged_code(NOTEBOOK_PATH, tag="exercise1")
    assert namespace["calculate_total"](5, 3) == 15
```

- The student-variant tests **must fail** against the untouched notebook:
  the output is already correct, so it is the structural and
  novel-argument assertions that carry the failure. Confirm this before
  publishing, for both the pytest suite and every self-check row.
- Expectations (expected outputs, input cases) live once in the
  exercise-local `tests/expectations.py`; the test module and
  `student_checker_support.py` both load it. Structural expectations that
  are part of the task contract (prescribed names, banned literals) may
  sit beside the outputs they belong to.
- Prefer the complete check set: a part whose tests only check "a function
  exists" passes on code that defines the function and never calls it.
  Presence, use, and absence of the smell are three separate claims —
  test each that the task statement makes.

## Summary Checklist for Authoring Refactoring Exercises

- [ ] Notebook has 10 parts (or the number the teacher explicitly asked
      for), one focus family, mapped to a WJEC 1.5.1 principle.
- [ ] Starter code runs cleanly and produces the expected output before the
      student touches it; no bugs, no missing pieces.
- [ ] Exactly one smell per part; the rest of the starter code is exemplary
      and one thing per line (§3.9), apart from the smell itself.
- [ ] Exercise titles are neutral (the program's purpose, not the
      technique); the task states the required end state precisely,
      including every prescribed name and every required absence.
- [ ] The task states that the output must not change, and shows it;
      input-driven parts warn of unseen input cases.
- [ ] Each part is a markdown + tagged `exerciseN` code cell pair containing
      the original code, followed by the `🏁️ Finished? [Check your work](#check-your-work)`
      link cell; there are no `explanationN` cells.
- [ ] Student and solution notebooks mirror tags and structure; solution
      cells are fully refactored and one thing per line.
- [ ] Tests combine structure and behaviour so the untouched notebook
      fails every part; parameterised functions are probed with novel
      arguments via `exec_tagged_code()`.
- [ ] `student_checker_support.py` rows require the structural condition as
      well as correct output, interleaved by exercise; student variant is
      all-red, solution variant all-green.
- [ ] No WJEC command word is bolted on; any that appears describes the
      preserved behaviour of the original program, woven into the task.
