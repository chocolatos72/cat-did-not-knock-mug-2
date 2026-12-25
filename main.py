"""The cat clearly did not knock over that mug.

Entry program for the make.fun cat mug bounty: it places the
shipped square picture where the judge expects to find it. A
tabby house cat sits calmly on a wooden floor beside a freshly
knocked-over coffee mug, coffee spilled across the boards and
paw prints leading away, staring at the camera with huge,
completely innocent eyes. It was never anywhere near the mug.
"""

from os import environ
from pathlib import Path
from shutil import copyfile


def deliver_picture() -> Path:
    picture = Path(__file__).resolve().with_name("mug.jpg")
    destination_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    copyfile(picture, destination)
    return destination


if __name__ == "__main__":
    deliver_picture()
