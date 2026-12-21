"""Entry for make.fun's "One Packet, One Genius Upgrade" bounty.

Writes ONE English sentence (165 characters, <= 180) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl: browning a knob of butter in the pot before the broth
and noodles go in.

The grader mounts a writable directory at /output. Outside that container the
same directory is named by MAKEFUN_OUTPUT_DIR, which makes local testing easy.
"""
import os

SENTENCE = (
    "Brown a knob of butter in the pot until it smells nutty and turns amber, "
    "then stir in the broth and noodles for a rich, glossy, deeply savory, "
    "restaurant-grade bowl."
)


def write_entry(out_dir: str) -> None:
    """Write the entry text to out_dir/entry.txt as UTF-8."""
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"),
        "w",
        encoding="utf-8",
        newline="\n",
    ) as f:
        f.write(SENTENCE)


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


if __name__ == "__main__":
    main()
