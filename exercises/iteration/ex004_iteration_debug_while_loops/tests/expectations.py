"""Exercise-local expectations for ex004_iteration_debug_while_loops."""

from __future__ import annotations

from typing import Final, TypedDict


class Ex004InputCase(TypedDict):
    """Deterministic input/output case for an interactive exercise."""

    inputs: list[str]
    expected_output: str


EX004_MIN_EXPLANATION_LENGTH: Final[int] = 50
EX004_FINISH_MESSAGE: Final[str] = "Done"
EX004_DOUBLES_START: Final[int] = 0
EX004_PLACEHOLDER_PHRASES: Final[tuple[str, ...]] = (
    "describe what",
    "describe briefly",
    "your explanation",
    "explain here",
    "write your",
    "todo",
    "...",
    "include any error",
)

# Parts without input(): the exact stdout of the corrected program.
EX004_EXPECTED_STATIC_OUTPUTS: Final[dict[int, str]] = {
    1: "1\n2\n3",
    2: "1\n2\n3\nDone",
    3: "1\n2\n3",
    4: "1\n2\n3\n4\n5",
    6: "Total: 10",
    10: "Value: 16\nDoubles: 4",
}

# Parts that call input(): expected_output is the full transcript,
# including the prompt line printed before each input() call. The
# simulated user entries shown in the notebook as [Input: value] are
# not part of the captured output.
EX004_INPUT_CASES: Final[dict[int, Ex004InputCase]] = {
    5: {
        "inputs": ["5", "10", "-1"],
        "expected_output": (
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Total: 15"
        ),
    },
    7: {
        "inputs": ["4", "6", "5"],
        "expected_output": (
            "Enter a number:\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Total: 15"
        ),
    },
    8: {
        "inputs": ["5", "15", "25", "12"],
        "expected_output": (
            "Enter a number:\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Medium numbers: 2"
        ),
    },
    9: {
        "inputs": ["4", "7", "9", "-1"],
        "expected_output": (
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Total: 4"
        ),
    },
}

# Second input cases with different values, so a hard-coded result fails.
# Supplementary data: declares no part on its own.
EX004_ALTERNATE_INPUT_CASES: Final[dict[int, Ex004InputCase]] = {
    5: {
        "inputs": ["3", "6", "-1"],
        "expected_output": (
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Total: 9"
        ),
    },
    7: {
        "inputs": ["2", "8", "9"],
        "expected_output": (
            "Enter a number:\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Total: 19"
        ),
    },
    8: {
        "inputs": ["10", "20", "30", "15"],
        "expected_output": (
            "Enter a number:\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Medium numbers: 3"
        ),
    },
    9: {
        "inputs": ["2", "3", "8", "-1"],
        "expected_output": (
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Total: 10"
        ),
    },
}
