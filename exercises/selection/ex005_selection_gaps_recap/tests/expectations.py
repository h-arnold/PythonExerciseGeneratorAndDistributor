"""Exercise-local expectations for ex005_selection_gaps_recap."""
from __future__ import annotations

from typing import Final, TypedDict


class Ex005InputCase(TypedDict):
    """Deterministic input/output case for an interactive exercise."""

    inputs: list[str]
    expected_output: str


EX005_INPUT_CASES: Final[dict[int, Ex005InputCase]] = {
    1: {
        "inputs": ["7"],
        "expected_output": "What is 3 + 4?\nCorrect!",
    },
    2: {
        "inputs": ["35"],
        "expected_output": "Enter the temperature:\nWarning: hot",
    },
    3: {
        "inputs": ["9999"],
        "expected_output": "Enter your PIN:\nAdmin access",
    },
    4: {
        "inputs": ["75"],
        "expected_output": "Enter your score:\nMerit",
    },
    5: {
        "inputs": ["12", "yes"],
        "expected_output": (
            "Enter your age:\n"
            "Are you accompanied by an adult? (yes/no):\n"
            "Ticket allowed"
        ),
    },
    6: {
        "inputs": ["70"],
        "expected_output": "Enter your age:\nFree entry",
    },
    7: {
        "inputs": ["no"],
        "expected_output": (
            "Has the homework been handed in? (yes/no):\nHomework missing"
        ),
    },
    8: {
        "inputs": ["yes", "20", "65"],
        "expected_output": (
            "Are you a member? (yes/no):\n"
            "Enter your spend:\n"
            "Enter your age:\n"
            "Discount applied"
        ),
    },
    9: {
        "inputs": ["55", "no"],
        "expected_output": (
            "Enter your spend:\n"
            "Are you a member? (yes/no):\n"
            "Half price delivery: £2.50"
        ),
    },
    10: {
        "inputs": ["6", "20"],
        "expected_output": (
            "How many sessions this month?\n"
            "Enter your age:\n"
            "Gold: £44 for age 20"
        ),
    },
}

# Additional input cases that check the other branches of each decision.
EX005_EDGE_CASES: Final[dict[int, list[Ex005InputCase]]] = {
    1: [
        {"inputs": ["6"], "expected_output": "What is 3 + 4?\nTry again"},
    ],
    2: [
        {
            "inputs": ["30"],
            "expected_output": "Enter the temperature:\nTemperature is fine",
        },
        {"inputs": ["31"], "expected_output": "Enter the temperature:\nWarning: hot"},
    ],
    3: [
        {"inputs": ["1234"], "expected_output": "Enter your PIN:\nAccess granted"},
        {"inputs": ["5555"], "expected_output": "Enter your PIN:\nAccess denied"},
    ],
    4: [
        {"inputs": ["70"], "expected_output": "Enter your score:\nMerit"},
        {"inputs": ["40"], "expected_output": "Enter your score:\nPass"},
        {"inputs": ["39"], "expected_output": "Enter your score:\nFail"},
    ],
    5: [
        {
            "inputs": ["11", "yes"],
            "expected_output": (
                "Enter your age:\n"
                "Are you accompanied by an adult? (yes/no):\n"
                "Not allowed: too young"
            ),
        },
        {
            "inputs": ["12", "no"],
            "expected_output": (
                "Enter your age:\n"
                "Are you accompanied by an adult? (yes/no):\n"
                "Not allowed: adult needed"
            ),
        },
    ],
    6: [
        {"inputs": ["4"], "expected_output": "Enter your age:\nFree entry"},
        {"inputs": ["5"], "expected_output": "Enter your age:\nPlease pay"},
        {"inputs": ["64"], "expected_output": "Enter your age:\nPlease pay"},
    ],
    7: [
        {
            "inputs": ["yes"],
            "expected_output": (
                "Has the homework been handed in? (yes/no):\nThank you"
            ),
        },
    ],
    8: [
        {
            "inputs": ["yes", "40", "30"],
            "expected_output": (
                "Are you a member? (yes/no):\n"
                "Enter your spend:\n"
                "Enter your age:\n"
                "Discount applied"
            ),
        },
        {
            "inputs": ["yes", "39", "59"],
            "expected_output": (
                "Are you a member? (yes/no):\n"
                "Enter your spend:\n"
                "Enter your age:\n"
                "Full price"
            ),
        },
        {
            "inputs": ["no", "100", "70"],
            "expected_output": (
                "Are you a member? (yes/no):\n"
                "Enter your spend:\n"
                "Enter your age:\n"
                "Full price"
            ),
        },
    ],
    9: [
        {
            "inputs": ["100", "no"],
            "expected_output": (
                "Enter your spend:\n"
                "Are you a member? (yes/no):\n"
                "Free delivery"
            ),
        },
        {
            "inputs": ["10", "yes"],
            "expected_output": (
                "Enter your spend:\n"
                "Are you a member? (yes/no):\n"
                "Free delivery"
            ),
        },
        {
            "inputs": ["20", "no"],
            "expected_output": (
                "Enter your spend:\n"
                "Are you a member? (yes/no):\n"
                "Standard delivery: £5.00"
            ),
        },
        {
            "inputs": ["19", "no"],
            "expected_output": (
                "Enter your spend:\n"
                "Are you a member? (yes/no):\n"
                "Small order delivery: £7.50"
            ),
        },
    ],
    10: [
        {
            "inputs": ["4", "10"],
            "expected_output": (
                "How many sessions this month?\n"
                "Enter your age:\n"
                "Silver: £29 for age 10"
            ),
        },
        {
            "inputs": ["3", "20"],
            "expected_output": (
                "How many sessions this month?\n"
                "Enter your age:\n"
                "Bronze: £22 for age 20"
            ),
        },
        {
            "inputs": ["6", "14"],
            "expected_output": (
                "How many sessions this month?\n"
                "Enter your age:\n"
                "Gold: £44 for age 14"
            ),
        },
    ],
}
