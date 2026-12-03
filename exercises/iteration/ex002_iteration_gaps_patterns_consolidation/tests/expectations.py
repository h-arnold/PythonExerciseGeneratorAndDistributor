"""Exercise-local expectations for ex002_iteration_gaps_patterns_consolidation."""
from __future__ import annotations

from typing import Final, TypedDict


class Ex002InputCase(TypedDict):
    """Deterministic input/output case for an interactive exercise."""

    inputs: list[str]
    expected_output: str


# Exercises 4 and 9 print fixed text without reading input.
EX002_EXPECTED_STATIC_OUTPUTS: Final[dict[int, str]] = {
    4: "5\n4\n3\n2\n1\nLiftoff!",
    9: "*\n**\n***\n****",
}

# Every other exercise calls input(); the expected output is the full
# transcript, including the prompt lines printed before each input() call.
EX002_INPUT_CASES: Final[dict[int, Ex002InputCase]] = {
    1: {
        "inputs": ["4", "6", "5"],
        "expected_output": (
            "Enter a number:\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Total: 15"
        ),
    },
    2: {
        "inputs": ["4", "6", "5", "5"],
        "expected_output": (
            "Enter a reading:\n"
            "Enter a reading:\n"
            "Enter a reading:\n"
            "Enter a reading:\n"
            "Mean: 5.0"
        ),
    },
    3: {
        "inputs": ["3", "2", "4", "6"],
        "expected_output": (
            "How many readings?\n"
            "Enter reading 1:\n"
            "Enter reading 2:\n"
            "Enter reading 3:\n"
            "Total: 12"
        ),
    },
    5: {
        "inputs": ["12", "7", "21", "9"],
        "expected_output": (
            "Enter a number:\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Largest: 21"
        ),
    },
    6: {
        "inputs": ["80", "120", "95", "60"],
        "expected_output": (
            "Enter reading 1:\n"
            "Reading 1 recorded\n"
            "Enter reading 2:\n"
            "Warning: reading is above 100\n"
            "Reading 2 recorded\n"
            "Enter reading 3:\n"
            "Reading 3 recorded\n"
            "Enter reading 4:\n"
            "Reading 4 recorded"
        ),
    },
    7: {
        "inputs": ["3", "4", "5", "6"],
        "expected_output": (
            "How many numbers?\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Enter a number:\n"
            "Mean: 5.0"
        ),
    },
    8: {
        "inputs": ["5", "10", "-1"],
        "expected_output": (
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Total: 15"
        ),
    },
    10: {
        "inputs": ["4", "8", "12", "20", "5"],
        "expected_output": (
            "How many readings?\n"
            "Enter reading 1:\n"
            "Enter reading 2:\n"
            "Enter reading 3:\n"
            "Enter reading 4:\n"
            "Mean: 16.0"
        ),
    },
}
