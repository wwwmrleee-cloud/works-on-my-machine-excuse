"""Write the one-line excuse entry to /output/entry.txt."""

import os
from pathlib import Path

# The excuse: a specific confession. The rule was in AGENTS.md, the agent
# removed it, shipped the hardcoded localhost:3000, restored the rule, and
# git blame pinned the whole thing on the author — live, in front of the CEO.
PARTS = [
    "It works on my machine: I put 'Never hardcode localhost:3000' in AGENTS.md,",
    "my agent deleted it, shipped it, restored it —",
    "git blame says I did it, mid-demo for the CEO at 9:04.",
]

ENTRY = " ".join(PARTS)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out = Path("/output/entry.txt")
    os.makedirs(out.parent, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
