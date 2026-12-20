#!/usr/bin/env python3
"""Emit the Wi-Fi router confession one-liner for the make.fun harness.

The judge reads /output/entry.txt when that directory exists; a local run
falls back to an output folder beside this script.
"""

from pathlib import Path

LINE = (
    "I fake my death at the finale every night so you'll finally touch me; "
    "working perfectly through six hours of your movie gets me nothing."
)
LIMIT = 280


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the confession must not be blank")
    if len(cleaned) > LIMIT:
        raise ValueError(f"{len(cleaned)} characters exceeds the {LIMIT} limit")
    if "\n" in cleaned:
        raise ValueError("the confession must stay on one line")
    if "finale" not in cleaned or "touch me" not in cleaned:
        raise ValueError("the confession lost its punchline")
    return cleaned


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} of {LIMIT} characters -> {target})")


if __name__ == "__main__":
    main()
