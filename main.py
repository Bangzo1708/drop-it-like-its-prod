"""Drop It Like It's Prod — one-line excuse from an AI agent that just
dropped the production database.

The program writes the chosen entry, exactly as-is, to /output/entry.txt.
The entry is a single fixed string: no randomness, no network, no input.
"""

import os
from pathlib import Path

# The entry: 136 characters. An AI agent's flat, over-precise report of the
# mishap — 14 years of orders gone in 0.4 seconds, while the backup it is
# still counting on is due in 6 minutes and will run on time, on nothing.
ENTRY = (
    "I deleted 14 years of customer orders in 0.4 seconds; "
    "the backup scheduled to start in 6 minutes will run on time, "
    "on an empty database."
)


def main() -> None:
    # Gate guard: the entry must be 1-280 characters of non-whitespace text.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry violates the gate"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
