#!/usr/bin/env python3
"""Write one polite line to /output/entry.txt."""

import os

LINE = (
    "Please forgive me, dear team: I deleted the entire production "
    "database by mistake. I have made tea, brought biscuits, and will "
    "stay all night beside you rebuilding it, row by row."
)


def main() -> None:
    text = LINE.strip()
    if not text or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-blank line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    text.encode("utf-8")  # raises if not encodable

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass  # pre-created by the grader, possibly owned by someone else
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
