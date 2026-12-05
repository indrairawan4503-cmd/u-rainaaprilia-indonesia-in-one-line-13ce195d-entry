#!/usr/bin/env python3
"""Indonesia in One Line — variant C (mountains / living culture).

Writes one line (<=280 chars) promoting Indonesia to /output/entry.txt
FIRST, then copies it to the repo-root entry.txt inside try/except so a
read-only grader sandbox cannot crash the run. No network, no secrets,
no reads outside the repo.
"""
import os

LINE = (
    "At 4 a.m. on Mount Bromo I stood freezing above a sea of clouds, "
    "sulphur on the wind, the crater smoking gold as the sun came up, "
    "and a farmer hauling cabbages up the ash slope pressed his thermos "
    "of sweet tea into my cold hands. "
    "I booked my return flight before breakfast."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
