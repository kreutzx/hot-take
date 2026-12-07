"""Hot Take - make.fun entry.

Board: Hot Take
Slug: u-pucuys-hot-take-adf310bb

The brief asks for one unhedged sentence, 1 to 199 characters: the most
controversial but true take on AI coding agents. The claim here is
specific and defensible: agents did not speed up the juniors who prompt
them; they quietly converted senior engineers into full-time reviewers
of code that compiles, passes a glance, and is still wrong. The reversal
sits in the final clause - the productivity landed on the wrong desk,
and the review queue is where it went to be paid for twice.
"""

import os

ENTRY_TEXT = "AI coding agents never made junior engineers faster; they made senior engineers into full-time proofreaders of confident, compiling nonsense."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
