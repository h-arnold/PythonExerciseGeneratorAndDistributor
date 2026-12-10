"""RefactorScaffold — exercise type scaffold for refactor exercises.

Each part produces a markdown prompt (original code, task, unchanged
expected output) + a tagged code cell containing the original working code
for students to rewrite in place, with the output unchanged. The base class
appends the ``🏁️ Finished? [Check your work](#check-your-work)`` link cell
after each part, as it does for debug exercises.
"""

from __future__ import annotations

from typing import Any

from scripts.exercise_scaffolder.base import ExerciseScaffold, make_meta


class RefactorScaffold(ExerciseScaffold):
    """Scaffold for refactor-type exercises.

    Students receive working code that exhibits one code smell and rewrite
    it in a more ideal manner in the tagged code cell, without changing
    what the program outputs.
    """

    # ── Type-specific cells ──────────────────────────────────────────────────

    @property
    def _cells_per_exercise(self) -> int:
        return 2  # markdown + code

    def _build_exercise_cells(self) -> list[dict[str, Any]]:
        """Return refactor exercise cells: markdown prompt + code cell per part."""
        cells: list[dict[str, Any]] = []
        for i in range(1, self.parts + 1):
            exercise_tag = f"exercise{i}"
            cells.append(
                {
                    "cell_type": "markdown",
                    "metadata": make_meta("markdown"),
                    "source": [
                        f"## Exercise {i}\n",
                        "(Describe the program, show the original working code, "
                        "state the refactor task, and show the unchanged expected "
                        "output here.)\n",
                        "\n",
                        "**Original code:**\n",
                        "```python\n",
                        "(put the original working code here)\n",
                        "```\n",
                        "\n",
                        "**Task:** Refactor the code so it is written in a more "
                        "ideal manner. The output must not change.\n",
                        "\n",
                        "**Expected output (unchanged):**\n",
                        "```\n",
                        "(put the expected output here)\n",
                        "```\n",
                    ],
                }
            )
            cells.append(
                {
                    "cell_type": "code",
                    "metadata": make_meta("python", tags=[exercise_tag]),
                    "execution_count": None,
                    "outputs": [],
                    "source": [
                        f"# Exercise {i} — REFACTOR THIS CODE\n",
                        "# Replace the placeholder below with the original working "
                        "code from the markdown above.\n",
                        "# Run it first to see the output you must preserve, then "
                        "refactor it in place.\n",
                        "\n",
                        "print('TODO: Refactor this code')\n",
                    ],
                }
            )
        return cells

    # ── Test body assertions ─────────────────────────────────────────────────

    def _build_exercise_body_test_lines(self) -> list[str]:
        """Return test assertions for refactor exercise body cells.

        Uses the standard TODO-placeholder guard, as in modify exercises.
        Phase 2 replaces these guards with combined structural (AST) and
        behaviour checks — an output-only check would pass on the untouched
        refactored starter code, which already produces the expected output.
        """
        if self.parts == 1:
            return [
                "def test_exercise1_output() -> None:",
                "    output = _run_and_capture('exercise1')",
                "    # TODO: Add assertions to verify the output is unchanged",
                "    # AND that the required refactor is present (AST checks).",
                "    assert output.strip(), 'Exercise should produce output'",
                "    assert 'TODO' not in output, "
                "'Replace the TODO placeholder with your solution'",
                "    # Example: assert 'expected text' in output",
                "",
            ]

        exercise_tags = ", ".join(f"'exercise{i}'" for i in range(1, self.parts + 1))
        return [
            f"@pytest.mark.parametrize('tag', [{exercise_tags}])",
            "def test_exercise_cells_execute(tag: str) -> None:",
            '    """Verify each tagged cell executes without error."""',
            "    output = _run_and_capture(tag)",
            "    assert output.strip(), f'{tag} should produce output'",
            "    assert 'TODO' not in output, f'Replace the TODO placeholder in {tag}'",
            "",
        ]

    # ── README hook ──────────────────────────────────────────────────────────

    def readme_type_hook(self) -> list[str]:
        return [
            "- Run the original code in each tagged cell first — it already works. "
            "Refactor it in place; the output must not change.",
        ]
