"""Exercise-local expectations for ex005_iteration_gaps_for_and_while."""
from __future__ import annotations

from typing import Final, TypedDict


class Ex005InputCase(TypedDict):
    """Deterministic input/output case for an interactive exercise."""

    inputs: list[str]
    expected_output: str


# Parts that print without reading input.
EX005_EXPECTED_OUTPUTS: Final[dict[int, str]] = {
    1: "1\n2\n3\n4\n5\nFinished",
    2: "Total: 15",
    3: "10\n8\n6\n4\n2\n0\nBlast off!",
    5: "5\n4\n3\n2\n1\nLiftoff!",
    8: "*\n**\n***\n****\nFinished",
    9: (
        "1 x 1 = 1 (odd)\n"
        "1 x 2 = 2 (even)\n"
        "1 x 3 = 3 (odd)\n"
        "2 x 1 = 2 (even)\n"
        "2 x 2 = 4 (even)\n"
        "2 x 3 = 6 (even)\n"
        "3 x 1 = 3 (odd)\n"
        "3 x 2 = 6 (even)\n"
        "3 x 3 = 9 (odd)\n"
        "Table complete"
    ),
    10: "*\n**\n*-*\n*--*\n*---*\nBunting complete",
}

# Parts that read values with input().
EX005_INPUT_CASES: Final[dict[int, Ex005InputCase]] = {
    4: {
        "inputs": ["10", "20", "30", "40"],
        "expected_output": (
            "Enter reading 1:\n"
            "Enter reading 2:\n"
            "Enter reading 3:\n"
            "Enter reading 4:\n"
            "Mean: 25.0"
        ),
    },
    6: {
        "inputs": ["alpha", "beta", "gamma"],
        "expected_output": (
            "Enter the password:\n"
            "Wrong password. Try again:\n"
            "Wrong password. Try again:\n"
            "Access denied"
        ),
    },
    7: {
        "inputs": ["5", "120", "-1"],
        "expected_output": (
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Warning: number is above 100\n"
            "Enter a number (-1 to stop):\n"
            "Total: 125"
        ),
    },
}

# Additional input cases that check the other branches of each decision.
EX005_EDGE_CASES: Final[dict[int, list[Ex005InputCase]]] = {
    6: [
        {
            "inputs": ["python"],
            "expected_output": "Enter the password:\nAccess granted",
        },
        {
            "inputs": ["alpha", "python"],
            "expected_output": (
                "Enter the password:\n"
                "Wrong password. Try again:\n"
                "Access granted"
            ),
        },
    ],
    7: [
        {
            "inputs": ["-1"],
            "expected_output": (
                "Enter a number (-1 to stop):\nTotal: 0"
            ),
        },
        {
            "inputs": ["100", "101", "-1"],
            "expected_output": (
                "Enter a number (-1 to stop):\n"
                "Enter a number (-1 to stop):\n"
                "Warning: number is above 100\n"
                "Enter a number (-1 to stop):\n"
                "Total: 201"
            ),
        },
    ],
}
