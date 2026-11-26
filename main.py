"""One Line, One Laugh — make.fun entry.

The program writes a single original funny line (at most 200 characters)
to /output/entry.txt, where the house judge reads it.
"""

import os

# One original line. The joke: a neglected houseplant owner, escalated
# one step past reasonable — the plants cope the way people do.
JOKE = (
    "I promised my plants I'd water them Monday. "
    "It's Thursday, and they've started a support group without me."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> str:
    """Write the line to the grader's output path and return it."""
    if len(JOKE) > 200 or not JOKE.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    return JOKE


if __name__ == "__main__":
    print(write_entry())
