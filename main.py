"""Emit the fridge's 3am text as this entry's one judged line."""

from os import environ, makedirs
from os.path import join

# Dry, needy, and observant: the fridge has seen the 3am door-openings.
MESSAGE = (
    "u up? it's 3am, you've checked on the cake four times, "
    "and it's still not going to text you back. "
    "eat it or let us both sleep."
)


def write_entry():
    target_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(target_dir, exist_ok=True)
    destination = join(target_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    write_entry()
