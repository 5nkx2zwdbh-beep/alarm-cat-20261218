#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat.

One funny picture, no captions and no text of any kind: a tiny
exhausted alarm clock with arms ringing, waving flags, splashing
a thimble of water and blowing a trumpet at a huge orange cat
asleep on a pillow, one paw over its ear, completely unbothered.
entry.jpg was generated whole with Nano Banana 3 on 2026-12-18
and viewed before entry: the clock's despair and the cat's bliss
read instantly, and there is no lettering anywhere in frame.
Hand-written wrapper 2026-12-18.
The paw over the ear is the whole review of the alarm clock.
"""
import os
import shutil
from pathlib import Path


def load_picture():
    picture = Path(__file__).resolve().parent / "entry.jpg"
    data = picture.read_bytes()
    assert data[:2] == b"\xff\xd8", "real JPEG"
    assert len(data) > 100000, "full picture, no thumbnail"
    return picture


def main():
    picture = load_picture()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(picture, out / "entry.jpg")
    print("alarm-cat entry.jpg written:", picture.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
