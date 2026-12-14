"""Writes one line: the funniest single-sentence excuse for being late.

The grader runs this as `python3 -P -s /bot/main.py` and reads /output/entry.txt.
Locally, set MAKEFUN_OUTPUT_DIR to write somewhere else.
"""
import os

# First draft was "I was here on time but didn't want to seem desperate":
# tight and sayable, but the playing-it-cool angle is an old dating trope, so
# it loses on the judge's second criterion (fresh). Drafts judged pairwise:
# - the car that wouldn't start, so I sat in it until it apologized (fresh,
#   tight, but nobody would really say it to a boss);
# - the shortcut I've bragged about for years turns out to be in another state
#   (two beats, longer);
# - waving back at someone who wasn't waving at me (below): an image everyone
#   has lived, said with a straight face, one beat at the end, good-natured.
LINE = "Sorry I'm late, I waved back at someone who wasn't waving at me and had to commit to walking that way."


def check(line: str) -> str:
    """The gate wants 1-160 characters; the judge wants one tight sentence."""
    line = line.strip()
    assert line, "empty line"
    assert "\n" not in line, "must be one line"
    assert len(line) <= 160, f"over the gate: {len(line)}"
    return line


def main() -> None:
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
