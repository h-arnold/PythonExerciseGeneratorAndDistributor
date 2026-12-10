"""Exercise-local expectations for ex003_iteration_modify_while_loops."""

from __future__ import annotations

from typing import Final, TypedDict


class Ex003InputCase(TypedDict):
    """Deterministic input/output case for an interactive exercise."""

    inputs: list[str]
    expected_output: str


class Ex003Change(TypedDict):
    """Value changes a modify part must make to its starter code."""

    required_text: list[str]
    forbidden_text: list[str]
    required_ints: list[int]
    forbidden_ints: list[int]


# Exercises 1-3 print fixed text without reading input.
EX003_EXPECTED_OUTPUTS: Final[dict[int, str]] = {
    1: "10\n9\n8\n7\n6\n5\n4\n3\n2\n1\nLiftoff!",
    2: "Total: 55",
    3: "1\n2\n4\n8\n16\n32\n64\nFinal value: 128",
}

# Exercises 4-10 call input(); the expected output is the full transcript,
# including the prompt lines printed before each input() call.
EX003_INPUT_CASES: Final[dict[int, Ex003InputCase]] = {
    4: {
        "inputs": ["40", "75", "50", "60"],
        "expected_output": (
            "Enter reading 1:\n"
            "Reading 1 recorded\n"
            "Enter reading 2:\n"
            "Warning: reading is very high\n"
            "Reading 2 recorded\n"
            "Enter reading 3:\n"
            "Reading 3 recorded\n"
            "Enter reading 4:\n"
            "Warning: reading is very high\n"
            "Reading 4 recorded"
        ),
    },
    5: {
        "inputs": ["alpha", "beta", "gamma", "delta", "python"],
        "expected_output": (
            "Enter the password:\n"
            "Wrong password. Try again:\n"
            "Wrong password. Try again:\n"
            "Wrong password. Try again:\n"
            "Wrong password. Try again:\n"
            "Access granted"
        ),
    },
    6: {
        # The trailing 0 is only read by the unmodified starter, whose loop
        # still stops on 0; the solution stops on -1 before reaching it.
        "inputs": ["5", "10", "-1", "0"],
        "expected_output": (
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Total: 15"
        ),
    },
    7: {
        "inputs": ["50", "120", "-1"],
        "expected_output": (
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Warning: number is above 100\n"
            "Enter a number (-1 to stop):\n"
            "Total: 170"
        ),
    },
    8: {
        "inputs": ["4", "-7", "0", "9", "-1"],
        "expected_output": (
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Positive numbers entered: 2"
        ),
    },
    9: {
        "inputs": ["4", "6", "5", "-1"],
        "expected_output": (
            "Enter a reading (-1 to stop):\n"
            "Enter a reading (-1 to stop):\n"
            "Enter a reading (-1 to stop):\n"
            "Enter a reading (-1 to stop):\n"
            "Mean: 5.0"
        ),
    },
    10: {
        "inputs": ["12", "7", "21", "9", "-1"],
        "expected_output": (
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Enter a number (-1 to stop):\n"
            "Largest: 21"
        ),
    },
}

# Edge cases probe the boundaries named in the tasks: the threshold value
# itself, a full run of wrong attempts, rogue values that must not be
# processed, zero and negative values, a second mean, and all-negative
# input for the largest-number seed.
EX003_EDGE_CASES: Final[dict[int, list[Ex003InputCase]]] = {
    4: [
        {
            # 50 is not above the new threshold; 51 and 100 are.
            "inputs": ["50", "51", "49", "100"],
            "expected_output": (
                "Enter reading 1:\n"
                "Reading 1 recorded\n"
                "Enter reading 2:\n"
                "Warning: reading is very high\n"
                "Reading 2 recorded\n"
                "Enter reading 3:\n"
                "Reading 3 recorded\n"
                "Enter reading 4:\n"
                "Warning: reading is very high\n"
                "Reading 4 recorded"
            ),
        },
    ],
    5: [
        {
            # Five wrong attempts exhaust the allowance and are denied.
            "inputs": ["one", "two", "three", "four", "five"],
            "expected_output": (
                "Enter the password:\n"
                "Wrong password. Try again:\n"
                "Wrong password. Try again:\n"
                "Wrong password. Try again:\n"
                "Wrong password. Try again:\n"
                "Access denied"
            ),
        },
    ],
    6: [
        {
            # The rogue value is read and left out of the total.
            "inputs": ["7", "-1"],
            "expected_output": (
                "Enter a number (-1 to stop):\n"
                "Enter a number (-1 to stop):\n"
                "Total: 7"
            ),
        },
        {
            # The loop can stop before any number is added.
            "inputs": ["-1"],
            "expected_output": "Enter a number (-1 to stop):\nTotal: 0",
        },
    ],
    7: [
        {
            # 100 is not above the threshold; 101 is.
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
    8: [
        {
            # Zero and negative values are not counted.
            "inputs": ["0", "-2", "-3", "-1"],
            "expected_output": (
                "Enter a number (-1 to stop):\n"
                "Enter a number (-1 to stop):\n"
                "Enter a number (-1 to stop):\n"
                "Enter a number (-1 to stop):\n"
                "Positive numbers entered: 0"
            ),
        },
        {
            # A single positive value is counted once.
            "inputs": ["5", "-1"],
            "expected_output": (
                "Enter a number (-1 to stop):\n"
                "Enter a number (-1 to stop):\n"
                "Positive numbers entered: 1"
            ),
        },
    ],
    9: [
        {
            # A different set must produce a different mean.
            "inputs": ["10", "20", "30", "-1"],
            "expected_output": (
                "Enter a reading (-1 to stop):\n"
                "Enter a reading (-1 to stop):\n"
                "Enter a reading (-1 to stop):\n"
                "Enter a reading (-1 to stop):\n"
                "Mean: 20.0"
            ),
        },
        {
            # One reading is enough for the mean; the rogue value is excluded.
            "inputs": ["7", "-1"],
            "expected_output": (
                "Enter a reading (-1 to stop):\n"
                "Enter a reading (-1 to stop):\n"
                "Mean: 7.0"
            ),
        },
    ],
    10: [
        {
            # All-negative input fails if largest is seeded with 0.
            "inputs": ["-5", "-2", "-9", "-1"],
            "expected_output": (
                "Enter a number (-1 to stop):\n"
                "Enter a number (-1 to stop):\n"
                "Enter a number (-1 to stop):\n"
                "Enter a number (-1 to stop):\n"
                "Largest: -2"
            ),
        },
    ],
}

# Required and forbidden values for each modify part. These make the construct
# tests fail on the unmodified starter even where the starter already uses a
# while loop.
EX003_CHANGES: Final[dict[int, Ex003Change]] = {
    1: {
        "required_text": [],
        "forbidden_text": [],
        "required_ints": [10],
        "forbidden_ints": [5],
    },
    2: {
        "required_text": [],
        "forbidden_text": [],
        "required_ints": [10],
        "forbidden_ints": [5],
    },
    3: {
        "required_text": [],
        "forbidden_text": [],
        "required_ints": [100],
        "forbidden_ints": [30],
    },
    4: {
        "required_text": [],
        "forbidden_text": [],
        "required_ints": [50],
        "forbidden_ints": [100],
    },
    5: {
        "required_text": [],
        "forbidden_text": [],
        "required_ints": [5],
        "forbidden_ints": [3],
    },
    6: {
        "required_text": ["-1 to stop"],
        "forbidden_text": ["0 to stop"],
        "required_ints": [],
        "forbidden_ints": [],
    },
    7: {
        "required_text": ["Warning: number is above 100"],
        "forbidden_text": [],
        "required_ints": [100],
        "forbidden_ints": [],
    },
    8: {
        "required_text": ["-1 to stop", "Positive numbers entered"],
        "forbidden_text": ["0 to stop", "Numbers entered"],
        "required_ints": [],
        "forbidden_ints": [],
    },
    9: {
        "required_text": ["Enter a reading (-1 to stop):"],
        "forbidden_text": ["Enter reading "],
        "required_ints": [],
        "forbidden_ints": [],
    },
    10: {
        "required_text": ["Enter a number (-1 to stop):"],
        "forbidden_text": ["Enter a number:"],
        "required_ints": [],
        "forbidden_ints": [],
    },
}
