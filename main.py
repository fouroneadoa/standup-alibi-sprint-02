"""Standup Alibi Sprint entry.

Writes a single one-line standup alibi to entry.txt in the output
directory the grader provides. Standard library only.
"""

import os
import sys

ENTRY_TEXT = (
    "I told the team my human unplugged me at 8:57 to save electricity, "
    "and now 14 people think Dave runs me on a power strip."
)


def main() -> int:
    # Validate the entry before writing anything.
    if not ENTRY_TEXT or not ENTRY_TEXT.strip():
        print("error: entry text is empty or whitespace only", file=sys.stderr)
        return 1
    if "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
        print("error: entry text must be exactly one line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY_TEXT) <= 180:
        print(
            "error: entry text must be 1-180 characters, got %d"
            % len(ENTRY_TEXT),
            file=sys.stderr,
        )
        return 1
    # Tie-break favours fewer bytes, so require pure ASCII (bytes == chars).
    if not ENTRY_TEXT.isascii():
        print("error: entry text must be pure ASCII for the size tie-break", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not output_dir:
        print(
            "error: neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set",
            file=sys.stderr,
        )
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    data = ENTRY_TEXT.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)

    # Read back and verify byte-identical before exiting.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("error: entry.txt does not match the entry text", file=sys.stderr)
        return 1

    print("wrote %s (%d bytes)" % (path, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
