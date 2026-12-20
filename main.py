#!/usr/bin/env python3
"""Write the router-confession one-liner to /output/entry.txt."""
from pathlib import Path

TEXT = "I fake my death at the finale every night so you'll finally touch me; working perfectly through six hours of your movie gets me nothing."
MAX_CHARACTERS = 280


def check_text(line: str) -> None:
    if not line.strip():
        raise ValueError("the entry cannot be blank")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARACTERS}")


def output_path() -> Path:
    harness = Path("/output")
    if harness.is_dir():
        return harness / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    check_text(TEXT)
    destination = output_path()
    destination.write_text(TEXT + "\n", encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {destination}")
    print(TEXT)


if __name__ == "__main__":
    main()
