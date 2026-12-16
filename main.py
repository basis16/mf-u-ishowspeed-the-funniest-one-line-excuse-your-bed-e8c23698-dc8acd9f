#!/usr/bin/env python3
"""Write the one-line bed excuse entry to entry.txt.

Dependency-free and deterministic: no network, no randomness.
The output directory is /output by default and can be overridden
with the MAKEFUN_OUTPUT_DIR environment variable (used for local tests).
"""

import os
from pathlib import Path

ENTRY = (
    "I spent eight hours warming this exact dent for you; "
    "get up now and the cat inherits it - I've already told him."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
