#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM.

Writes one witty text message (single line, <=160 characters) from an
empty coffee mug begging its human for an afternoon refill.
Stdlib only, deterministic.

Finisher note: the mug does not ask for coffee, it negotiates --
empty since standup, demoted to a ceramic paperweight with
memories, and the alternative is a shared nap through the meeting.
"""

import os

ENTRY = (
    "hi. it's me, your mug. 3pm. empty since standup, "
    "now just a ceramic paperweight with memories. "
    "refill me or we both nap through this meeting."
)


def main() -> None:
    assert "\n" not in ENTRY and len(ENTRY) <= 160
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
