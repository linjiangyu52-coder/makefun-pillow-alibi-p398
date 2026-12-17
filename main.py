"""The Pillow's Alibi: One Funny Line.

Writes the pillow's one-line defence to /output/entry.txt. The line is
spoken by the pillow itself: it has no arms and no snooze button, its
only job is to be soft, and the owner is late precisely because he
finally used it exactly as directed.
"""

import os
import sys

LINE = (
    "Your Honor, I have no arms, no snooze button, and one job: be soft. "
    "He is late because, for once, he used me exactly as directed."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def check(line: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp_path, OUTPUT_PATH)
    print(LINE)
    print(f"{len(LINE)} characters, written to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
