"""Exercise-local expectations for ex006_iteration_make_for_and_while."""
from __future__ import annotations

from typing import Final, TypedDict


class Ex006InputCase(TypedDict):
    """Deterministic input/output case for an interactive exercise."""

    inputs: list[str]
    expected_output: str


EX006_INPUT_CASES: Final[dict[int, Ex006InputCase]] = {
    1: {
        "inputs": ["5"],
        "expected_output": (
            "Enter the number of stars:\n"
            "*****"
        ),
    },
    2: {
        "inputs": ["3"],
        "expected_output": (
            "Enter a number:\n"
            "3 x 1 = 3\n"
            "3 x 2 = 6\n"
            "3 x 3 = 9\n"
            "3 x 4 = 12\n"
            "3 x 5 = 15\n"
            "3 x 6 = 18\n"
            "3 x 7 = 21\n"
            "3 x 8 = 24\n"
            "3 x 9 = 27\n"
            "3 x 10 = 30"
        ),
    },
    3: {
        "inputs": ["3"],
        "expected_output": (
            "Enter the starting number:\n"
            "3\n"
            "2\n"
            "1\n"
            "Liftoff!"
        ),
    },
    4: {
        "inputs": ["3", "10", "20", "30"],
        "expected_output": (
            "Enter the number of readings:\n"
            "Enter reading 1:\n"
            "Enter reading 2:\n"
            "Enter reading 3:\n"
            "Total: 60\n"
            "Mean: 20.0"
        ),
    },
    5: {
        "inputs": ["hello", "letmein"],
        "expected_output": (
            "Enter the password:\n"
            "Wrong password. Try again:\n"
            "Access granted"
        ),
    },
    6: {
        "inputs": ["10", "15", "-1"],
        "expected_output": (
            "Enter a length (-1 to stop):\n"
            "Enter a length (-1 to stop):\n"
            "Enter a length (-1 to stop):\n"
            "Total lengths: 25"
        ),
    },
    7: {
        "inputs": ["22", "35", "28", "-1"],
        "expected_output": (
            "Enter a temperature (-1 to stop):\n"
            "Enter a temperature (-1 to stop):\n"
            "Warning: hot day\n"
            "Enter a temperature (-1 to stop):\n"
            "Enter a temperature (-1 to stop):\n"
            "Largest temperature: 35\n"
            "Hot days: 1"
        ),
    },
    8: {
        "inputs": ["4"],
        "expected_output": (
            "Enter the number of rows:\n"
            "*\n"
            "**\n"
            "***\n"
            "****"
        ),
    },
    9: {
        "inputs": ["4", "6"],
        "expected_output": (
            "Enter the number of rows:\n"
            "Enter the number of columns:\n"
            "******\n"
            "*    *\n"
            "*    *\n"
            "******"
        ),
    },
    10: {
        "inputs": ["2", "2", "45", "85", "3", "60", "75", "90"],
        "expected_output": (
            "Enter the number of classes:\n"
            "Class 1\n"
            "Enter the number of pupils:\n"
            "Enter mark 1:\n"
            "Enter mark 2:\n"
            "Class 1 mean: 65.0\n"
            "Class 1 merits: 1\n"
            "Class 2\n"
            "Enter the number of pupils:\n"
            "Enter mark 1:\n"
            "Enter mark 2:\n"
            "Enter mark 3:\n"
            "Class 2 mean: 75.0\n"
            "Class 2 merits: 1"
        ),
    },
}

# Additional input cases that check the other branches of each program.
EX006_EDGE_CASES: Final[dict[int, list[Ex006InputCase]]] = {
    1: [
        {
            "inputs": ["1"],
            "expected_output": (
                "Enter the number of stars:\n"
                "*"
            ),
        },
    ],
    3: [
        {
            "inputs": ["1"],
            "expected_output": (
                "Enter the starting number:\n"
                "1\n"
                "Liftoff!"
            ),
        },
    ],
    4: [
        {
            "inputs": ["2", "5", "4"],
            "expected_output": (
                "Enter the number of readings:\n"
                "Enter reading 1:\n"
                "Enter reading 2:\n"
                "Total: 9\n"
                "Mean: 4.5"
            ),
        },
    ],
    5: [
        {
            "inputs": ["a", "b", "c"],
            "expected_output": (
                "Enter the password:\n"
                "Wrong password. Try again:\n"
                "Wrong password. Try again:\n"
                "Account locked"
            ),
        },
        {
            "inputs": ["letmein"],
            "expected_output": (
                "Enter the password:\n"
                "Access granted"
            ),
        },
    ],
    6: [
        {
            "inputs": ["-1"],
            "expected_output": (
                "Enter a length (-1 to stop):\n"
                "Total lengths: 0"
            ),
        },
    ],
    7: [
        {
            "inputs": ["20", "25", "-1"],
            "expected_output": (
                "Enter a temperature (-1 to stop):\n"
                "Enter a temperature (-1 to stop):\n"
                "Enter a temperature (-1 to stop):\n"
                "Largest temperature: 25\n"
                "Hot days: 0"
            ),
        },
    ],
    8: [
        {
            "inputs": ["1"],
            "expected_output": (
                "Enter the number of rows:\n"
                "*"
            ),
        },
    ],
    9: [
        {
            "inputs": ["2", "2"],
            "expected_output": (
                "Enter the number of rows:\n"
                "Enter the number of columns:\n"
                "**\n"
                "**"
            ),
        },
    ],
    10: [
        {
            "inputs": ["1", "2", "110", "70"],
            "expected_output": (
                "Enter the number of classes:\n"
                "Class 1\n"
                "Enter the number of pupils:\n"
                "Enter mark 1:\n"
                "Warning: mark out of range\n"
                "Enter mark 2:\n"
                "Class 1 mean: 90.0\n"
                "Class 1 merits: 0"
            ),
        },
        {
            "inputs": ["1", "2", "50", "75"],
            "expected_output": (
                "Enter the number of classes:\n"
                "Class 1\n"
                "Enter the number of pupils:\n"
                "Enter mark 1:\n"
                "Enter mark 2:\n"
                "Class 1 mean: 62.5\n"
                "Class 1 merits: 0"
            ),
        },
    ],
}
