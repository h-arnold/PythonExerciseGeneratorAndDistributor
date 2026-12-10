"""Tests for RefactorScaffold (scripts/exercise_scaffolder/refactor.py)."""

from __future__ import annotations

from scripts.exercise_scaffolder.refactor import RefactorScaffold
from tests._scaffold_test_helpers import source_text

_CELLS_FOR_3_PARTS = 13
_CELLS_FOR_2_PARTS = 10
_CELLS_FOR_1_PART = 7


class TestCellStructure:
    """RefactorScaffold produces header + (markdown + code) per part + scratch + check-answers."""

    def test_cell_count_for_parts_3(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 3, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        # header + (markdown + code) * 3 + check prompt * 3 + scratch + heading + check-answers
        assert len(cells) == _CELLS_FOR_3_PARTS

    def test_cell_count_for_parts_2(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 2, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        assert len(cells) == _CELLS_FOR_2_PARTS

    def test_cell_count_for_parts_1(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 1, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        assert len(cells) == _CELLS_FOR_1_PART

    def test_first_cell_is_header_markdown(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 1, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        assert cells[0]["cell_type"] == "markdown"

    def test_header_instructions_describe_refactoring(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 1, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        header = source_text(cells[0])
        assert "already works" in header
        assert "must not change" in header

    def test_last_four_cells_are_scratch_prompt_heading_and_check(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 2, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        assert "Self-check scratch cell" in source_text(cells[-3])
        assert cells[-2]["cell_type"] == "markdown"  # heading
        assert "run_notebook_checks(" in source_text(cells[-1])


class TestRefactorMarkers:
    """Exercise cells must carry the REFACTOR THIS CODE marker and correct tags."""

    def test_source_contains_refactor_marker(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 1, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        code_cell = cells[2]  # header @0, markdown1@1, code1@2
        assert "# Exercise 1 — REFACTOR THIS CODE" in source_text(code_cell)
        assert "print('TODO: Refactor this code')" in source_text(code_cell)

    def test_multiple_parts_all_contain_refactor_marker(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 2, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        for i in [2, 5]:
            assert "REFACTOR THIS CODE" in source_text(cells[i])

    def test_code_cells_tagged_correctly(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 2, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        assert cells[2]["metadata"].get("tags") == ["exercise1"]
        assert cells[5]["metadata"].get("tags") == ["exercise2"]

    def test_no_explanation_cells(self) -> None:
        """Refactor notebooks have no explanationN reflection cells (debug-only)."""
        scaffold = RefactorScaffold("Title", "ex001", 2, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        for cell in cells:
            tags = cell.get("metadata", {}).get("tags", [])
            assert not any(tag.startswith("explanation") for tag in tags)

    def test_no_solve_function(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 1, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        assert "def solve(" not in source_text(cells[2])


class TestCheckWorkLinkAfterEachExercise:
    """Each exercise must end with the 🏁️ check-your-work link cell (as in debug)."""

    def test_check_link_follows_each_code_cell(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 3, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        # Per part: markdown, code (exerciseN), check-link prompt.
        for code_index in [2, 5, 8]:
            link_cell = cells[code_index + 1]
            assert link_cell["cell_type"] == "markdown"
            assert "[Check your work](#check-your-work)" in source_text(link_cell)
            assert "Finished?" in source_text(link_cell)

    def test_link_cell_has_no_tags(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 1, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        assert not cells[3]["metadata"].get("tags")


class TestMarkdownSections:
    """Markdown cells must show original code, task, and unchanged expected output."""

    def test_contains_required_sections(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 1, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        md_cell = cells[1]
        text = source_text(md_cell)
        assert "**Original code:**" in text
        assert "**Task:**" in text
        assert "output must not change" in text
        assert "**Expected output (unchanged):**" in text

    def test_all_parts_have_required_sections(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 2, "tests/test_ex001.py", exercise_id=1)
        cells = scaffold.build_notebook("student", exercise_type="refactor")["cells"]
        for i in [1, 4]:  # markdown cells for parts 1 and 2
            text = source_text(cells[i])
            assert "**Original code:**" in text
            assert "**Expected output (unchanged):**" in text


class TestTodoGuardInTestLines:
    """build_test_lines() must use the modify-style TODO guard."""

    def test_single_part_has_todo_guard(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 1, "tests/test_ex001.py", exercise_id=1)
        text = "\n".join(scaffold.build_test_lines())
        assert "assert 'TODO' not in output" in text
        assert "get_explanation_cell" not in text

    def test_multi_part_has_todo_guard(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 3, "tests/test_ex001.py", exercise_id=1)
        text = "\n".join(scaffold.build_test_lines())
        assert "@pytest.mark.parametrize('tag', ['exercise1', 'exercise2', 'exercise3'])" in text
        assert "Replace the TODO placeholder in {tag}" in text


class TestReadmeHook:
    """RefactorScaffold.readme_type_hook() returns a line about preserving output."""

    def test_readme_hook_returns_non_empty_list(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 1, "tests/test_ex001.py", exercise_id=1)
        lines = scaffold.readme_type_hook()
        assert isinstance(lines, list)
        assert len(lines) > 0

    def test_readme_hook_mentions_output_unchanged(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 1, "tests/test_ex001.py", exercise_id=1)
        lines = scaffold.readme_type_hook()
        text = "\n".join(lines)
        assert "output must not change" in text

    def test_readme_hook_included_in_build_readme_lines(self) -> None:
        scaffold = RefactorScaffold("Title", "ex001", 1, "tests/test_ex001.py", exercise_id=1)
        lines = scaffold.build_readme_lines("2026-06-05")
        text = "\n".join(lines)
        assert "output must not change" in text
