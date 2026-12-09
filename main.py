#!/usr/bin/env python3
"""The Brutally Honest One-Line Startup Pitch.

Writes one brutally honest single-sentence startup pitch to the output file.
Default output path: /output/entry.txt
Override with argv[1] or the ENTRY_OUTPUT environment variable (for local tests).
"""

import os
import sys
from pathlib import Path

PITCH = (
    "We charge $12 a month to cancel the subscriptions you forgot, "
    "and we bury our own cancel button because 40% of you forgetting us is the margin."
)


def main() -> int:
    if len(sys.argv) > 1:
        out_path = Path(sys.argv[1])
    else:
        out_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(PITCH, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
