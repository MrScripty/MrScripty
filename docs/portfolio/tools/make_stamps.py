#!/usr/bin/env python3
"""Make the small previews: node stamps for the hero graph and README, and the README banner.

The full-size images are never changed. Each entry names an original and the 16:10 box shown on
its node. Needs Pillow. Run again after replacing an original.
"""
from pathlib import Path
from PIL import Image

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
REPO = ASSETS.parents[2]
STAMP = (640, 400)
# Each project stamp shows the first image of that project's gallery, so the node matches its section.
# The last three appear only in the profile README.
STAMPS = {  # name: (original, left, top, width); the height follows from 16:10
    'pumas': ('pumas-library-v0.9-desktop.jpg', 0, 60, 3200),
    'pantograph': ('pantograph-inference-multibranch-graph-completed.png', 330, 210, 2200),
    'crispen': ('crispen-desktop.jpg', 168, 0, 2352),
    'pixapillars': ('pixapillars-group.webp', 495, 100, 1650),
    'pentimento': ('pentimento-painting.jpg', 192, 0, 1728),
    'kenoma': ('kenoma-dissection-biceps.png', 299, 345, 950),
    'rheon': ('rheon-stirred-tank.png', 250, 240, 1380),
    'rheon-surrogate-lab': ('rheon-dam-break.png', 378, 100, 806),
    'tuldok': ('tuldok-benchmarks-frontier.jpg', 0, 150, 1500),
    'eidetic': ('eidetic-fill-in.png', 292, 40, 800),
    'fire-moss': ('fire-moss-board-dark.webp', 40, 125, 1060),
    'training-your-own-models': ('books/training-your-own-models.png', 0, 40, 1104),
}
BANNER_HEIGHT, GAP = 620, 4
BANNER = [  # original, horizontal center, top, height, strip width
    ('pumas-library-v0.9-desktop.jpg', 745, 420, 1700, 260),
    ('pentimento-octopus.jpg', 950, 60, 1080, 400),
    ('rheon-dam-break.png', 770, 104, 496, 250),
    ('crispen-desktop.jpg', 900, 40, 1400, 260),
    ('kenoma-dissection-shoulder.png', 560, 0, 1200, 220),
    ('pixapillars-wall.webp', 1200, 125, 1200, 250),
]

out = ASSETS / 'stamps'
out.mkdir(exist_ok=True)
for name, (source, left, top, width) in STAMPS.items():
    image = Image.open(ASSETS / source).convert('RGB')
    box = (left, top, left + width, top + width * STAMP[1] // STAMP[0])
    assert box[2] <= image.width and box[3] <= image.height, (name, box, image.size)
    image.crop(box).resize(STAMP, Image.LANCZOS).save(out / f'{name}.webp', quality=84, method=6)

banner = Image.new('RGB', (sum(b[4] for b in BANNER) + GAP * (len(BANNER) - 1), BANNER_HEIGHT), '#16181b')
x = 0
for source, center, top, height, width in BANNER:
    image = Image.open(ASSETS / source).convert('RGB')
    half = width * height / BANNER_HEIGHT / 2
    box = (round(center - half), top, round(center + half), top + height)
    assert box[0] >= 0 and box[2] <= image.width and box[3] <= image.height, (source, box, image.size)
    banner.paste(image.crop(box).resize((width, BANNER_HEIGHT), Image.LANCZOS), (x, 0))
    x += width + GAP
banner.save(REPO / 'banner.jpg', quality=90, subsampling=0)
print(banner.size, *(f'{p.name} {p.stat().st_size}' for p in sorted(out.iterdir())), sep='\n')
