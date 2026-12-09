"""Best Excuse Wins — make.fun entry.

Writes the single-sentence excuse to entry.txt in MAKEFUN_OUTPUT_DIR.
Reads MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR (defaults /input / /output).
"""

import os
import sys

ENTRY = "My deadline missed me first \u2014 I spent 6 hours fixing a bug in code I deleted last Tuesday."


def validate_one_sentence(text: str) -> None:
    """The bounty requires exactly one sentence: one terminal '.' and no
    other sentence-ending punctuation inside the line."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry line is empty")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")
    if any(ch in stripped[:-1] for ch in "?!"):
        raise ValueError("entry must not contain '?' or '!' before the final '.'")


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The entry is a single fixed line; input_dir is honoured by existing
    # (no input files are required for this bounty).
    _ = input_dir
    validate_one_sentence(ENTRY)
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify what was written is byte-identical to the entry line.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("entry.txt content does not match the entry line")
    print(f"Wrote {out_path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
