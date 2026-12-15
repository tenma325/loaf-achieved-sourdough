"""Loaf Achieved: a flour-dusted robot's first sourdough.

The picture at the heart of this entry shows a small kitchen robot
standing in front of an oven it clearly does not fully understand,
wearing a proud dusting of flour across its head, arms, and apron.
On the counter beside it sits the result of its first ever bake:
a round sourdough loaf with a deep golden crust and a bold scoring
slash that opened up in the heat exactly the way a baker hopes.
What makes the scene charming is the contrast between the robot's
tidy, mechanical confidence and the joyful mess around it - flour
on the floor, a starter jar bubbling over, and one very lopsided
celebration. This program simply delivers that image, unchanged,
to the output path so the entry can be judged exactly as created.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


def loaf_signature(image_path: Path) -> str:
    """Return a short signature string derived from the image size.

    The signature folds the byte count of the PNG into a compact
    tag, so every distinct bake (file) leaves its own little mark.
    """
    size = image_path.stat().st_size
    return f"loaf-{size // 1024}k-{size % 997:03d}"


# Delivery step: copy the baked image to the judging output path, byte for byte.
def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"{loaf_signature(SOURCE)} -> {OUTPUT} ({SOURCE.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
