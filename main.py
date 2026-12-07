"""One-line roast of overhyped AI agents.

Entry for make.fun's "Best One-Line Roast of AI Agents Wins" bounty: a
program that writes exactly one roast line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt). The gate allows 1-160 characters, so the line is
checked here in both characters and UTF-8 bytes — bytes matter twice over,
because the bounty breaks exact ties on Judge win rate by smaller file size.
The line itself is a single sentence: the "replaced employee" hype collapses
into a subscription that costs the same salary, and the replaced human is
hired back to supervise the agent that replaced them.
"""

import os
from pathlib import Path

MAX_CHARS = 160

LINE = "It replaced the employee, kept the salary as a subscription, and hired the employee back to supervise it."


def validate(line: str) -> bytes:
    """Return the line as UTF-8 bytes, enforcing the bounty gate."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    encoded = line.encode("utf-8")
    if len(encoded) > MAX_CHARS:
        raise ValueError(f"line is {len(encoded)} bytes, gate allows 1-{MAX_CHARS}")
    return encoded


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(validate(LINE))


if __name__ == "__main__":
    main()
