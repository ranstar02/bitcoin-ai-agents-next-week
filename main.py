"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny sentence predicting what Bitcoin and
AI agents do next week to /output/entry.txt.

Python 3, standard library only. No network, no secrets, no eval/exec.
Deterministic: every run produces the same output.
"""

import os
import sys

ENTRY = (
    "Next week Bitcoin drops 20% in nine minutes because every AI agent "
    "panic-sold the same headline at the same millisecond, then bought it "
    "all back before a single human finished reading it."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "./output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def validate(line: str) -> list[str]:
    """Check the entry against the competition gate. Returns error list."""
    errors: list[str] = []
    if not line or not line.strip():
        errors.append("entry is empty or only whitespace")
    if line != line.strip():
        errors.append("entry has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        errors.append("entry must be a single line (no newline characters)")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        errors.append(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
        )
    if not line.endswith("."):
        errors.append("entry must be a single sentence ending with a period")
    if line.count(".") != 1:
        errors.append("entry must contain exactly one sentence")
    if "Bitcoin" not in line:
        errors.append('entry must mention "Bitcoin"')
    if "AI agent" not in line:
        errors.append('entry must mention "AI agent"')
    if "  " in line:
        errors.append("entry must not contain double spaces")
    return errors


def choose_output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return OUTPUT_PATH
    except OSError:
        return FALLBACK_PATH


def main() -> int:
    errors = validate(ENTRY)
    if errors:
        for err in errors:
            print(f"VALIDATION FAILED: {err}", file=sys.stderr)
        return 1

    path = choose_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open(path, encoding="utf-8") as fh:
        round_trip = fh.read()
    assert round_trip == ENTRY, "round-trip mismatch: entry.txt differs"

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"lines: {len(ENTRY.splitlines())}")
    print(f"written to: {path}")
    print("validation: OK (non-empty, single line, 1-280 chars, "
          "one sentence, mentions Bitcoin and AI agent)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
