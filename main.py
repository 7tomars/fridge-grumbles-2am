"""What the Fridge Grumbles at 2 AM — one-line entry.

Writes a single refrigerator complaint (<= 139 characters) to
/output/entry.txt for the make.fun judge.
"""

import os

ENTRY = (
    "It's 2 AM. The baking soda from 2021 has absorbed every odor "
    "in here, including the lie you're about to whisper."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 139
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
