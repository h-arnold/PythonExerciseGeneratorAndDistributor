from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any, Protocol, TypeGuard

import pytest

import scripts.new_exercise as ne
from scripts.exercise_scaffolder import (
    DebugScaffold,
    MakeScaffold,
    ModifyScaffold,
)

_MIN_SELF_CHECK_CELLS = 2

NotebookCell = dict[str, Any]
Notebook = dict[str, Any]


class _CheckExerciseNotExists(Protocol):
    def __call__(
        self,
        construct: str,
        exercise_type: str,
        exercise_key: str,
    ) -> None: ...


class _ValidateAndParseArgs(Protocol):
    def __call__(self) -> object: ...


# These private helpers are part of the scaffold contract under test, but they remain
# module-private in production code, so the focused tests bind them explicitly here.
_CHECK_EXERCISE_NOT_EXISTS: _CheckExerciseNotExists = getattr(ne, "_check_exercise_not_exists")  # noqa: B009
_VALIDATE_AND_PARSE_ARGS: _ValidateAndParseArgs = getattr(ne, "_validate_and_parse_args")  # noqa: B009


def _is_notebook_cell(value: object) -> TypeGuard[NotebookCell]:
    return isinstance(value, dict)


def _is_object_list(value: object) -> TypeGuard[list[object]]:
    return isinstance(value, list)


def _is_notebook_cells(value: object) -> TypeGuard[list[NotebookCell]]:
    return _is_object_list(value) and all(_is_notebook_cell(item) for item in value)


def _is_string_list(value: object) -> TypeGuard[list[str]]:
    return _is_object_list(value) and all(isinstance(item, str) for item in value)


def _require_cells(notebook: Notebook) -> list[NotebookCell]:
    cells = notebook.get("cells")
    assert _is_notebook_cells(cells), "Notebook cells must be a list of dictionaries"
    return cells


def _string_tags(metadata: dict[str, Any] | None) -> list[str]:
    tags = metadata.get("tags") if metadata else None
    if not _is_string_list(tags):
        return []
    return tags


def _ensure_source_lines(cell: NotebookCell) -> list[str]:
    source = cell.get("source")
    assert _is_string_list(source), "Notebook cell source must be a list[str]"
    return source


def _find_tags(cells: Sequence[NotebookCell], tag: str) -> NotebookCell | None:
    for cell in cells:
        if tag in _string_tags(cell.get("metadata")):
            return cell
    return None


def test_make_notebook_debug_structure() -> None:
    scaffold = DebugScaffold(
        title="Title Debug",
        exercise_key="ex000_sequence_debug_example",
        parts=2,
        test_target="exercises/sequence/ex000/tests/test_ex000.py",
        exercise_id=0,
    )
    notebook = scaffold.build_notebook("student", exercise_type="debug")
    cells = _require_cells(notebook)

    for i in range(1, 3):
        exercise_tag = f"exercise{i}"
        explanation_tag = f"explanation{i}"

        code_cell = _find_tags(cells, exercise_tag)
        assert code_cell is not None, f"Missing code cell tagged {exercise_tag}"
        assert code_cell["cell_type"] == "code"

        explanation_cell = _find_tags(cells, explanation_tag)
        assert explanation_cell is not None, f"Missing explanation cell tagged {explanation_tag}"
        assert explanation_cell["cell_type"] == "markdown"

        # In the new 5-cell structure, the expected-output markdown precedes the
        # read-only buggy code cell, which precedes the explanation cell, which
        # precedes the "Debug this code" header, which precedes the editable code.
        # Find the expected-output cell by looking backwards from the explanation cell.
        expl_index = cells.index(explanation_cell)
        _min_expl_offset = 2
        assert expl_index >= _min_expl_offset, "Explanation cell must appear after at least 2 cells"
        # The expected-output markdown is 2 cells before the explanation cell
        # (md → readonly → explanation)
        expected_output_cell = cells[expl_index - _min_expl_offset]
        assert expected_output_cell["cell_type"] == "markdown"
        assert "Expected output" in "".join(_ensure_source_lines(expected_output_cell))


def test_make_notebook_make_structure_matches_standard_non_debug_scaffold() -> None:
    scaffold = MakeScaffold(
        title="Title Make",
        exercise_key="ex000_sequence_make_example",
        parts=2,
        test_target="exercises/sequence/ex000/tests/test_ex000.py",
        exercise_id=0,
    )
    notebook = scaffold.build_notebook("student", exercise_type="make")
    cells = _require_cells(notebook)

    for i in range(1, 3):
        exercise_tag = f"exercise{i}"
        code_cell = _find_tags(cells, exercise_tag)
        assert code_cell is not None, f"Missing code cell tagged {exercise_tag}"
        assert code_cell["cell_type"] == "code"

        code_source = "".join(_ensure_source_lines(code_cell))
        assert (
            "# The tests will execute the code in this cell and verify the output." in code_source
        )
        assert "print('TODO: Write your solution here')" in code_source
        assert "def solve(" not in code_source

        cell_index = cells.index(code_cell)
        assert cell_index > 0
        prompt_cell = cells[cell_index - 1]
        assert prompt_cell["cell_type"] == "markdown"

        prompt_source = "".join(_ensure_source_lines(prompt_cell))
        assert f"## Exercise {i}" in prompt_source
        assert "(Write the prompt here.)" in prompt_source


def test_build_readme_lines_uses_canonical_exercise_local_test_target() -> None:
    exercise_key = "ex010_sequence_debug_syntax"
    test_target = f"exercises/sequence/{exercise_key}/tests/test_{exercise_key}.py"

    scaffold = DebugScaffold(
        title="Debug Example",
        exercise_key=exercise_key,
        parts=1,
        test_target=test_target,
        exercise_id=10,
    )
    readme_lines = scaffold.build_readme_lines("2026-01-01")

    readme = "\n".join(readme_lines)
    assert "uv run pytest" not in readme
    assert "Run ``pytest -q`` until all tests pass." not in readme


def test_make_notebook_instructions_use_canonical_exercise_local_test_target() -> None:
    test_target = (
        "exercises/sequence/ex010_sequence_debug_syntax/tests/test_ex010_sequence_debug_syntax.py"
    )
    scaffold = DebugScaffold(
        title="Title Debug",
        exercise_key="ex010_sequence_debug_syntax",
        parts=1,
        test_target=test_target,
        exercise_id=10,
    )
    notebook = scaffold.build_notebook("student", exercise_type="debug")
    cells = _require_cells(notebook)
    intro_source = "".join(_ensure_source_lines(cells[0]))
    assert "running the self checker" in intro_source
    assert "check-your-work" in intro_source
    assert "- Run ``pytest -q``\n" not in intro_source


def test_build_make_test_lines_use_output_capture_helpers() -> None:
    scaffold = MakeScaffold(
        title="Make Example",
        exercise_key="ex000_sequence_make_example",
        parts=2,
        test_target="exercises/sequence/ex000/tests/test_ex000.py",
        exercise_id=0,
    )
    test_text = "\n".join(scaffold.build_test_lines())

    assert "from exercise_runtime_support.exercise_framework import (" in test_text
    assert "import pytest" in test_text
    assert "    RuntimeCache," in test_text
    assert "    resolve_exercise_notebook_path," in test_text
    assert "    run_cell_and_capture_output," in test_text
    assert "_NOTEBOOK_PATH = resolve_exercise_notebook_path(_EXERCISE_KEY)" in test_text
    assert "_CACHE = RuntimeCache()" in test_text
    assert "run_cell_and_capture_output(_NOTEBOOK_PATH, tag=tag, cache=_CACHE)" in test_text
    assert "@pytest.mark.parametrize('tag', ['exercise1', 'exercise2'])" in test_text
    assert "assert output.strip(), f'{tag} should produce output'" in test_text
    assert "assert 'TODO' not in output, f'Replace the TODO placeholder in {tag}'" in test_text
    assert "exec_tagged_code" not in test_text
    assert "def _solve(" not in test_text
    assert "get_explanation_cell" not in test_text


def _run_main(  # noqa: PLR0913
    exercise_id: str,
    title: str,
    construct: str,
    exercise_type: str,
    *,
    slug: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    parts: int = 1,
) -> str:
    """Run new_exercise.main() with given args and return the exercise_key."""
    monkeypatch.setattr(ne, "ROOT", tmp_path)
    argv = [
        "scripts/new_exercise.py",
        exercise_id,
        title,
        "--construct",
        construct,
        "--type",
        exercise_type,
        "--slug",
        slug,
    ]
    if parts > 1:
        argv.extend(["--parts", str(parts)])
    monkeypatch.setattr(sys, "argv", argv)
    assert ne.main() == 0
    return f"{exercise_id}_{construct}_{exercise_type}_{slug}"


def _assert_variant_notebooks(
    exercise_dir: Path,
    exercise_key: str,
) -> None:
    """Verify student and solution notebooks have correct variant overrides."""
    student_notebook = json.loads(
        (exercise_dir / "notebooks" / "student.ipynb").read_text(encoding="utf-8")
    )
    solution_notebook = json.loads(
        (exercise_dir / "notebooks" / "solution.ipynb").read_text(encoding="utf-8")
    )

    student_helper = "".join(_ensure_source_lines(_require_cells(student_notebook)[-1]))
    assert "import os" not in student_helper
    assert "PYTUTOR_ACTIVE_VARIANT" not in student_helper

    solution_helper = "".join(_ensure_source_lines(_require_cells(solution_notebook)[-1]))
    assert "import os" in solution_helper
    assert 'os.environ["PYTUTOR_ACTIVE_VARIANT"]' in solution_helper
    assert '"solution"' in solution_helper

    assert student_notebook != solution_notebook


def _assert_supporting_files(exercise_dir: Path, exercise_key: str, exercise_id: int) -> None:
    """Verify expectations.py and student_checker_support.py exist and are valid."""
    expectations_path = exercise_dir / "tests" / "expectations.py"
    checker_path = exercise_dir / "tests" / "student_checker_support.py"
    assert expectations_path.exists()
    assert checker_path.exists()

    expectations = expectations_path.read_text(encoding="utf-8")
    assert exercise_key in expectations
    assert f"EX{exercise_id:03d}_EXPECTED_OUTPUTS" in expectations
    assert "Final[dict[int, str]]" in expectations

    checker = checker_path.read_text(encoding="utf-8")
    assert exercise_key in checker
    assert f"EX{exercise_id:03d}_EXPECTED_OUTPUTS" in checker
    assert "ExerciseCheckDefinition" in checker


def test_main_creates_canonical_debug_scaffold(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    exercise_key = _run_main(
        "ex010",
        "Debug Example",
        "sequence",
        "debug",
        slug="syntax",
        tmp_path=tmp_path,
        monkeypatch=monkeypatch,
    )
    exercise_dir = tmp_path / "exercises" / "sequence" / exercise_key
    student_notebook_path = exercise_dir / "notebooks" / "student.ipynb"
    solution_notebook_path = exercise_dir / "notebooks" / "solution.ipynb"
    test_path = exercise_dir / "tests" / f"test_{exercise_key}.py"

    assert exercise_dir.exists()
    assert student_notebook_path.exists()
    assert solution_notebook_path.exists()
    assert test_path.exists()

    assert not (tmp_path / "notebooks" / f"{exercise_key}.ipynb").exists()
    assert not (tmp_path / "tests" / f"test_{exercise_key}.py").exists()

    exercise_metadata = json.loads((exercise_dir / "exercise.json").read_text(encoding="utf-8"))
    assert exercise_metadata == {
        "schema_version": 1,
        "exercise_key": exercise_key,
        "exercise_id": 10,
        "slug": exercise_key,
        "title": "Debug Example",
        "construct": "sequence",
        "exercise_type": "debug",
        "parts": 1,
    }

    student_notebook = json.loads(student_notebook_path.read_text(encoding="utf-8"))
    cells = _require_cells(student_notebook)
    tags: list[str] = []
    for cell in cells:
        tags.extend(_string_tags(cell.get("metadata")))
    assert "exercise1" in tags
    assert "explanation1" in tags

    helper_source = "".join(_ensure_source_lines(cells[-1]))
    assert "import os" not in helper_source
    assert "PYTUTOR_ACTIVE_VARIANT" not in helper_source
    assert f"run_notebook_checks('{exercise_key}')" in helper_source

    readme = (exercise_dir / "README.md").read_text(encoding="utf-8")
    assert "- Open ``notebooks/student.ipynb`` in this exercise folder." in readme
    assert "explanation1" in readme or "explanationN" in readme
    assert "uv run pytest" not in readme

    test_text = test_path.read_text(encoding="utf-8")
    assert f"_EXERCISE_KEY = '{exercise_key}'" in test_text
    assert "_NOTEBOOK_PATH = resolve_exercise_notebook_path(_EXERCISE_KEY)" in test_text
    assert "_CACHE = RuntimeCache()" in test_text
    assert "run_cell_and_capture_output(_NOTEBOOK_PATH, tag=tag, cache=_CACHE)" in test_text
    assert "get_explanation_cell(_NOTEBOOK_PATH, tag='explanation1')" in test_text
    assert "assert is_valid_explanation(" in test_text
    assert "min_length=_MIN_EXPLANATION_LENGTH" in test_text
    assert "placeholder_phrases=_PLACEHOLDER_PHRASES" in test_text
    assert "import pytest" not in test_text

    _assert_variant_notebooks(exercise_dir, exercise_key)
    _assert_supporting_files(exercise_dir, exercise_key, 10)


def test_main_creates_debug_scaffold_variant_in_supporting_files(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Variant notebooks and supporting files written alongside the main scaffold."""
    exercise_key = _run_main(
        "ex010",
        "Debug Example",
        "sequence",
        "debug",
        slug="syntax",
        tmp_path=tmp_path,
        monkeypatch=monkeypatch,
    )
    exercise_dir = tmp_path / "exercises" / "sequence" / exercise_key
    _assert_variant_notebooks(exercise_dir, exercise_key)
    _assert_supporting_files(exercise_dir, exercise_key, 10)


def test_main_creates_canonical_make_scaffold(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(ne, "ROOT", tmp_path)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "scripts/new_exercise.py",
            "ex012",
            "Make Example",
            "--construct",
            "sequence",
            "--type",
            "make",
            "--slug",
            "function_contract",
        ],
    )

    result = ne.main()
    assert result == 0

    exercise_key = "ex012_sequence_make_function_contract"
    exercise_dir = tmp_path / "exercises" / "sequence" / exercise_key
    student_notebook_path = exercise_dir / "notebooks" / "student.ipynb"
    solution_notebook_path = exercise_dir / "notebooks" / "solution.ipynb"
    test_path = exercise_dir / "tests" / f"test_{exercise_key}.py"
    expectations_path = exercise_dir / "tests" / "expectations.py"
    checker_support_path = exercise_dir / "tests" / "student_checker_support.py"

    student_notebook = json.loads(student_notebook_path.read_text(encoding="utf-8"))
    cells = _require_cells(student_notebook)
    exercise_cell = _find_tags(cells, "exercise1")
    assert exercise_cell is not None

    notebook_source = "".join(_ensure_source_lines(exercise_cell))
    assert (
        "# The tests will execute the code in this cell and verify the output." in notebook_source
    )
    assert "print('TODO: Write your solution here')" in notebook_source
    assert "def solve(" not in notebook_source

    prompt_cell = cells[cells.index(exercise_cell) - 1]
    assert prompt_cell["cell_type"] == "markdown"
    prompt_source = "".join(_ensure_source_lines(prompt_cell))
    assert "## Exercise 1" in prompt_source
    assert "(Write the prompt here.)" in prompt_source

    test_text = test_path.read_text(encoding="utf-8")
    assert f"_EXERCISE_KEY = '{exercise_key}'" in test_text
    assert "_CACHE = RuntimeCache()" in test_text
    assert "run_cell_and_capture_output(_NOTEBOOK_PATH, tag=tag, cache=_CACHE)" in test_text
    assert "def test_exercise1_output() -> None:" in test_text
    assert "assert output.strip(), 'Exercise should produce output'" in test_text
    assert (
        "assert 'TODO' not in output, 'Replace the TODO placeholder with your solution'"
        in test_text
    )
    assert "import pytest" not in test_text
    assert "exec_tagged_code" not in test_text

    # Verify student variant
    student_helper_source = "".join(_ensure_source_lines(cells[-1]))
    assert "import os" not in student_helper_source
    assert "PYTUTOR_ACTIVE_VARIANT" not in student_helper_source

    # Verify solution variant
    solution_notebook = json.loads(solution_notebook_path.read_text(encoding="utf-8"))
    solution_cells = _require_cells(solution_notebook)
    solution_helper_source = "".join(_ensure_source_lines(solution_cells[-1]))
    assert 'PYTUTOR_ACTIVE_VARIANT"] = "solution"' in solution_helper_source

    # Verify supporting files exist
    assert expectations_path.exists(), "expectations.py should exist"
    assert checker_support_path.exists(), "student_checker_support.py should exist"


def test_main_creates_canonical_refactor_scaffold(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    exercise_key = _run_main(
        "ex099",
        "Refactor Example",
        "subroutines",
        "refactor",
        slug="extract_function",
        tmp_path=tmp_path,
        monkeypatch=monkeypatch,
    )
    exercise_dir = tmp_path / "exercises" / "subroutines" / exercise_key
    student_notebook_path = exercise_dir / "notebooks" / "student.ipynb"
    test_path = exercise_dir / "tests" / f"test_{exercise_key}.py"

    assert exercise_dir.exists()
    assert student_notebook_path.exists()
    assert (exercise_dir / "notebooks" / "solution.ipynb").exists()
    assert test_path.exists()

    exercise_metadata = json.loads((exercise_dir / "exercise.json").read_text(encoding="utf-8"))
    assert exercise_metadata == {
        "schema_version": 1,
        "exercise_key": exercise_key,
        "exercise_id": 99,
        "slug": exercise_key,
        "title": "Refactor Example",
        "construct": "subroutines",
        "exercise_type": "refactor",
        "parts": 1,
    }

    student_notebook = json.loads(student_notebook_path.read_text(encoding="utf-8"))
    cells = _require_cells(student_notebook)
    tags: list[str] = []
    for cell in cells:
        tags.extend(_string_tags(cell.get("metadata")))
    assert "exercise1" in tags
    # Reflection cells belong to debug exercises, not refactor.
    assert "explanation1" not in tags

    exercise_cell = _find_tags(cells, "exercise1")
    assert exercise_cell is not None
    exercise_source = "".join(_ensure_source_lines(exercise_cell))
    assert "# Exercise 1 — REFACTOR THIS CODE" in exercise_source
    assert "print('TODO: Refactor this code')" in exercise_source
    assert "def solve(" not in exercise_source

    prompt_cell = cells[cells.index(exercise_cell) - 1]
    assert prompt_cell["cell_type"] == "markdown"
    prompt_source = "".join(_ensure_source_lines(prompt_cell))
    assert "## Exercise 1" in prompt_source
    assert "**Original code:**" in prompt_source
    assert "**Expected output (unchanged):**" in prompt_source

    test_text = test_path.read_text(encoding="utf-8")
    assert f"_EXERCISE_KEY = '{exercise_key}'" in test_text
    assert "_NOTEBOOK_PATH = resolve_exercise_notebook_path(_EXERCISE_KEY)" in test_text
    assert "_CACHE = RuntimeCache()" in test_text
    assert "run_cell_and_capture_output(_NOTEBOOK_PATH, tag=tag, cache=_CACHE)" in test_text
    assert "assert 'TODO' not in output, 'Replace the TODO placeholder with your solution'" in (
        test_text
    )
    assert "get_explanation_cell" not in test_text
    assert "import pytest" not in test_text

    readme = (exercise_dir / "README.md").read_text(encoding="utf-8")
    assert "output must not change" in readme

    _assert_variant_notebooks(exercise_dir, exercise_key)
    _assert_supporting_files(exercise_dir, exercise_key, 99)


def test_main_creates_multi_part_debug_scaffold_with_helper_based_explanation_checks(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(ne, "ROOT", tmp_path)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "scripts/new_exercise.py",
            "ex011",
            "Debug Example",
            "--construct",
            "sequence",
            "--type",
            "debug",
            "--slug",
            "logic",
            "--parts",
            "3",
        ],
    )

    result = ne.main()
    assert result == 0

    exercise_key = "ex011_sequence_debug_logic"
    exercise_dir = tmp_path / "exercises" / "sequence" / exercise_key
    student_notebook_path = exercise_dir / "notebooks" / "student.ipynb"
    solution_notebook_path = exercise_dir / "notebooks" / "solution.ipynb"
    test_path = (
        tmp_path / "exercises" / "sequence" / exercise_key / "tests" / f"test_{exercise_key}.py"
    )
    expectations_path = exercise_dir / "tests" / "expectations.py"
    checker_support_path = exercise_dir / "tests" / "student_checker_support.py"

    test_text = test_path.read_text(encoding="utf-8")

    assert "EXPLANATION_TAGS = [f'explanation{i}' for i in range(1, 3 + 1)]" in test_text
    assert "@pytest.mark.parametrize('tag', EXPLANATION_TAGS)" in test_text
    assert "explanation = get_explanation_cell(_NOTEBOOK_PATH, tag=tag)" in test_text
    assert "assert is_valid_explanation(" in test_text
    assert "import pytest" in test_text
    assert "len(explanation.strip()) > 10" not in test_text

    # Verify student variant
    student_notebook = json.loads(student_notebook_path.read_text(encoding="utf-8"))
    student_cells = _require_cells(student_notebook)
    student_helper_source = "".join(_ensure_source_lines(student_cells[-1]))
    assert "import os" not in student_helper_source
    assert "PYTUTOR_ACTIVE_VARIANT" not in student_helper_source

    # Verify solution variant
    solution_notebook = json.loads(solution_notebook_path.read_text(encoding="utf-8"))
    solution_cells = _require_cells(solution_notebook)
    solution_helper_source = "".join(_ensure_source_lines(solution_cells[-1]))
    assert "import os" in solution_helper_source
    assert 'os.environ["PYTUTOR_ACTIVE_VARIANT"]' in solution_helper_source
    assert '"solution"' in solution_helper_source

    # Verify supporting files exist
    assert expectations_path.exists(), "expectations.py should exist"
    assert checker_support_path.exists(), "student_checker_support.py should exist"


def test_check_exercise_not_exists_rejects_legacy_construct_type_layout(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(ne, "ROOT", tmp_path)
    exercise_key = "ex010_sequence_debug_syntax"
    legacy_dir = tmp_path / "exercises" / "sequence" / "debug" / exercise_key
    legacy_dir.mkdir(parents=True)

    with pytest.raises(SystemExit, match=exercise_key):
        _CHECK_EXERCISE_NOT_EXISTS("sequence", "debug", exercise_key)


def test_cli_requires_explicit_construct_and_type(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        sys,
        "argv",
        ["scripts/new_exercise.py", "ex010", "Missing Options"],
    )

    with pytest.raises(SystemExit):
        _VALIDATE_AND_PARSE_ARGS()


def test_validate_and_parse_args_accepts_canonical_construct(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "scripts/new_exercise.py",
            "ex010",
            "Data Types Example",
            "--construct",
            "data_types",
            "--type",
            "modify",
        ],
    )

    args = _VALIDATE_AND_PARSE_ARGS()

    assert isinstance(args, argparse.Namespace)
    assert args.construct == "data_types"


def test_validate_and_parse_args_rejects_unknown_construct(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "scripts/new_exercise.py",
            "ex010",
            "Unknown Construct",
            "--construct",
            "made_up_construct",
            "--type",
            "modify",
        ],
    )

    with pytest.raises(
        SystemExit,
        match=r"Unknown construct: made_up_construct\. Use one of:",
    ):
        _VALIDATE_AND_PARSE_ARGS()


def test_standard_template_only_grades_exercise_tags_and_selfcheck_untagged() -> None:
    scaffold = ModifyScaffold(
        title="Title Standard",
        exercise_key="ex000_sequence_modify_example",
        parts=3,
        test_target="exercises/sequence/ex000/tests/test_ex000.py",
        exercise_id=0,
    )
    notebook = scaffold.build_notebook("student", exercise_type="modify")
    cells = _require_cells(notebook)

    exercise_tags: set[str] = set()
    for cell in cells:
        if cell.get("cell_type") != "code":
            continue
        for tag in _string_tags(cell.get("metadata")):
            if re.fullmatch(r"^exercise\d+$", tag):
                exercise_tags.add(tag)

    assert exercise_tags == {"exercise1", "exercise2", "exercise3"}

    assert len(cells) >= _MIN_SELF_CHECK_CELLS
    self_check_cell = cells[-3]
    assert self_check_cell["cell_type"] == "code"
    metadata = self_check_cell.get("metadata")
    assert not _string_tags(metadata), "Self-check cell should not be tagged"
    assert any("Self-check" in line for line in _ensure_source_lines(self_check_cell))

    check_answers_cell = cells[-1]
    assert check_answers_cell["cell_type"] == "code"
    metadata = check_answers_cell.get("metadata")
    assert not _string_tags(metadata), "Check-your-answers cell should remain untagged"
    joined_source = "".join(_ensure_source_lines(check_answers_cell))
    assert (
        "from exercise_runtime_support.student_checker import run_notebook_checks" in joined_source
    )
    assert "Pass the canonical exercise_key here" not in joined_source
    assert "run_notebook_checks('ex000_sequence_modify_example')" in joined_source
