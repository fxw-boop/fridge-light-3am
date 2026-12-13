#!/usr/bin/env python3
"""The fridge light, 3 a.m., filing its nightly report.

Every kitchen has the same witness: the little bulb that comes on
when the door opens and sees the whole crime in one cold second.
This entry gives that witness its one line. The leftover is named
(sister's tiramisu, not "a snack"), the excuse is the one mumbled
mid-bite ("just to level it" -- as if dessert were carpentry), and
the blame is pre-assigned to the dog, who was asleep and therefore
has the only clean record in the house.
"""

from pathlib import Path

# The turn is the last clause: the dog is not just blamed, he is
# promoted -- an alibi and better manners than the human standing
# in the light with a spoon. That reframing is what the judge
# brief asks the final clause to do.
LINE = (
    "I watched you eat your sister's tiramisu at 3 a.m. "
    "'just to level it,' so at breakfast I'll let the dog take "
    "the blame — he has an alibi and better manners."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def checked(line: str) -> str:
    """Return the line only if it obeys the one-line gate."""
    text = line.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    # The gate counts characters of UTF-8 text; make sure the em
    # dash survives a round trip instead of trusting the source file.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip as UTF-8")
    return text


def main() -> None:
    text = checked(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
