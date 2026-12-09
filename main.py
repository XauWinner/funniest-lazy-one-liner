"""The Funniest Lazy One-Liner — entry program.

Writes exactly one lazy one-liner (a single line, 1-200 UTF-8
characters, no trailing newline) to /output/entry.txt.

The joke: a smart speaker hired as a motivator gives up after three
pep talks and joins the laziness instead — count (3), an impossible
object (a speaker that sighs, orders pizza and sits on the couch),
three escalating beats, closing on the strongest one.
"""

import os
import sys

JOKE = (
    "I asked my smart speaker to motivate me and after 3 pep talks "
    "it just sighed, ordered pizza, and joined me on the couch."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Enforce the sealed gate: 1-200 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> int:
    text = validate(JOKE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Round-trip check: what landed on disk must pass the gate too.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("entry.txt round-trip mismatch")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
