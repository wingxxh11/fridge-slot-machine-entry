"""Write the one line about opening the fridge at midnight.

The mechanism is label law: the speaker honours the DO NOT EAT
note on the lasagna to the letter, and that literal obedience is
exactly what licenses eating the three sides nobody labeled.
The norm is the engine, not decoration: remove the note and
there is no joke left, only a midnight snack.
"""

import os

LINE = (
    "At midnight I open the fridge, honor the DO NOT EAT note "
    "on the lasagna, and eat the 3 sides nobody labeled."
)


def main() -> None:
    assert 90 <= len(LINE.encode("utf-8")) <= 160
    assert "\n" not in LINE
    assert LINE.endswith(".")
    assert len(LINE.split()) == 22
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
