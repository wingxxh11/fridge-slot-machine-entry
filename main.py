"""Write the one line about opening the fridge at midnight.

The mechanism is a customs script with a tight bridge: the
speaker declares nothing at the fridge door, then smuggles
four cold meatballs past the roommate who counted them.
The count is the engine: without it, eating is just eating;
with it, every meatball is contraband with a witness tally.
"""

import os

LINE = (
    "At midnight I open the fridge and declare nothing, then "
    "smuggle 4 cold meatballs past the roommate who counted them."
)


def main() -> None:
    assert 90 <= len(LINE.encode("utf-8")) <= 160
    assert "\n" not in LINE
    assert LINE.endswith(".")
    assert len(LINE.split()) == 20
    assert "4 cold meatballs" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
