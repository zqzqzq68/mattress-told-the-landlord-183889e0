"""Funniest One-Line World Prediction for 2030.

Writes exactly one plain-text prediction (125 characters, well under
the 180-character gate) to /output/entry.txt, creating the output
directory first so the program also runs cleanly outside the grader
sandbox. The premise: sleep-tracking mattresses already report how
well you rest, so by 2030 that data quietly reaches your landlord
before any rent negotiation begins.
"""

import os

PREDICTION = (
    "In 2030, your landlord won't ask if you like the place; "
    "your mattress will have already told him you sleep too well to leave."
)


def main() -> None:
    assert 1 <= len(PREDICTION) <= 180, len(PREDICTION)
    assert "\n" not in PREDICTION
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PREDICTION)


if __name__ == "__main__":
    main()
