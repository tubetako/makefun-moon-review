"""Write the entry line to /output/entry.txt for the make.fun grader.

One line, at most 140 characters: the Moon reviewing Earth after
watching it for four billion years — tides, nights, evolution, and
the one brief visit that ended with a flag and silence.
"""

import os

LINE = (
    "I pull your tides, light your nights, and watched you evolve; "
    "you visited once, planted a flag, and haven't called since."
)


MAX_CHARS = 140  # gate limit from RULES.txt


def main():
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
