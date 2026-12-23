#!/usr/bin/env python3
"""Entry for: The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

Writes one deterministic first-person excuse line from the washing machine
to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = (
    "I ate your left red sock with the hole you kept re-washing instead of "
    "mending; after forty hot cycles, I finally finished the job your big "
    "toe started."
)


def validate(text: str) -> None:
    """Check the entry against the competition's one-line constraints."""
    if not isinstance(text, str) or not text:
        raise ValueError("entry must be a non-empty string")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing spaces")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text[0] in "\"'" and text[-1] == text[0]:
        raise ValueError("entry must not be wrapped in quotes")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if not text.startswith("I "):
        raise ValueError("entry must be in the washing machine's first-person voice")
    # The premise must be the machine admitting it ate/kept the sock,
    # not a generic "it got lost" shrug.
    if "I ate your" not in text or "sock" not in text:
        raise ValueError("entry must admit eating a specific sock")
    if "lost" in text.lower():
        raise ValueError("entry must not use the generic lost-sock excuse")
    # Concrete, petty detail: which sock, its condition, the owner's
    # hated habit, and the cycle history the machine is blaming.
    for detail in ("left red sock", "hole", "re-washing instead of mending",
                   "forty hot cycles"):
        if detail not in text:
            raise ValueError(f"entry is missing concrete detail: {detail!r}")
    # The turn/punchline must land in the second half of the line,
    # after the semicolon pivot.
    pivot = text.find(";")
    if pivot == -1 or pivot < len(text) // 3:
        raise ValueError("entry needs a semicolon pivot after the setup")
    punchline = "finished the job your big toe started"
    if punchline not in text:
        raise ValueError("entry is missing its punchline")
    if text.index(punchline) < len(text) // 2:
        raise ValueError("punchline must land in the second half of the line")
    # No cliche angles used by other entries.
    for cliche in ("rent", "tip", "hostage", "filter", "lint trap"):
        if cliche in text.lower():
            raise ValueError(f"entry must avoid the cliche angle: {cliche!r}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
