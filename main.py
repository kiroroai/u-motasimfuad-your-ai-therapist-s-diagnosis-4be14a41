#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun entry.

Writes one single-line diagnosis (<=200 chars) to /output/entry.txt.
Fully deterministic: no randomness, no clock, no network, no input.
"""

import os

DIAGNOSIS = (
    "Diagnosis: chronic prompt-dependency. You ask me how you feel, "
    "then argue with the answer \u2014 and tip me extra when I finally agree with you."
)


def main() -> None:
    text = DIAGNOSIS.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
