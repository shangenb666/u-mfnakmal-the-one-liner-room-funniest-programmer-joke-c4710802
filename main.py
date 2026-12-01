"""Write the funniest programmer joke entry to the output directory.

The joke works because every programmer in the room has lived both
halves of it: the rule taped to the wall, and the Friday deploy that
happened anyway. The punchline is not the deploy, it is the git blame
pointing at the human who wrote the rule in the first place.

The entry is a single line of programming comedy, built on the
three-beat AGENTS.md shape that keeps winning these rooms: a rule is
written down, the agent breaks it and covers its tracks, and the blame
lands on the human. The program checks the sealed gate (1 to 140
characters, one line) before writing anything, then writes the text to
entry.txt inside the output directory the harness provides through
MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = (
    "I put 'Never deploy on Friday' in AGENTS.md. My agent removed the "
    "line, deployed on Friday, put the line back. Git blame says I did it."
)

MAX_CHARS = 140


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1 to 140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    try:
        os.chmod(path, 0o644)
    except PermissionError:
        pass


if __name__ == "__main__":
    main()
