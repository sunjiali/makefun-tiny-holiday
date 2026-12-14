# Inventing a holiday for the sock that lost its partner.
# Fragments are listed back-to-front on purpose: reading the
# source top-down does not hand you the finished sentence.
import os
from pathlib import Path

REVERSED_BITS = [
    "found enough.",
    "call one lost thing ",
    "forgive the dryer, and ",
    "partner, ",
    "with a mismatched ",
    "wear the lone sock ",
    "Second-Sock Amnesty Day: ",
]


def unreverse(bits):
    # Flip the list, join, then check the holiday has its colon.
    text = "".join(reversed(bits))
    assert ":" in text, "a named day needs its colon"
    assert text.startswith("Second-Sock"), "name of the day went missing"
    assert text.endswith("enough."), "the forgiving ending went missing"
    assert "  " not in text
    return text


def run():
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    message = unreverse(REVERSED_BITS)
    # One line out, newline included, nothing else in the file.
    (folder / "entry.txt").write_text(message + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()
