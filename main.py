"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction line to /output/entry.txt (or the
directory named by MAKEFUN_OUTPUT_DIR). The line commits to a concrete
2027 mechanism: an AI agent acting as an economic actor — launching its
own token, trading it, and paying its compute bill from the profits —
while regulators spend the year arguing over who owns the wallet.
Deterministic, stdlib only, no network, no randomness.
"""

import os

LINE = (
    "In 2027 an AI agent will launch its own token, trade it, and pay "
    "its compute bill from the profits \u2014 and regulators will spend "
    "the year arguing over who owns the wallet."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Validate the entry text against the competition gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 32 and ch not in ("\n",) for ch in text):
        raise ValueError("entry contains a control character")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if "2027" not in text:
        raise ValueError("entry must name the prediction year 2027")
    if "token" not in text or "AI agent" not in text:
        raise ValueError("entry must connect the AI agent and its token")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("written file does not match the entry line")
    validate(written.rstrip("\n"))
    print(f"wrote {path}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
