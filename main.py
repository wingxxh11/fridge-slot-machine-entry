"""Write the one line about opening the fridge at midnight.

The mechanism is a slot machine: reopening the fridge at midnight is
pulling the lever a third time, and the condiments are reels that
refuse to line up into a rotisserie-chicken jackpot. Only this scene
has both the repeated pull and the unchanged condiments. 114 bytes,
18 words, one line, ending with a period.
"""

import os

LINE = (
    "I open the fridge at midnight like a slot machine: 3rd pull, "
    "same condiments, still no rotisserie-chicken jackpot."
)


def main() -> None:
    assert 90 <= len(LINE.encode("utf-8")) <= 160
    assert "\n" not in LINE
    assert LINE.endswith(".")
    assert len(LINE.split()) == 18
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
