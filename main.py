"""Last Slice, One Line — entry writer.

Writes one original line, in the voice of the last slice of pizza
left in the box that nobody took, to /output/entry.txt.
The line stays within the 140-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "I survived the cheese pull and four 'no, I'm stuffed' speeches "
    "just to have the lid shut on me like a tiny cardboard coffin."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), "entry violates the gate"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
