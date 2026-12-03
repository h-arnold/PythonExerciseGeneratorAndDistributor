"""Exercise-local expectations for ex001_iteration_modify_for_loops."""

from __future__ import annotations

from typing import Final

EX001_EXPECTED_OUTPUTS: Final[dict[int, str]] = {
    1: "\n".join(["Keep going!"] * 5),
    2: "\n".join(str(number) for number in range(1, 7)),
    3: "\n".join(str(number) for number in range(5, 10)),
    4: "55",
    5: "\n".join([str(number) for number in range(10, 0, -1)] + ["Liftoff!"]),
    6: "\n".join(f"7 x {number} = {7 * number}" for number in range(1, 11)),
    7: "\n".join(str(number) for number in range(1, 16, 2)),
    8: "Loading........\nDone!",
    9: "\n".join("*" * row for row in range(1, 6)),
    10: "10 multiples of 5 add up to 275",
}
