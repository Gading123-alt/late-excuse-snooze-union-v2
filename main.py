"""Write the one-line late excuse to the grader output directory."""

import os

# 173 of 200 characters: proud driver, verbatim quote, March turn.
ENTRY = (
    "The 7:40 bus driver recognized me, asked 'the usual?', and proudly "
    "delivered me to my old office across town. I have worked from home "
    "since March, so we both just sat there."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
