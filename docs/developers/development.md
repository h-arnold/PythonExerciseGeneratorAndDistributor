# Development Guide

This guide is for contributors and maintainers working on the Python Tutor Exercises infrastructure.

> Source of truth: execution and variant contracts are defined in [execution-model.md](execution-model.md). The template CLI follows a canonical-only exercise-local contract with no legacy compatibility paths.
>
> The source repository has completed the exercise-local layout cutover. Treat `--variant` and `PYTUTOR_ACTIVE_VARIANT` as canonical for selection logic, and treat derived packaging outputs as non-authoring surfaces. See [execution-model.md](execution-model.md) for the full contract.

## Development Setup

Follow the [Setup Guide](setup.md) to install dependencies and configure your environment.

After cloning the repository, set up the managed virtual environment and run commands through `uv`:

```bash
uv sync

# Optionally activate the virtualenv for ad-hoc work
source .venv/bin/activate

# Or prefix commands with uv run (preferred)
uv run python -V
```

## Repository Architecture

### Key Design Decisions

1. **Jupyter notebooks for student work**: Familiar, interactive environment for learners
2. **pytest for grading**: Industry-standard automated checks supporting Classroom 50 grading
3. **Tagged cells**: Metadata-based extraction avoids fragile comment parsing
4. **Parallel notebook sets**: Student and solution notebooks tested by the same code
5. **Pure stdlib grading**: No nbformat/nbclient dependency reduces installation friction

### Code Organisation

- `exercises/<construct>/<exercise_key>/`: Canonical authoring home for exercise-specific assets and `exercise.json`
- `exercise_runtime_support/exercise_framework/`: Core grading framework (runtime execution, assertions, reporting)
- `exercise_runtime_support/notebook_grader.py`: Low-level notebook parsing and execution helpers used by the framework
- `scripts/autograder.py`: Generic teacher-side Classroom 50 bundle grader (never shipped in a student template)
- `scripts/build_classroom50_bundle.py`: Builds a teacher-side Classroom 50 grading bundle from a selected exercise-set input
- `scripts/new_exercise.py`: Exercise scaffolding tool
- `scripts/verify_solutions.sh`: Helper to test solutions via `--variant solution`
- `scripts/verify_exercise_quality.py`: Structural and runtime self-checks for one `exercise_key`, or every discovered exercise with `--all`. Gate contract in [exercise-quality-verifier.md](exercise-quality-verifier.md).
- `AGENTS.md`: Repo-wide project instructions, including OpenCode V2 ambient guidance
- `.opencode/agents/exercise-generation.md`: Exercise generation custom agent
- `.opencode/agents/exercise-reviewer.md`: Reviews exercise notebooks (pedagogy, structure, sequencing, docs)
- `.opencode/agents/exercise-test-creator.md`: Creates pytest tests from approved notebooks
- `.opencode/agents/exercise-test-reviewer.md`: Reviews exercise tests (solution passes, student fails)
- `scripts/template_repo_cli/`: Source for the Classroom 50 template repository CLI, which prepares templates hosted on GitHub — invoked via the `repoman` console entry point (alias for `template_repo_cli`).

### Template Packager README Helpers

Status tracker for the README exercise-links feature plan:

- Helper: README exercise-entry formatter in packager (`_readme_entry_from_exercise_key`)
- Decision: extend
- Owning path: scripts/template_repo_cli/core/packager/_readme.py
- Status: Implemented

- Helper: construct display normaliser (snake_case to title-case words)
- Decision: new
- Owning path: scripts/template_repo_cli/core/packager/_readme.py
- Status: Not implemented as a standalone helper (normalisation is currently inlined in `_readme_entry_from_exercise_key`)

- Helper: grouped README list composer (`_render_grouped_readme_sections`)
- Decision: new
- Owning path: scripts/template_repo_cli/core/packager/_readme.py
- Status: Implemented

- Helper: README list composition helpers from Section 2
- Decision: reuse
- Owning path: scripts/template_repo_cli/core/packager/_readme.py
- Status: Implemented (reused via `generate_readme`)

Delivered README semantics:

- Selected exercise keys are rendered in sorted key order.
- Entries are grouped by construct heading with numbered markdown links per section.
- Link text is sourced from metadata `title`, and hrefs target canonical exported student notebooks.
- Metadata/render failures are wrapped as packager `ValueError` exceptions with exercise-key context and chained causes.

The canonical source-repository authoring model is now exercise-local: `exercises/<construct>/<exercise_key>/notebooks/{student,solution}.ipynb` with `exercises/<construct>/<exercise_key>/tests/test_<exercise_key>.py`. Top-level `notebooks/`, `notebooks/solutions/`, and exercise-specific files materialised under the root `tests/` tree are derived compatibility surfaces only when explicitly generated.

Run the helper directly during development:

```bash
./scripts/verify_solutions.sh
```

## Working on the Grading System

### `exercise_runtime_support.exercise_framework`

The grading system now uses the exercise framework, which wraps the low-level notebook grader.

Import the canonical public helper surface from `exercise_runtime_support.exercise_framework`.
The supported runtime and path helpers are re-exported from
`exercise_runtime_support/exercise_framework/__init__.py`; treat compatibility wrappers as
internal shims rather than the primary contributor-facing API.

Core helpers (via `exercise_runtime_support.exercise_framework`):

1. **`resolve_exercise_notebook_path()`**: Resolves an exercise-local notebook from an `exercise_key`, respecting the active variant contract (`--variant` / `PYTUTOR_ACTIVE_VARIANT`)
2. **`resolve_notebook_path()`**: Resolves an explicit notebook location using the same active variant contract
3. **`extract_tagged_code()`**: Parses `.ipynb` JSON and concatenates source from tagged cells
4. **`exec_tagged_code()`**: Extracts and executes code, returning the namespace
5. **`run_cell_and_capture_output()`**: Executes a tagged code cell and returns stdout with trailing `\n` stripped (primary test helper)
6. **`run_cell_with_input()`**: Executes a tagged code cell while supplying mocked `input()` values; returns stdout with trailing `\n` stripped
7. **`get_explanation_cell()`**: Retrieves markdown content for tagged explanation/reflection cells

Exercise-specific expected outputs, prompts, and input data should live in helper modules within
`exercises/<construct>/<exercise_key>/tests/` so each exercise keeps its own canonical support data next to the canonical test file.

**Design principles**:

- Pure stdlib (no external notebook libraries)
- Simple error messages for students
- Fast execution (no unnecessary processing)

**Testing changes**:

```bash
# Always test against the solution notebooks first
uv run python scripts/run_pytest_variant.py --variant solution -q

# Focus on a specific exercise (still targeting solutions)
uv run python scripts/run_pytest_variant.py --variant solution \
    exercises/sequence/ex002_sequence_modify_basics/tests/test_ex002_sequence_modify_basics.py -q

# Only switch to student notebooks when validating the classroom experience
uv run python scripts/run_pytest_variant.py --variant student \
    exercises/sequence/ex002_sequence_modify_basics/tests/test_ex002_sequence_modify_basics.py -q
```

The raw pytest command uses the repository's default solution variant; select
`--variant student` explicitly when checking unfinished student work. Such
failures are expected. Notebook self-checks also report required saved-cell
readability feedback, independently of pytest grading. The policy, supported
runtime, source/export guide mapping, error states and teacher-grading boundary
are documented in [testing-framework.md](testing-framework.md), with execution
and variant details in [execution-model.md](execution-model.md). Existing
reference solutions may have failed readability rows alongside passing functional
checks until a separate correction pass; this does not invalidate functional
solution tests or full-pass teacher-side grading.

### Adding Features to the Grader

When modifying grading logic:

1. **Preserve backwards compatibility**: Existing tests must continue to work
2. **Keep it simple**: Students need to understand error messages
3. **Document behaviour**: Update `docs/developers/testing-framework.md`
4. **Test edge cases**: Invalid JSON, missing tags, malformed cells

### Classroom 50 Grader and Bundle Builder

Teacher-side grading uses two generic sources: `scripts/build_classroom50_bundle.py` assembles a bundle of hidden test copies plus the current `exercise_runtime_support/` source, and the bundle-local `autograder.py` grades a student checkout and writes a `classroom50/result/v1` payload. Templates ship starter code only, so grading sources and hidden tests never appear in a student checkout. The full contract and CLI interfaces are in [classroom50-autograder.md](classroom50-autograder.md).

```bash
# Build a bundle from a JSON exercise set
uv run python scripts/build_classroom50_bundle.py \
    --source-root . \
    --exercise-set path/to/exercise-set.json \
    --runtime-source exercise_runtime_support \
    --output path/to/grading-bundle

# Local dry run against solution notebooks; the pair is required together
uv run python path/to/grading-bundle/autograder.py \
    --student-root path/to/student-checkout \
    --result path/to/result.json \
    --variant solution
```

Rebuild the bundle whenever `exercise_runtime_support/` changes; the bundle-local runtime copy is regenerated from source on every build.

Classroom 50 itself runs the bundle copy with no arguments, from the student checkout, and reads `./result.json` written there; that mode forces the student variant and installs its grading dependencies. Deployment remains a manual teacher step: place the built directory at `<classroom>/autograders/<assignment>/` in the Classroom 50 repository and commit it, leaving the assignment itself on `autograder: "default"`.

## Working on the Exercise Generator

### `new_exercise.py`

The generator scaffolds new exercises with consistent structure.

**Key functions**:

- `_make_notebook_with_parts()`: Creates notebook JSON structure
- `_validate_and_parse_args()`: Validates command-line arguments
- `main()`: Orchestrates file creation

**Testing changes**:

```bash
# From the repository root
uv run scripts/new_exercise.py ex999 "Test" \
    --construct sequence --type modify --slug test_exercise

# Verify created files
ls exercises/sequence/ex999_sequence_modify_test_exercise/
ls exercises/sequence/ex999_sequence_modify_test_exercise/notebooks/
ls exercises/sequence/ex999_sequence_modify_test_exercise/tests/

# Run static verification (fast checks for structure and metadata)
# Use --skip-empty-checks during Phase 1 when student_checker_support.py is empty
uv run scripts/verify_exercise_quality.py ex999_sequence_modify_test_exercise --skip-empty-checks

# Remove the scaffolding when done experimenting
rm -rf exercises/sequence/ex999_sequence_modify_test_exercise
```

`new_exercise.py` writes `exercises/<construct>/<exercise_key>/tests/expectations.py`
with an empty `EX{NNN}_EXPECTED_OUTPUTS` template, and a `student_checker_support.py`
that already loads it. Fill that module in rather than adding a second table: the
recognised naming conventions, the static/interactive split, and the rules for
derived reference outputs are in
[exercise-quality-verifier.md](exercise-quality-verifier.md). An empty expected-output
value is a data error, not a placeholder.

### Extending the Generator

When adding features:

1. **Update argument parsing**: Add new CLI flags if needed
2. **Update template generation**: Modify `_make_notebook_with_parts()` for notebook changes
3. **Update documentation**: Reflect changes in `docs/exercise-agents/exercise-generation-cli.md` (instructions for using the exercise generation CLI tool to scaffold new Python exercises)
4. **Test the generated output**: Ensure notebooks and tests work correctly

## Code Quality Standards

### Linting

All code must pass Ruff checks (run via `uv`):

```bash
uv run ruff check .
```

Auto-fix where possible:

```bash
uv run ruff check --fix .
```

Use Ruff's formatter for Python sources:

```bash
uv run ruff format
```

### Type Hints

Use type hints for function signatures (Python 3.11+ style):

```python
def extract_tagged_code(notebook_path: str | Path, *, tag: str = "student") -> str:
    ...
```

### Docstrings

Public functions must have docstrings:

```python
def exec_tagged_code(notebook_path: str | Path, *, tag: str = "student") -> dict[str, Any]:
    """Execute tagged code cells and return the resulting namespace.

    Args:
        notebook_path: Path to the .ipynb file
        tag: Cell metadata tag to extract and execute (default: "student")

    Returns:
        Dictionary containing the execution namespace

    Raises:
        NotebookGradingError: If extraction or execution fails
    """
```

### Testing

All new features must include tests:

```python
def test_new_feature() -> None:
    # Arrange
    input_data = ...

    # Act
    result = function_under_test(input_data)

    # Assert
    assert result == expected_value
```

## Contributing Exercises

### Exercise Quality Checklist

Before submitting an exercise:

- [ ] Notebook has clear instructions and examples
- [ ] Exercise cells are tagged correctly
- [ ] Tests cover positive cases, edge cases, and invalid inputs
- [ ] Tests pass on solution notebook
- [ ] Tests fail on student notebook (until completed)
- [ ] Solution is pedagogically appropriate (no advanced features)
- [ ] Supporting documentation exists (README.md, OVERVIEW.md)
- [ ] Exercise fits the construct progression

### Pull Request Process

1. **Create a feature branch**: `git checkout -b add-exNNN-topic`
2. **Make focused commits**: One exercise per PR when possible
3. **Write clear commit messages**: "Add ex042: Variables and Types"
4. **Update documentation**: If adding new patterns or features
5. **Request review**: Tag a maintainer for review
6. **Address feedback**: Make requested changes
7. **Squash if needed**: Keep history clean

## Local Validation

This repository has no GitHub Actions workflows and no CI runner: there is no `.github/` tree or workflow configuration. Validate changes locally against the authoring contract.

The canonical source-repository check is a pytest collection pass plus the explicit solution-variant run:

```bash
uv run pytest --collect-only -q
uv run python scripts/run_pytest_variant.py --variant solution -q
```

Run the default solution-variant suite with `uv run pytest -q`, target a single exercise with its canonical exercise-local path, and lint with `uv run ruff check .`. See [testing-framework.md](testing-framework.md) for the full test surface and [classroom50-autograder.md](classroom50-autograder.md) for the teacher-side grading bundle.

## Updating Exercises

When updating existing exercises:

1. **Preserve exercise IDs**: Never change exNNN identifiers
2. **Update both notebooks**: Student and solution
3. **Update tests**: If behaviour changes
4. **Verify**: Run both student and solution tests

## Deprecating Exercises

If an exercise needs to be removed, do not delete it in the same change
without maintainer review: confirm the replacement coverage, remove it from
the relevant construct template, and record the reason in the commit/merge
request. There is no deprecated-exercise directory in the canonical layout.

## OpenCode Integration

### Repository instructions

`AGENTS.md` provides repo-wide context to OpenCode, and
`.opencode/agents/*.md` defines the repository's custom agents. See
[OpenCode V2 Repository Guidance](opencode-v2.md) for agent IDs, invocation,
and the V2 tool contract.

**What to include in `AGENTS.md`**:

- Project structure overview
- Coding standards specific to this repo
- Links to detailed documentation
- Common patterns and conventions

**What NOT to include**:

- Generic best practices
- Content that duplicates custom agent instructions
- Overly verbose explanations

### Exercise Generation Agent

`.opencode/agents/exercise-generation.md` is a custom agent for creating exercises.

**Maintenance**:

- Keep aligned with actual exercise patterns
- Update when pedagogical approach changes
- Test by generating sample exercises

### Classroom 50 deployment

The `.opencode/skills/classroom50-deploy/SKILL.md` skill guides the staged
Classroom 50 deployment (build, place, commit, verify) for a teacher-side
grading bundle. The generic grader and bundle builder contract is in
[classroom50-autograder.md](classroom50-autograder.md).

## Troubleshooting Development Issues

### Tests Pass Locally But Fail Under Solution-Variant Validation

Check:

- Python version matches the repository validation environment
- Dependencies are pinned or have minimum versions
- No reliance on local files or environment variables
- Tests are deterministic (no randomness or time-based behaviour)

### Notebook Won't Load in Jupyter

Validate JSON:

```bash
python -c "import json; json.load(open('exercises/sequence/ex004_sequence_debug_syntax/notebooks/student.ipynb'))"
```

If invalid, fix manually or regenerate with the scaffolder.

### Generator Creates Wrong File Paths

Check:

- Running from repository root
- Exercise ID format is correct (exNNN)
- Slug is valid snake_case

## Getting Help

- **Documentation**: Start with `docs/` folder
- **Issues**: Check GitHub issues for similar problems
- **Discussions**: Use GitHub Discussions for questions
- **Code**: Read the source - it's kept simple deliberately

## Making Documentation Changes

When updating documentation:

1. **Be concise**: No generic waffle, only repo-specific content
2. **Be accurate**: Documentation must reflect actual codebase
3. **Use examples**: Show, don't just tell
4. **Cross-reference**: Link between related docs
5. **Test instructions**: Verify commands actually work

Documentation structure:

- `docs/developers/project-structure.md`: Repository organisation
- `docs/developers/testing-framework.md`: How grading works
- `docs/exercise-agents/exercise-generation-cli.md`: Instructions for using the exercise generation CLI tool to scaffold new Python exercises
- `docs/exercise-agents/wjec-command-words.md`: Command-word wording, prompt/input convention, and per-type application rules for new exercises
- `docs/developers/setup.md`: Installation and configuration
- `docs/developers/development.md`: This file - contributor guide
