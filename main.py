"""Two Stars, Would Nap Again.

Writes the one-line life review to ``entry.txt`` inside the output
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
Deterministic and offline: no network, no randomness, no clock reads,
so every run produces byte-identical output.
"""

import os
import sys

# The review itself: a two-star verdict whose only praised scenes are naps.
LINE = (
    "★★☆☆☆ — a bold sequel where the hero answers emails, waters one "
    "brave plant, and calls it character development; the nap scenes "
    "alone deserve awards."
)
LIMIT = 200


def validate(line: str) -> str | None:
    """Return an error message if ``line`` breaks the one-line rules."""
    if not line:
        return "line is empty"
    if len(line) > LIMIT:
        return f"line is {len(line)} characters, over the {LIMIT} limit"
    if any(ch in line for ch in "\n\r\t"):
        return "line contains a newline or tab"
    if line != line.strip():
        return "line has leading or trailing whitespace"
    return None


def main() -> int:
    problem = validate(LINE)
    if problem is not None:
        print(f"line invalid: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"wrote entry.txt ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
