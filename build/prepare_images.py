#!/usr/bin/env python3
"""Prepare uploaded photography: python3 build/prepare_images.py (requires Pillow)."""
import io
import json
from pathlib import Path
from PIL import Image, ImageOps
from photos import UPLOADED_PHOTOS

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'assets/img/photos'
MAX_BYTES = 100_000


def save_under_budget(image, path):
    """Save WebP under MAX_BYTES, lowering quality first and then size."""
    while True:
        for quality in (82, 74, 68, 62, 56):
            buffer = io.BytesIO()
            image.save(buffer, 'WEBP', quality=quality, method=6)
            if buffer.tell() <= MAX_BYTES:
                path.write_bytes(buffer.getvalue())
                return image
        image = image.resize((round(image.width * .9), round(image.height * .9)), Image.Resampling.LANCZOS)


def main():
    manifest = {}
    for name, (source, _) in UPLOADED_PHOTOS.items():
        with Image.open(ROOT / 'build/originals' / source) as original:
            image = ImageOps.exif_transpose(original).convert('RGB')
            image.thumbnail((1800, 1800), Image.Resampling.LANCZOS)
            width, height = save_under_budget(image, DEST / f'{name}.webp').size
            small = image.copy()
            small.thumbnail((900, 900), Image.Resampling.LANCZOS)
            small = save_under_budget(small, DEST / f'{name}-sm.webp')
            manifest[name] = {'width': width, 'height': height, 'small_width': small.width}
    # Record the original library too: its images do not all share a 3:2 ratio.
    for path in sorted(DEST.glob('*.webp')):
        if path.stem.endswith('-sm'):
            continue
        with Image.open(path) as full, Image.open(path.with_name(path.stem + '-sm.webp')) as small:
            manifest[path.stem] = {'width': full.width, 'height': full.height, 'small_width': small.width}
    (DEST / 'uploaded.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print(f'Prepared {len(UPLOADED_PHOTOS)} uploads; recorded {len(manifest)} image dimensions.')


if __name__ == '__main__':
    main()
