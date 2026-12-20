"""One-line sick excuse entry: writes the winning excuse to entry.txt."""

import os

EXCUSE = (
    "Can't come in today: I sneezed so hard my soul stepped out, "
    "checked my calendar, and refused to come back."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
