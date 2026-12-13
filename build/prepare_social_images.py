"""Build 1200 × 630 JPEG social previews from the site's existing photography.

Requires Pillow. Run from any directory with python3 build/prepare_social_images.py.
"""
from pathlib import Path

from PIL import Image, ImageOps

from build import ALT, SOCIAL_PHOTOS, ROOT


def main():
    source = Path(ROOT, "assets/img/photos")
    destination = Path(ROOT, "assets/img/social")
    destination.mkdir(parents=True, exist_ok=True)
    for photo in sorted(set(SOCIAL_PHOTOS.values())):
        assert photo in ALT, photo
        with Image.open(source / f"{photo}.webp") as image:
            crop = ImageOps.fit(image.convert("RGB"), (1200, 630), Image.Resampling.LANCZOS)
            crop.save(destination / f"{photo}.jpg", quality=84, optimize=True)


if __name__ == "__main__":
    main()
