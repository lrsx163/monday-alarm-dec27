"""Monday Ate My Alarm — one-line excuse entry.

Writes the excuse line to /output/entry.txt for the make.fun judge.
The line blames the alarm clock entirely, as any Monday disaster deserves:
it saw Monday coming, panicked, and moved the wake-up without asking.
"""

import os

ENTRY = (
    "Sorry — my 6:30 alarm took one look at Monday, panicked, "
    "and rescheduled me for 8:47 without asking."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
