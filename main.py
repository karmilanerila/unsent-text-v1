#!/usr/bin/env python3
"""Write one unsent text message to entry.txt.

The bounty gate accepts UTF-8 text of 1 to 240 characters and the
brief asks for a single sentence that stands alone as the message
itself, with no explanation and no second sentence. Standard
library only, no network access.
"""

import os

MESSAGE = (
    "come home whenever, your key still works and "
    "I never changed the wifi password either."
)


def check_message(message: str) -> None:
    """Enforce the gate and the one-sentence brief before writing."""
    if not 1 <= len(message) <= 240:
        raise ValueError("message outside the 1-240 character gate")
    if "\n" in message or not message.strip():
        raise ValueError("message must be one non-blank line")
    if message.count(".") != 1 or not message.endswith("."):
        raise ValueError("message must be exactly one sentence")


def main() -> None:
    check_message(MESSAGE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
