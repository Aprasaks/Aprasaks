"""Point the README header at EIDIS's room for the current time in Korea.

Only the README text changes (which image it shows and the caption);
the three room animations in assets/room/ stay as they are.
"""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import os
import re

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
KST = timezone(timedelta(hours=9))

# (start hour, image, caption) — each period runs until the next one starts
PERIODS = [
    (6, "day", "Daytime in EIDIS's room. The records are being collected."),
    (17, "sunset", "Sunset in EIDIS's room. Today's records are being checked."),
    (20, "night", "Night in EIDIS's room. The day's verified records are put away."),
]


def current(now: datetime):
    hour = now.hour
    period = PERIODS[-1]  # before 06:00 it is still night
    for start, name, caption in PERIODS:
        if hour >= start:
            period = (start, name, caption)
    return period


def main():
    now = datetime.now(KST)
    _, name, caption = current(now)
    forced = os.getenv("ROOM", "").strip()  # manual run can pick a room
    for _, n, c in PERIODS:
        if n == forced:
            name, caption = n, c
    block = (
        "<!-- ROOM:START -->\n"
        '<p align="center">\n'
        f'  <img src="./assets/room/{name}.webp" width="100%" alt="{caption}" />\n'
        "</p>\n"
        f'<p align="center"><sub><code>KST · {name.upper()}</code> · {caption}</sub></p>\n'
        "<!-- ROOM:END -->"
    )
    text = README.read_text(encoding="utf-8")
    new = re.sub(r"<!-- ROOM:START -->.*?<!-- ROOM:END -->", block, text, flags=re.S)
    if new != text:
        README.write_text(new, encoding="utf-8")
        print(f"room -> {name}")
    else:
        print(f"room unchanged ({name})")


if __name__ == "__main__":
    main()
