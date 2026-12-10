# Infrastructure Testing Framework

This document describes the testing framework for the **codebase itself**, ensuring the reliability of the tools, scripts, and automation used to generate and manage exercises.

For details on **testing student notebooks**, see [Exercise Testing](../exercise-agents/exercise-testing.md).

> Source of truth: execution/discovery/runtime contracts are defined in [docs/developers/execution-model.md](execution-model.md).
>
> Canonical exercise-specific tests belong in `exercises/<construct>/<exercise_key>/tests/`. Exported Classroom repositories preserve exercise-local tests and student notebooks at their canonical paths. Packaged templates ship the metadata-backed runtime surface (`exercise_metadata/`, per-exercise `exercise.json`, canonical student notebooks, and canonical exercise-local tests) with no solution notebooks or flattened mirrors. See [execution-model.md](execution-model.md) for the full contract.
>
> The generic teacher-side Classroom 50 grader and bundle builder are documented in [classroom50-autograder.md](classroom50-autograder.md).
>
> Notebook readability self-checks are part of the student-facing notebook
> orchestrator, not functional pytest grading or the exercise quality gates.
> [execution-model.md](execution-model.md) is the canonical execution, variant
> and source/export contract; detailed readability policy and grading boundary
> are documented below.

## Overview

The repository's infrastructure (scaffolding scripts, grader logic, CLI tools, and documentation) is tested using `pytest`. These tests ensure that:

1. **Exercise Generation**: The `new_exercise` script creates valid, compilable, and standards-compliant exercises.
2. **Grading Logic**: The public exercise framework lives under `exercise_runtime_support/exercise_framework/`, with compatibility coverage and repository tests under `tests/exercise_framework/`.
3. **Template CLI**: The template repository tools work as expected.
4. **Documentation**: Exercise validation rules are respected.

Pytest discovery uses the configured roots in `pyproject.toml` (`testpaths = ["tests", "exercises"]`) so shared infrastructure and canonical exercise-scoped tests are both discoverable.

## Running Tests

### Standard Execution

Run the full suite using `uv`:

```bash
uv run pytest -q
```

Because raw `uv run pytest -q` exercises the default solution variant, the canonical source-repository check is a collection pass plus the explicit solution-variant run:

```bash
uv run pytest --collect-only -q
uv run python scripts/run_pytest_variant.py --variant solution -q
```

Raw pytest uses the repository orchestration default, which is the solution
variant. To verify expected unfinished student work, use an explicit student
variant and a canonical exercise-local test path, for example:

```bash
uv run python scripts/run_pytest_variant.py --variant student \
  exercises/sequence/ex002_sequence_modify_basics/tests/test_ex002_sequence_modify_basics.py -q
```

Student-variant failures are expected classroom evidence; they are not defects
to repair by changing the student notebook during infrastructure validation.

### Targeted Execution

Run tests for specific components:

```bash
# Test the grading logic itself
uv run pytest tests/exercise_framework/test_runtime.py

# Test the exercise generator script
uv run pytest tests/test_new_exercise.py

# Test the template repo CLI (`repoman`)
uv run pytest tests/template_repo_cli/

# Test the generic Classroom 50 grader and bundle builder
uv run pytest tests/test_classroom50_bundle_stage4.py tests/test_classroom50_autograder_docs.py

# Test the Python 3.14 runtime pins
uv run pytest tests/test_runtime_python_version.py
```

## Key Test Suites

### 1. Exercise Scaffolding (`tests/test_new_exercise.py`)

Tests for `scripts/new_exercise.py`. Checks include:

- Generating files with correct paths and names.
- Creating valid JSON notebook structures.
- Populating default content.

### 2. Template CLI (`tests/template_repo_cli/`) — `repoman`

Integration tests for the template repository CLI. These tests verify:

- Filesystem operations (copying files and directories, workspace creation/cleanup).
- GitHub interactions (via mocked `subprocess.run` or `gh` command outputs).
- Configuration parsing and selection logic.
- Packaging behaviour (e.g., that `TemplatePackager` copies the required base files and runtime-only shared `tests/` infrastructure for exercise checks and notebook self-checks).

> **ℹ️ Note:** Test-only helpers and fixtures are kept under `tests/` and are not part of the runtime surface. The template CLI follows a canonical-only exercise-local contract with no legacy compatibility paths.

### 3. Supporting helpers & locations

This repository provides a small set of shared helpers used across infrastructure tests and the CLI; knowing their locations helps future contributors write consistent tests and tools.

- `tests/exercise_framework/` — the current notebook testing framework. Use `runtime.py` for execution helpers, `constructs.py` for AST checks (print usage, operators, and string/int constant verification via `check_has_string_constant` / `check_has_int_constant`), `assertions.py` for consistent messages, and `reporting.py` for table output. Detailed behaviour for notebook grading is documented in `docs/exercise-agents/exercise-testing.md`.

- `exercise_runtime_support/notebook_grader.py` — low-level grading helpers (JSON parsing, tagged cell extraction, execution). The compatibility wrapper at `tests/notebook_grader.py` exists for repository/test-template parity.

- `scripts/template_repo_cli/utils/` — utility functions for the template CLI and packager, notably:
  - `filesystem.py` (e.g., `safe_copy_file`, `safe_copy_directory`)
  - `validation.py` (name/construct/type validators; note that exercise type is canonical metadata rather than a canonical path segment)

- `scripts/template_repo_cli/core/` — core components implementing CLI behaviour: `collector.py`, `packager/`, `selector.py`, and `github.py`.

Important note on similarly-named helpers:

- There are two supported `resolve_notebook_path()` helpers in the codebase:
- `exercise_runtime_support.exercise_framework.paths::resolve_notebook_path` is the framework entry point and respects the current notebook-variant selection.
- `exercise_metadata.resolver::resolve_notebook_path` resolves canonical notebook locations directly from `exercise_key` metadata.

Breaking-change migration note:

- Removed symbols: `exercise_runtime_support.notebook_grader::resolve_notebook_path` and `exercise_runtime_support.exercise_framework.runtime::resolve_notebook_path`.
- Canonical replacement for runtime and test helpers: `exercise_runtime_support.exercise_framework.paths::resolve_notebook_path`.
- Canonical replacement for metadata-driven canonical lookup: `exercise_metadata.resolver::resolve_notebook_path`.

Recommendation: For runtime and test execution helpers, use `exercise_runtime_support.exercise_framework.paths::resolve_notebook_path`. For template CLI canonical file collection, use `exercise_metadata.resolver::resolve_notebook_path`. Do not treat notebook paths as the canonical exercise identity in new guidance or new APIs.

Resolver identity contract:

- For notebook self-check cells and author-facing exercise guidance, the canonical identity is the `exercise_key` string passed to `run_notebook_checks('<exercise_key>')`.
- For shared runtime or grading code that has already resolved a notebook location, keep the value as a `Path` when passing it into framework/grader helpers.
- Avoid converting a resolved `Path` back into `str(path)` before calling resolver-backed helpers; path-like strings are intentionally distinct from exercise-key strings in the framework contract.

### 4. Classroom 50 Grading (`tests/test_classroom50_bundle_stage4.py`, `tests/test_classroom50_autograder_docs.py`, `tests/test_runtime_python_version.py`)

- `tests/test_classroom50_bundle_stage4.py` drives the generic builder and grader CLI contract against synthetic fixture exercises, so no Selection-specific branch can satisfy it. It covers bundle contents and path preservation, runtime-copy regeneration on rebuild, generic (non-hardcoded) input, `<exercise_key>::<leaf-nodeid>` result names, one point per passing case, teardown failures scoring nothing, `sys.path` isolation from visible checkout tests, tamper resistance, missing/broken hidden tests, and stale-result removal.
- The same file covers both invocation modes: the no-argument Classroom 50 run (checkout rooted at the working directory, bundle at the grader's own parent, `./result.json` in the checkout, identity from the documented runner environment with its `OWNER`/`USERNAME` and `REVIEW_URL` fallbacks, supported and unsupported assignment types, forced student variant), the local dry run (`--student-root`/`--result` as a pair, `--variant solution`, the documented non-uploadable identity), and the install boundary, which an offline `pip` test double observes so no repository test reaches the network. One real exercise set is built and graded in both variants to confirm the generic cycle end to end.
- `tests/test_classroom50_autograder_docs.py` keeps [classroom50-autograder.md](classroom50-autograder.md) aligned with the generic contract: the scoring rule, the two invocation modes and their environment, the canonical result field names and row-derived totals, and the build, place, and commit deployment steps. It re-derives the Selection pilot counts and titles from canonical collection and `exercise.json`, and sweeps the contract guide, [`AGENTS.md`](../../AGENTS.md), [execution-model.md](execution-model.md), [development.md](development.md), and [project-structure.md](project-structure.md) for withdrawn requirements, superseded result fields, and unresolvable links.
- `tests/test_runtime_python_version.py` asserts every grading-runtime pin (devcontainer images, both `requires-python` floors, in-scope docs, and any workflow `python-version` pins) resolves Python 3.14.

### Notebook self-check readability policy

The notebook-facing `run_notebook_checks('<exercise_key>')` API still returns
`None`. It shows functional results and one readability result for each discovered
physical code cell tagged with an exact `exerciseN` task tag. Task discovery has
no fixed count and does not validate notebook structure. Analysis uses the
saved canonical student or solution notebook selected by
`PYTUTOR_ACTIVE_VARIANT`; the self-check defaults to `student` when unset,
honours an explicit solution selection, and restores the prior environment value.
The implementation source preserves each cell's source and passes it to Ruff
through stdin without executing, rewriting, formatting or caching it. Full cell
selection, subprocess and reporting invariants are maintained in
[execution-model.md](execution-model.md) and the implementation tests.
The analyser retains zero-based physical cell indices internally. Student-facing
rows are labelled `Readability`, without a physical cell number: the Exercise
column identifies the task. Ruff's displayed line and column locations remain
cell-local and one-based.

Cell-discovery predicates are intentionally consumer-local. The functional
fallback accepts string or list-valued tags on every valid cell type and matches
the anchored `exercise\d+` regular expression (Unicode decimal digits included).
Readability accepts code cells only and retains its `startswith("exercise")`
plus `str.isdigit()` predicate, which also accepts digit characters beyond
Unicode decimal digits. Its existing malformed-list-item errors are not converted
into the fallback's skip behaviour. Only the source type guard is shared; notebook
JSON loading and tag validation remain separate because their error contracts
differ.

The student policy uses Ruff **0.14.13** with four-space indentation, a
100-character line limit, preview mode and an explicit selection of exactly
17 codes: `E101`, `E111`, `E117`, `E225`, `E226`, `E227`, `E228`, `E231`,
`E501`, `E741`, `N802`, `N803`, `N806`, `N816`, `W191`, `W291` and `W293`.
The Ruff invocation is isolated from project configuration, disables fixes and
cache, and ignores `noqa` directives. The detailed rule index and examples live
in the single student guide, not duplicated here.

Every analysed cell with valid syntax has a required PASS/FAIL readability row.
Syntax-blocked cells instead show the neutral status `⚪ NOT CHECKED` and the message
`Not checked - make sure your code runs first`. The analyser retains its findings,
but the table suppresses all diagnostics for that blocked cell. NOT CHECKED is
neither a readability pass nor a failure. Other cells are still analysed, and
valid-syntax readability feedback does not depend on functional checks passing.
Normal output contains only the self-check header and task-grouped table: no
functional/readability summaries, overall result, save/guide reminder or teacher-marks
footer. Feedback uses the reporting helper's default 40-character error width in
both normal and tooling-error functional tables. Messages wrap onto as many lines
as needed, without truncation. This is not a total table-width limit or viewport
adaptation: the other columns still size to their contents.
Rendering uppercases only the first feedback character after exercise-prefix
removal, before wrapping. Remaining casing, quoted answers, identifiers and source
result messages are preserved; this does not change readability eligibility.
A missing/broken tool or invalid Ruff output remains an explicit tooling
ERROR: available functional rows are shown first, then the specific error is printed
and re-raised. It is not a student FAIL or a pass. The notebook API does not raise
a grading assertion merely for student failures.

Ruff runs in the native managed Python environment used by Jupyter,
Codespaces and the supplied devcontainer. The checker assumes the pinned tool is
installed; it has no availability probe, auto-install, optional fallback or
disable flag. Browser-only Pyodide is not supported for this check.

The guide source is `template_repo_files/fixing-readability-issues.md` and packaging
copies it to the exported repository root as `fixing-readability-issues.md`;
generated README links use that root-relative location. The self-check no longer
prints a guide path or looks up the guide at runtime. Offline exported-runtime tests
reuse the test runner's pinned Ruff environment and need no fixture installation.
Do not treat guide-file presence or isolated prose/vocabulary checks as proof of
behaviour. Substantive guide checks are appropriate: real-Ruff example tests verify
each example pair, and the guide test verifies that code-index links and rule
anchors match.

This feedback changes the notebook self-check, not teacher marks: functional
`run_exercise_checks()`, exercise-local `CHECKS`, quality Gate I, and the
Classroom 50 hidden-pytest path remain functional-only. Teacher-side inclusion
is deferred because the existing grader already has a separate functional
pytest path; adding readability there would require Ruff installation in the
grader, hidden-test adaptation/enumeration and score-total validation. This is
deferred work, not an actively disabled feature or a new opt-out. Existing
solution notebooks may therefore show failed readability rows even while their
functional checks pass. That known backlog does not invalidate their functional
solutions or block feature acceptance; ordinary functional solution
validation and full-pass teacher grading remain unchanged. Correcting those
notebooks is a separate future pass.

The guide still requires human teacher review before student-template publication;
this documentation and validation work does not itself publish templates.

## Local Validation

This repository has no GitHub Actions workflows and no CI runner: there is no `.github/` tree or workflow configuration. Tests are run locally against the authoring contract.

The canonical source-repository check is:

```bash
uv run pytest --collect-only -q
uv run python scripts/run_pytest_variant.py --variant solution -q
```

`tests/test_runtime_python_version.py` inspects literal workflow `python-version` pins only when a workflow file exists and skips when none is present. With no `.github/workflows/` tree, runtime-pin coverage comes from the devcontainer image pins and both `requires-python` floors.

## Adding New Infrastructure Tests

When adding new scripts or tools:

1. Create a corresponding test file in `tests/` (e.g., `test_myscript.py`).
2. Use standard `pytest` fixtures.
3. Mock filesystem operations/network calls where possible (keep tests fast).
4. Run `ruff check .` to ensure the new tests meet linting standards.
