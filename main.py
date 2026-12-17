"""Cron Job Confessions: one excuse, delivered exactly once (unlike the job)."""

import os

EXCUSE = (
    "In my defense, '* * * * *' looked like five stars, so I gave "
    "your monthly job 43,200 chances to impress you."
)


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    # The gate wants a single line of 1-140 characters; keep the
    # confession honest before it leaves the building.
    assert 1 <= len(EXCUSE) <= 140
    assert "\n" not in EXCUSE
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
