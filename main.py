"""One-line cat hotel review: a cat rates its human like a hotel stay."""

import os

LINE = (
    "One star: room service is kibble on the floor, the suite is a "
    "windowsill, and the staff slept through my 4 a.m. concierge "
    "call \u2014 I was the concierge call."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
