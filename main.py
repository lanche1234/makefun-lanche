# Writes the entry text for make.fun's "What the Fridge Grumbles at 2 AM" bounty.
# The grader mounts a writable directory at /output; outside its container it names
# the same directory in MAKEFUN_OUTPUT_DIR.
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
LINE = "It's 2 a.m. You're eating Mom's birthday cake with your fingers. I'm keeping the evidence cold until she wakes up."


def write_entry(out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry(OUTPUT_DIR)
