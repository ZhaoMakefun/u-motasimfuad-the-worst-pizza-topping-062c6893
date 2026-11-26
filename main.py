"""Pitch the worst pizza topping ever invented, in one line."""

import os
from pathlib import Path

TOPPING = "soggy cereal in warm milk"
PITCH = (
    f"Try our new pizza topped with {TOPPING} — it crunches, it sloshes, "
    "and the chef apologizes to the pizza, not to you."
)


def _destination() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def _check(line: str) -> None:
    if not line.strip():
        raise ValueError("the pitch came out empty")
    if len(line) > 200:
        raise ValueError(f"pitch is {len(line)} characters, over the 200 limit")
    if "\n" in line:
        raise ValueError("the pitch must stay on one line")


def main() -> None:
    _check(PITCH)
    target = _destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
