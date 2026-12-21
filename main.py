"""Write the one-line entry to /output/entry.txt.

The line is spoken by a houseplant that has quietly given up: it waited all
spring for the repot it was promised, and has now decided to die where it sits.
"""

import os

LINE = "You said you'd repot me in spring. I've decided to die in this pot."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
