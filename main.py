"""Write the one-line password excuse for this entry."""

import os
from pathlib import Path


# Final line: one changed kitchen object took the typing rhythm with it,
# so the excuse lands on the new kettle's manners.
ENTRY = (
    "Sorry — I memorized it to the rhythm of my old kettle screaming; "
    "the new one just clicks off politely."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
