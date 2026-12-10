"""Exercise-local expectations for ex002_iteration_debug_for_loops."""

from __future__ import annotations

from typing import Final, TypedDict


class Ex002InputCase(TypedDict):
    """Deterministic input/output case for an interactive exercise."""

    inputs: list[str]
    expected_output: str


EX002_MIN_EXPLANATION_LENGTH: Final[int] = 50
EX002_PLACEHOLDER_PHRASES: Final[tuple[str, ...]] = (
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
EX002_EXPECTED_STATIC_OUTPUTS: Final[dict[int, str]] = {
    1: "Ready\nReady\nReady",
    2: "1\n2\n3",
    3: "1\n2\n3\n4\n5",
    4: "5\n4\n3\n2\n1",
    5: "Lap 1\nLap 2\nLap 3",
    6: "Total: 10",
    8: "1\n3\n5\n7\n9\n11\n13\n15",
    10: "*\n**\n***\n****",
}

# Parts 7 and 9 call input(); expected_output is the full transcript,
# including the prompt line printed before each input() call. The
# simulated user entries shown in the notebook as [Input: value] are
# not part of the captured output.
EX002_INPUT_CASES: Final[dict[int, Ex002InputCase]] = {
    7: {
        "inputs": ["3", "4", "6", "5"],
        "expected_output": (
            "How many numbers?\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Total: 15"
        ),
    },
    9: {
        "inputs": ["10", "20", "30", "40"],
        "expected_output": (
            "Enter a reading:\n"
            "Enter a reading:\n"
            "Enter a reading:\n"
            "Enter a reading:\n"
            "Mean: 25.0"
        ),
    },
}

# Second input cases with different values, so a hard-coded total or
# mean fails. Supplementary data: declares no part on its own.
EX002_ALTERNATE_INPUT_CASES: Final[dict[int, Ex002InputCase]] = {
    7: {
        "inputs": ["2", "7", "9"],
        "expected_output": (
            "How many numbers?\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Total: 16"
        ),
    },
    9: {
        "inputs": ["5", "5", "10", "20"],
        "expected_output": (
            "Enter a reading:\n"
            "Enter a reading:\n"
            "Enter a reading:\n"
            "Enter a reading:\n"
            "Mean: 10.0"
        ),
    },
}
