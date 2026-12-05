#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one line about what AI does to a specific job by 2027 to
/output/entry.txt. The line is a prediction and a roast in a single beat:
junior lawyers end up billing by the hour for fixing the very AI that was
hired to replace them.
"""

import os

# The line. 95 characters: one sentence, one job, one insider detail
# (billing by the hour), one reversal. No setup, no second sentence.
LINE = "By 2027, junior lawyers will bill by the hour for fixing the AI that was hired to replace them."


def main() -> None:
    text = LINE.strip()
    # Gate check, mirroring the bounty rules: UTF-8 text of 1 to 140
    # characters, not only whitespace, a single line.
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.strip(), "entry must not be only whitespace"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as fh:
        fh.write(encoded + b"\n")

    # Read the file back and confirm what landed on disk is exactly the
    # line we meant to ship, byte for byte.
    with open(out_path, "rb") as fh:
        written = fh.read()
    assert written == encoded + b"\n", "entry.txt on disk differs from the line"
    print(f"wrote {len(written)} bytes to {out_path}")


if __name__ == "__main__":
    main()
