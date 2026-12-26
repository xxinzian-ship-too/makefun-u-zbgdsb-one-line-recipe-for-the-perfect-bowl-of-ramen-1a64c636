#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen (make.fun entry).

Writes the recipe as a single line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output), after gating it for blankness,
line breaks and the character cap. The write is staged and atomic,
and the finished file is read back for an exact comparison.
"""
import os
import sys
from pathlib import Path

RECIPE = (
    "Simmer chicken stock with ginger, garlic and miso 20 minutes; "
    "cook fresh noodles 2 minutes, add soy, sesame oil, soft egg, "
    "spring onion and chilli crisp last."
)
CAP_CHARS = 200  # competition cap, characters, newline excluded


def problems(line: str) -> list[str]:
    found = []
    if not line.strip():
        found.append("blank")
    if "\n" in line or "\r" in line:
        found.append("multi-line")
    if len(line) > CAP_CHARS:
        found.append(f"{len(line)} chars > {CAP_CHARS}")
    return found


def main() -> int:
    found = problems(RECIPE)
    if found:
        print("gate: " + ", ".join(found), file=sys.stderr)
        return 1
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    temporary = folder / ".entry.tmp"
    temporary.write_text(RECIPE + "\n", encoding="utf-8")
    temporary.chmod(0o644)
    os.replace(temporary, destination)
    if destination.read_text(encoding="utf-8") != RECIPE + "\n":
        print("error: readback mismatch", file=sys.stderr)
        return 1
    print(f"wrote {destination} ({len(RECIPE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
