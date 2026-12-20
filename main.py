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


def main() -> None:
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
