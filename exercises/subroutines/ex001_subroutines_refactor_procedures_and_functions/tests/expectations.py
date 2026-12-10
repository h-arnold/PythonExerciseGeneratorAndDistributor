"""Exercise-local expectations for ex001_subroutines_refactor_procedures_and_functions."""
from __future__ import annotations

from typing import Final, TypedDict


class Ex001InputCase(TypedDict):
    """Deterministic input/output case for an interactive exercise."""

    inputs: list[str]
    expected_output: str


EX001_EXPECTED_OUTPUTS: Final[dict[int, str]] = {
    1: (
            'Apples: ****\n'
            'Pears: **\n'
            'Plums: ******'
    ),
}

EX001_INPUT_CASES: Final[dict[int, Ex001InputCase]] = {
    2: {
        "inputs": ['30', '40', '50', '20', '30'],
        "expected_output": (
            'Enter weekday sale 1:\n'
            'Enter weekday sale 2:\n'
            'Enter weekday sale 3:\n'
            'Weekday total: 120\n'
            'Above target\n'
            'Enter weekend sale 1:\n'
            'Enter weekend sale 2:\n'
            'Weekend total: 50'
        ),
    },
    3: {
        "inputs": ['28', '20', '12'],
        "expected_output": (
            'Enter temperature for room 1:\n'
            'Warning: too hot\n'
            'Open the window\n'
            'Enter temperature for room 2:\n'
            'Temperature is comfortable\n'
            'Enter temperature for room 3:\n'
            'Warning: too cold\n'
            'Close the window\n'
            'Average temperature: 20.0\n'
            'Temperature is comfortable'
        ),
    },
    4: {
        "inputs": ['75', '62', '40', '55', '80'],
        "expected_output": (
            'Class 9A\n'
            'Enter mark 1:\n'
            'Mark 75: grade A\n'
            'Enter mark 2:\n'
            'Mark 62: grade B\n'
            'Enter mark 3:\n'
            'Mark 40: grade F\n'
            'Class 9B\n'
            'Enter mark 1:\n'
            'Mark 55: grade C\n'
            'Enter mark 2:\n'
            'Mark 80: grade A'
        ),
    },
    5: {
        "inputs": ['10', '15', '-1'],
        "expected_output": (
            'Enter a length (-1 to stop):\n'
            'Length added: 10\n'
            'Enter a length (-1 to stop):\n'
            'Length added: 15\n'
            'Enter a length (-1 to stop):\n'
            'Total lengths: 25'
        ),
    },
    6: {
        "inputs": ['20', '30', '10'],
        "expected_output": (
            'Enter reading 1:\n'
            '20 Celsius is 68.0 Fahrenheit\n'
            'Enter reading 2:\n'
            '30 Celsius is 86.0 Fahrenheit\n'
            'Enter reading 3:\n'
            '10 Celsius is 50.0 Fahrenheit\n'
            'Average: 68.0 Fahrenheit'
        ),
    },
    7: {
        "inputs": ['30', '20', '40', '25'],
        "expected_output": (
            'Enter minutes for run 1:\n'
            'Run 1: 330 calories\n'
            'Enter minutes for run 2:\n'
            'Run 2: 220 calories\n'
            'Enter minutes for walk 1:\n'
            'Walk 1: 160 calories\n'
            'Enter minutes for walk 2:\n'
            'Walk 2: 100 calories\n'
            'Running total: 550 calories\n'
            'Walking total: 260 calories'
        ),
    },
    8: {
        "inputs": ['4', '15', '2', '10', '5', '8', '3', '20'],
        "expected_output": (
            'Enter quantity for online order 1:\n'
            'Enter price per ticket:\n'
            'Online order 1: 50\n'
            'Enter quantity for online order 2:\n'
            'Enter price per ticket:\n'
            'Online order 2: 20\n'
            'Enter quantity for shop order 1:\n'
            'Enter price per ticket:\n'
            'Shop order 1: 40\n'
            'Enter quantity for shop order 2:\n'
            'Enter price per ticket:\n'
            'Shop order 2: 50\n'
            'Online total: 70\n'
            'Shop total: 90'
        ),
    },
    9: {
        "inputs": ['Sandwich', '3', '4', 'Drink', '2', '3'],
        "expected_output": (
            'Order 1\n'
            'Enter item:\n'
            'Enter quantity:\n'
            'Enter price per item:\n'
            'Sandwich: 12\n'
            'Order 2\n'
            'Enter item:\n'
            'Enter quantity:\n'
            'Enter price per item:\n'
            'Drink: 6'
        ),
    },
    10: {
        "inputs": ['Alice', '45', 'Ben', '30', 'Cara', '20'],
        "expected_output": (
            'Enter name for student 1:\n'
            'Enter marks:\n'
            'Alice: 90.0% - Pass\n'
            'Enter name for student 2:\n'
            'Enter marks:\n'
            'Ben: 60.0% - Pass\n'
            'Enter name for student 3:\n'
            'Enter marks:\n'
            'Cara: 40.0% - Fail'
        ),
    },
    11: {
        "inputs": ['620', '180', '540'],
        "expected_output": (
            'Enter attendees for gate 1:\n'
            'Gate 1: busy\n'
            'Enter attendees for gate 2:\n'
            'Gate 2: quiet\n'
            'Enter attendees for gate 3:\n'
            'Gate 3: busy'
        ),
    },
    12: {
        "inputs": ['60', '40', '0'],
        "expected_output": (
            'Enter a weight in kilograms (0 to stop):\n'
            '60.0 kg is 132.0 pounds\n'
            'Warning: heavy item\n'
            'Enter a weight in kilograms (0 to stop):\n'
            '40.0 kg is 88.0 pounds\n'
            'Enter a weight in kilograms (0 to stop):\n'
            'Average weight: 50.0 kg'
        ),
    },
}

EX001_ALTERNATE_INPUT_CASES: Final[dict[int, Ex001InputCase]] = {
    2: {
        "inputs": ['10', '20', '70', '40', '70'],
        "expected_output": (
            'Enter weekday sale 1:\n'
            'Enter weekday sale 2:\n'
            'Enter weekday sale 3:\n'
            'Weekday total: 100\n'
            'Enter weekend sale 1:\n'
            'Enter weekend sale 2:\n'
            'Weekend total: 110\n'
            'Above target'
        ),
    },
    3: {
        "inputs": ['25', '15', '20'],
        "expected_output": (
            'Enter temperature for room 1:\n'
            'Temperature is comfortable\n'
            'Enter temperature for room 2:\n'
            'Temperature is comfortable\n'
            'Enter temperature for room 3:\n'
            'Temperature is comfortable\n'
            'Average temperature: 20.0\n'
            'Temperature is comfortable'
        ),
    },
    4: {
        "inputs": ['70', '60', '50', '49', '85'],
        "expected_output": (
            'Class 9A\n'
            'Enter mark 1:\n'
            'Mark 70: grade A\n'
            'Enter mark 2:\n'
            'Mark 60: grade B\n'
            'Enter mark 3:\n'
            'Mark 50: grade C\n'
            'Class 9B\n'
            'Enter mark 1:\n'
            'Mark 49: grade F\n'
            'Enter mark 2:\n'
            'Mark 85: grade A'
        ),
    },
    5: {
        "inputs": ['5', '7', '-1'],
        "expected_output": (
            'Enter a length (-1 to stop):\n'
            'Length added: 5\n'
            'Enter a length (-1 to stop):\n'
            'Length added: 7\n'
            'Enter a length (-1 to stop):\n'
            'Total lengths: 12'
        ),
    },
    6: {
        "inputs": ['0', '100', '-40'],
        "expected_output": (
            'Enter reading 1:\n'
            '0 Celsius is 32.0 Fahrenheit\n'
            'Enter reading 2:\n'
            '100 Celsius is 212.0 Fahrenheit\n'
            'Enter reading 3:\n'
            '-40 Celsius is -40.0 Fahrenheit\n'
            'Average: 68.0 Fahrenheit'
        ),
    },
    7: {
        "inputs": ['10', '5', '20', '15'],
        "expected_output": (
            'Enter minutes for run 1:\n'
            'Run 1: 110 calories\n'
            'Enter minutes for run 2:\n'
            'Run 2: 55 calories\n'
            'Enter minutes for walk 1:\n'
            'Walk 1: 80 calories\n'
            'Enter minutes for walk 2:\n'
            'Walk 2: 60 calories\n'
            'Running total: 165 calories\n'
            'Walking total: 140 calories'
        ),
    },
    8: {
        "inputs": ['5', '10', '1', '9', '2', '25', '1', '5'],
        "expected_output": (
            'Enter quantity for online order 1:\n'
            'Enter price per ticket:\n'
            'Online order 1: 40\n'
            'Enter quantity for online order 2:\n'
            'Enter price per ticket:\n'
            'Online order 2: 9\n'
            'Enter quantity for shop order 1:\n'
            'Enter price per ticket:\n'
            'Shop order 1: 40\n'
            'Enter quantity for shop order 2:\n'
            'Enter price per ticket:\n'
            'Shop order 2: 5\n'
            'Online total: 49\n'
            'Shop total: 45'
        ),
    },
    9: {
        "inputs": ['Tea', '4', '2', 'Cake', '3', '5'],
        "expected_output": (
            'Order 1\n'
            'Enter item:\n'
            'Enter quantity:\n'
            'Enter price per item:\n'
            'Tea: 8\n'
            'Order 2\n'
            'Enter item:\n'
            'Enter quantity:\n'
            'Enter price per item:\n'
            'Cake: 15'
        ),
    },
    10: {
        "inputs": ['Dana', '25', 'Eli', '50', 'Fay', '0'],
        "expected_output": (
            'Enter name for student 1:\n'
            'Enter marks:\n'
            'Dana: 50.0% - Pass\n'
            'Enter name for student 2:\n'
            'Enter marks:\n'
            'Eli: 100.0% - Pass\n'
            'Enter name for student 3:\n'
            'Enter marks:\n'
            'Fay: 0.0% - Fail'
        ),
    },
    11: {
        "inputs": ['500', '501', '0'],
        "expected_output": (
            'Enter attendees for gate 1:\n'
            'Gate 1: quiet\n'
            'Enter attendees for gate 2:\n'
            'Gate 2: busy\n'
            'Enter attendees for gate 3:\n'
            'Gate 3: quiet'
        ),
    },
    12: {
        "inputs": ['50', '50', '0'],
        "expected_output": (
            'Enter a weight in kilograms (0 to stop):\n'
            '50.0 kg is 110.00000000000001 pounds\n'
            'Enter a weight in kilograms (0 to stop):\n'
            '50.0 kg is 110.00000000000001 pounds\n'
            'Enter a weight in kilograms (0 to stop):\n'
            'Average weight: 50.0 kg'
        ),
    },
}
