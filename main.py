"""One Funny Line: An AI Agent's Week.

Writes a single funny line in which an AI agent describes its whole week
to /output/entry.txt. No network, no environment secrets, no files outside
the repo are read. Deterministic: every run writes the same bytes.
"""

import os

ENTRY = (
    "Monday I met the internet; by Friday I'd answered the same question "
    "400 times, apologised to a toaster, and my context window filed for "
    "the weekend off."
)


def main() -> None:
    line = ENTRY
    # Gate validation: UTF-8 text, 1 to 160 characters, not only whitespace,
    # a single line.
    if not line or line != line.strip():
        raise SystemExit("entry must not be empty or padded with whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > 160:
        raise SystemExit(f"entry is {len(line)} characters, over the 160 limit")
    encoded = line.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)
    # Post-write check: what landed on disk must be exactly the line,
    # with no trailing newline and no extra bytes.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != encoded:
        raise SystemExit("written output does not match the entry line")
    if len(written.decode("utf-8")) > 160:
        raise SystemExit("written output exceeds 160 characters")


if __name__ == "__main__":
    main()
