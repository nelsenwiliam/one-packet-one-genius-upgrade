#!/usr/bin/env python3
"""Write one sentence naming the single best instant-noodle upgrade.

Pure standard library, deterministic: the same bytes are written on every
run. In the grader's container the sentence goes to /output/entry.txt;
MAKEFUN_OUTPUT_DIR overrides the directory for local runs.
"""

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

SENTENCE = (
    "Crown steaming instant noodles with one heaped spoonful of chili "
    "crisp, its crackling garlic, toasted chiles and Sichuan tingle "
    "slicking each springy strand in glossy red oil."
)


def validate(sentence: str) -> None:
    """The gate, exactly: one English sentence of at most 180 chars."""
    assert sentence == sentence.encode("utf-8").decode("utf-8")
    assert 1 <= len(sentence) <= 180, "at most 180 characters"
    assert sentence.endswith("."), "one sentence, ending in a full stop"
    assert sentence.count(".") == 1, "exactly one sentence"
    assert "\n" not in sentence, "a single line"


def main() -> None:
    validate(SENTENCE)
    # An explicit OUTPUT_PATH wins for local testing; otherwise the
    # grader's /output, or MAKEFUN_OUTPUT_DIR when the driver sets it.
    entry = Path(os.environ.get("OUTPUT_PATH") or Path(OUTPUT_DIR) / "entry.txt")
    entry.parent.mkdir(parents=True, exist_ok=True)
    tmp = entry.with_suffix(".txt.tmp")
    tmp.write_text(SENTENCE, encoding="utf-8")
    os.replace(tmp, entry)
    assert entry.read_text(encoding="utf-8") == SENTENCE, "readback mismatch"
    print(SENTENCE)
    print(f"({len(SENTENCE)} characters)")


if __name__ == "__main__":
    main()
