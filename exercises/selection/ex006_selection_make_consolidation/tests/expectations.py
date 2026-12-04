"""Exercise-local expectations for ex006_selection_make_consolidation."""
from __future__ import annotations

from typing import Final, TypedDict


class Ex006InputCase(TypedDict):
    """Deterministic input/output case for an interactive exercise."""

    inputs: list[str]
    expected_output: str


EX006_INPUT_CASES: Final[dict[int, Ex006InputCase]] = {
    1: {
        "inputs": ["15"],
        "expected_output": "Enter the temperature in °C:\nWarning: too cold",
    },
    2: {
        "inputs": ["10"],
        "expected_output": "Enter your age:\nTicket price: £5",
    },
    3: {
        "inputs": ["75"],
        "expected_output": "Enter your score:\nMerit",
    },
    4: {
        "inputs": ["30"],
        "expected_output": (
            "Enter the temperature in °C:\nWarning: outside safe range"
        ),
    },
    5: {
        "inputs": ["70"],
        "expected_output": "Enter your age:\nFree entry",
    },
    6: {
        "inputs": ["blue", "no"],
        "expected_output": (
            "Enter your shirt colour:\n"
            "Are your trainers clean? (yes/no):\n"
            "Warning: shirt must be white"
        ),
    },
    7: {
        "inputs": ["10", "5", "yes", "30"],
        "expected_output": (
            "Enter the price per item:\n"
            "Enter the quantity:\n"
            "Are you a member? (yes/no):\n"
            "Enter your age:\n"
            "Discount applied: £45"
        ),
    },
    8: {
        "inputs": ["55", "8"],
        "expected_output": (
            "Enter the number of pupils:\n"
            "Enter the number of adults:\n"
            "Total people: 63\n"
            "Two coaches needed\n"
            "People in the last coach: 13"
        ),
    },
    9: {
        "inputs": ["8"],
        "expected_output": (
            "Enter the side length of the lawn in metres:\n"
            "Area: 64.0 square metres\n"
            "Total cost: £259.2\n"
            "Order band: Large order"
        ),
    },
    10: {
        "inputs": ["5", "65", "yes"],
        "expected_output": (
            "Enter the number of swimmers:\n"
            "Enter the age of the booker:\n"
            "Are you a member? (yes/no):\n"
            "Total cost: £27\n"
            "Pass type: Silver pass"
        ),
    },
}

# Additional input cases that check the other branches of each decision.
EX006_EDGE_CASES: Final[dict[int, list[Ex006InputCase]]] = {
    1: [
        {"inputs": ["18"], "expected_output": "Enter the temperature in °C:\nTemperature is comfortable"},
        {"inputs": ["17"], "expected_output": "Enter the temperature in °C:\nWarning: too cold"},
    ],
    2: [
        {"inputs": ["12"], "expected_output": "Enter your age:\nTicket price: £5"},
        {"inputs": ["13"], "expected_output": "Enter your age:\nTicket price: £8"},
    ],
    3: [
        {"inputs": ["80"], "expected_output": "Enter your score:\nDistinction"},
        {"inputs": ["60"], "expected_output": "Enter your score:\nMerit"},
        {"inputs": ["40"], "expected_output": "Enter your score:\nPass"},
        {"inputs": ["39"], "expected_output": "Enter your score:\nFail"},
    ],
    4: [
        {"inputs": ["18"], "expected_output": "Enter the temperature in °C:\nTemperature is safe"},
        {"inputs": ["25"], "expected_output": "Enter the temperature in °C:\nTemperature is safe"},
        {"inputs": ["26"], "expected_output": "Enter the temperature in °C:\nWarning: outside safe range"},
    ],
    5: [
        {"inputs": ["4"], "expected_output": "Enter your age:\nFree entry"},
        {"inputs": ["5"], "expected_output": "Enter your age:\nPlease pay"},
        {"inputs": ["65"], "expected_output": "Enter your age:\nFree entry"},
    ],
    6: [
        {
            "inputs": ["white", "no"],
            "expected_output": (
                "Enter your shirt colour:\n"
                "Are your trainers clean? (yes/no):\n"
                "Warning: trainers must be clean"
            ),
        },
        {
            "inputs": ["white", "yes"],
            "expected_output": (
                "Enter your shirt colour:\n"
                "Are your trainers clean? (yes/no):\n"
                "Uniform check passed"
            ),
        },
    ],
    7: [
        {
            "inputs": ["10", "4", "yes", "30"],
            "expected_output": (
                "Enter the price per item:\n"
                "Enter the quantity:\n"
                "Are you a member? (yes/no):\n"
                "Enter your age:\n"
                "Discount applied: £36"
            ),
        },
        {
            "inputs": ["39", "1", "yes", "30"],
            "expected_output": (
                "Enter the price per item:\n"
                "Enter the quantity:\n"
                "Are you a member? (yes/no):\n"
                "Enter your age:\n"
                "Full price: £39"
            ),
        },
        {
            "inputs": ["20", "1", "yes", "60"],
            "expected_output": (
                "Enter the price per item:\n"
                "Enter the quantity:\n"
                "Are you a member? (yes/no):\n"
                "Enter your age:\n"
                "Discount applied: £18"
            ),
        },
        {
            "inputs": ["100", "1", "no", "65"],
            "expected_output": (
                "Enter the price per item:\n"
                "Enter the quantity:\n"
                "Are you a member? (yes/no):\n"
                "Enter your age:\n"
                "Full price: £100"
            ),
        },
    ],
    8: [
        {
            "inputs": ["30", "20"],
            "expected_output": (
                "Enter the number of pupils:\n"
                "Enter the number of adults:\n"
                "Total people: 50\n"
                "One coach needed\n"
                "People in the last coach: 50"
            ),
        },
        {
            "inputs": ["51", "0"],
            "expected_output": (
                "Enter the number of pupils:\n"
                "Enter the number of adults:\n"
                "Total people: 51\n"
                "Two coaches needed\n"
                "People in the last coach: 1"
            ),
        },
        {
            "inputs": ["100", "0"],
            "expected_output": (
                "Enter the number of pupils:\n"
                "Enter the number of adults:\n"
                "Total people: 100\n"
                "Two coaches needed\n"
                "People in the last coach: 50"
            ),
        },
        {
            "inputs": ["150", "0"],
            "expected_output": (
                "Enter the number of pupils:\n"
                "Enter the number of adults:\n"
                "Total people: 150\n"
                "3 coaches needed\n"
                "People in the last coach: 50"
            ),
        },
    ],
    9: [
        {
            "inputs": ["5"],
            "expected_output": (
                "Enter the side length of the lawn in metres:\n"
                "Area: 25.0 square metres\n"
                "Total cost: £112.5\n"
                "Order band: Medium order"
            ),
        },
        {
            "inputs": ["3"],
            "expected_output": (
                "Enter the side length of the lawn in metres:\n"
                "Area: 9.0 square metres\n"
                "Total cost: £40.5\n"
                "Order band: Small order"
            ),
        },
        {
            "inputs": ["7.5"],
            "expected_output": (
                "Enter the side length of the lawn in metres:\n"
                "Area: 56.25 square metres\n"
                "Total cost: £227.81\n"
                "Order band: Large order"
            ),
        },
    ],
    10: [
        {
            "inputs": ["2", "30", "no"],
            "expected_output": (
                "Enter the number of swimmers:\n"
                "Enter the age of the booker:\n"
                "Are you a member? (yes/no):\n"
                "Total cost: £17\n"
                "Pass type: Bronze pass"
            ),
        },
        {
            "inputs": ["4", "30", "yes"],
            "expected_output": (
                "Enter the number of swimmers:\n"
                "Enter the age of the booker:\n"
                "Are you a member? (yes/no):\n"
                "Total cost: £22\n"
                "Pass type: Silver pass"
            ),
        },
        {
            "inputs": ["8", "30", "yes"],
            "expected_output": (
                "Enter the number of swimmers:\n"
                "Enter the age of the booker:\n"
                "Are you a member? (yes/no):\n"
                "Total cost: £44\n"
                "Pass type: Gold pass"
            ),
        },
        {
            "inputs": ["2", "65", "yes"],
            "expected_output": (
                "Enter the number of swimmers:\n"
                "Enter the age of the booker:\n"
                "Are you a member? (yes/no):\n"
                "Total cost: £11\n"
                "Pass type: Bronze pass"
            ),
        },
        {
            "inputs": ["6", "30", "no"],
            "expected_output": (
                "Enter the number of swimmers:\n"
                "Enter the age of the booker:\n"
                "Are you a member? (yes/no):\n"
                "Total cost: £41\n"
                "Pass type: Gold pass"
            ),
        },
    ],
}
