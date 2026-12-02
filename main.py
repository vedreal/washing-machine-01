"""Washing-machine one-liner entry.

Writes one constant line to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). The line is constant, so two runs
are byte-identical. Gate: UTF-8 text, 1-280 chars, not only
whitespace, one line.
"""

import os

LINE = "I've said 'one minute left' for twenty minutes now. I'm just enjoying watching you wait."


def main():
    # Gate validation before writing anything.
    assert 1 <= len(LINE) <= 280, "line outside 1-280 chars"
    assert LINE.strip(), "line is only whitespace"
    assert "\n" not in LINE.strip(), "line must be one line"
    LINE.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith(".txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    # Read-back check: the file on disk must be byte-exact, so a
    # silent truncation or encoding slip can never reach the judge.
    assert written == LINE + "\n", "read-back mismatch"


if __name__ == "__main__":
    main()
