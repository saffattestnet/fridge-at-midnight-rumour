"""Fridge at midnight entry: writes the one-sentence joke.

Two beats: staring at unchanged leftovers as if they might perform a new
trick, then the midnight logic that cheese eaten standing in the fridge
light is not a meal at all, merely a rumour.
"""

import os

LINE = (
    "Opening the fridge at midnight, I stare at the same leftovers like "
    "they might have learned a new trick, then eat cheese in the door "
    "light so it counts as a rumour, not a meal."
)


def main() -> None:
    assert len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, so write the line
    # exactly as it should be judged.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
