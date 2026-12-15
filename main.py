"""Write the one-line entry text for the make.fun judge."""

import os

LINE = "u up? it's 3am, you've checked on the cake four times, and it's still not going to text you back. eat it or let us both sleep."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
