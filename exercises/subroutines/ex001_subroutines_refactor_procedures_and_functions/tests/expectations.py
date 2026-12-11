"""Exercise-local expectations for ex001_subroutines_refactor_procedures_and_functions."""
from __future__ import annotations

from typing import Final, TypedDict


class Ex001InputCase(TypedDict):
    """Deterministic input/output case for an interactive exercise."""

    inputs: list[str]
    expected_output: str


# Exercises 1, 3, and 5 print fixed text without reading input.
EX001_EXPECTED_OUTPUTS: Final[dict[int, str]] = {
    1: "Hello, Aisha Khan!\nYour classroom is Room 14",
    3: "7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n7 x 5 = 35",
    5: "Double 8 is 16",
}

# Exercises 2, 4, 6, 7, 8, 9, and 10 call input(); each expected_output is
# the full transcript, so the prompt text is part of the expectation.
EX001_INPUT_CASES: Final[dict[int, Ex001InputCase]] = {
    2: {
        "inputs": ["10"],
        "expected_output": (
            "Enter your age:\nYou are 10 human years old\n"
            "That is 70 dog years old\nThat is 5 tortoise years old"
        ),
    },
    4: {
        "inputs": ["24"],
        "expected_output": (
            "Enter the temperature:\nTemperature: 24\n"
            "Wear sunscreen and drink plenty of water"
        ),
    },
    6: {
        "inputs": ["250"],
        "expected_output": (
            "Enter the length in centimetres:\n"
            "250 centimetres is 2.5 metres\n250 centimetres is 2500 millimetres"
        ),
    },
    7: {
        "inputs": ["7"],
        "expected_output": (
            "Enter a number:\n7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n"
            "7 x 4 = 28\n7 x 5 = 35"
        ),
    },
    8: {
        "inputs": ["10", "3"],
        "expected_output": (
            "Enter your age:\nEnter the number of tickets:\nTotal: £15"
        ),
    },
    9: {
        "inputs": ["4.50", "3"],
        "expected_output": (
            "Enter the price of one snack:\nEnter the quantity:\nTotal: £13.5"
        ),
    },
    10: {
        "inputs": ["4", "3", "5"],
        "expected_output": (
            "Enter the number correct:\nRound 1: 40 points\n"
            "Enter the number correct:\nRound 2: 30 points\n"
            "Enter the number correct:\nRound 3: 50 points"
        ),
    },
}

# Every interactive part is also checked with an input the notebook does not
# show, so a refactor that only works for the sample values fails. Ages 13 and
# 8 are chosen to expose the branch/operator choice: 13 is odd (so age // 2
# differs from age / 2) and 8 is below the hot-weather threshold.
EX001_UNSEEN_INPUT_CASES: Final[dict[int, Ex001InputCase]] = {
    2: {
        "inputs": ["13"],
        "expected_output": (
            "Enter your age:\nYou are 13 human years old\n"
            "That is 91 dog years old\nThat is 6 tortoise years old"
        ),
    },
    4: {
        "inputs": ["8"],
        "expected_output": (
            "Enter the temperature:\nTemperature: 8\nWear a warm coat"
        ),
    },
    6: {
        "inputs": ["180"],
        "expected_output": (
            "Enter the length in centimetres:\n"
            "180 centimetres is 1.8 metres\n180 centimetres is 1800 millimetres"
        ),
    },
    7: {
        "inputs": ["4"],
        "expected_output": (
            "Enter a number:\n4 x 1 = 4\n4 x 2 = 8\n4 x 3 = 12\n"
            "4 x 4 = 16\n4 x 5 = 20"
        ),
    },
    8: {
        "inputs": ["30", "4"],
        "expected_output": (
            "Enter your age:\nEnter the number of tickets:\nTotal: £36"
        ),
    },
    9: {
        "inputs": ["2.50", "4"],
        "expected_output": (
            "Enter the price of one snack:\nEnter the quantity:\nTotal: £10.0"
        ),
    },
    10: {
        "inputs": ["2", "5", "1"],
        "expected_output": (
            "Enter the number correct:\nRound 1: 20 points\n"
            "Enter the number correct:\nRound 2: 50 points\n"
            "Enter the number correct:\nRound 3: 10 points"
        ),
    },
}

# Novel-argument probes: each refactored subroutine must use its parameters,
# not a main-code variable, so the pytest suite and the self-check both call it
# with values the notebook never uses. A probe is
# (subroutine name, arguments, expected result/output). Procedure output is the
# complete printed transcript with the trailing newline stripped.
type Ex001FunctionProbe = tuple[str, tuple[object, ...], object]
type Ex001ProcedureProbe = tuple[str, tuple[object, ...], str]

EX001_FUNCTION_PROBES: Final[dict[int, list[Ex001FunctionProbe]]] = {
    5: [("calculate_double", (21,), 42)],
    6: [
        ("calculate_metres", (175,), 1.75),
        ("calculate_millimetres", (175,), 1750),
    ],
    7: [("calculate_answer", (6, 7), 42)],
    8: [
        ("calculate_child_total", (4,), 20),
        ("calculate_adult_total", (4,), 36),
    ],
    9: [("calculate_total", (2.5, 4), 10.0)],
    10: [("calculate_points", (7,), 70)],
}

EX001_PROCEDURE_PROBES: Final[dict[int, list[Ex001ProcedureProbe]]] = {
    1: [("print_greeting", ("Ben Carter", "Room 9"),
         "Hello, Ben Carter!\nYour classroom is Room 9")],
    2: [
        ("print_dog_years", (3,), "That is 21 dog years old"),
        ("print_tortoise_years", (5,), "That is 2 tortoise years old"),
    ],
    3: [("print_times_table_line", (9,), "7 x 9 = 63")],
    4: [
        ("print_hot_message", (30,),
         "Temperature: 30\nWear sunscreen and drink plenty of water"),
        ("print_cold_message", (5,), "Temperature: 5\nWear a warm coat"),
    ],
    9: [("print_receipt", (12.5,), "Total: £12.5")],
    10: [("print_round_result", (2, 30), "Round 2: 30 points")],
}
