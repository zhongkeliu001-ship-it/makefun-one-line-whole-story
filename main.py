#!/usr/bin/env python3
"""One Line, One Whole Story - make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt:
a character (a grieving daughter), a turn (the plant finally blooms),
and an ending that lands (she has stopped counting the days since the
funeral - the year of watering was grief, and the bloom marks healing).

Deterministic: standard library only, fixed text, no input, no network.
"""

import os

# Why this one line works: grief here is kept alive by a small daily
# ritual, not by a date on a calendar. Watering the plant is how the
# daughter keeps her mother close; when it blooms, the ritual quietly
# ends on its own, and she notices the healing only after it has
# already happened - the surprise is the story's turn.

STORY = (
    "For a year she watered the plant her mother left behind, "
    "and the morning it finally bloomed, she realised she had "
    "stopped counting the days since the funeral."
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 240, f"story must be 1-240 chars, got {len(text)}"
    assert text.strip(), "story must not be only whitespace"
    # Grader path first; fall back to a local ./output dir for local runs.
    for path in ("/output/entry.txt", os.path.join(os.path.dirname(__file__), "output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"wrote {len(text)} chars to {path}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()
