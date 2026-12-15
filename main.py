"""Write the one-line entry for the tiny-holiday bounty.

The program is intentionally deterministic: it emits the same UTF-8
line on every run and checks the competition's size limit first.
"""

import os
from pathlib import Path


ENTRY = (
    "National Second-Chair Day: drape your coat on the spare chair, "
    "make tea for nobody, and rest in the one seat that asks nothing of you."
)
MAX_CHARACTERS = 140


def validate(entry: str) -> None:
    """Fail locally if the line ever drifts outside the gate."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character limit")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
