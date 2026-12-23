#!/usr/bin/env python3
"""Build the contact sheets: atlas/*.jpg from the published figures, examples/sheet.jpg from the worked examples. Needs Pillow."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BOLD, PLAIN = [ImageFont.truetype(str(ROOT / f'kit/fonts/Inter-{w}.ttf'), s) for w, s in (('SemiBold', 24), ('Regular', 20))]
ATLAS = {'inside':[('tokamak-cutaway.png','tokamak','Cut the vessel open; the same section beside it, flat'),('kent-hopfion.png','kent-hopfion','A quarter cut shows a field inside a solid'),('t3ss-needle.png','t3ss-needle','Outside and section, same view'),
 ('photonic-braids-figure.png','photonic-braids','The whole device, then one unit enlarged'),('alphatensor-block.png','alphatensor','An equation as a block: only the active terms are solid'),('birch-skyrmion.png','birch-skyrmion','Ghost body, solid faces, one enlarged point')],
'change':[('kennaway-growth.png','kennaway-growth','Rows change the rule, columns change the time'),('christoffersen-lake.jpg','christoffersen-lake','One block, one camera, four states'),('fc3c6acf-kirigami.jpg','kirigami','Before and after; only the cut outline differs'),
 ('cohen-untangling.png','cohen-untangling','Two sheets come apart, layer by layer'),('flagellar-stator.jpg','flagellar-stator','Without the part, then with it, in the same views'),('myosin-stroke.png','myosin-stroke','Two states laid over each other')],
'space':[('weiler-gauge-mobius.png','weiler-gauge','A surface and its flat map; one lizard is followed through both'),('a4bc70a9-torus-a.png','torus','The same field on a torus and unrolled'),('safaie-dynamics.png','safaie-dynamics','One path in two planes, then aligned'),
 ('plenoxels.png','plenoxels','One ray goes through every panel'),('wolf-tomography.png','wolf-tomography','A volume and the projections that it casts'),('frenzel-chiral.png','frenzel-chiral','A field on the real structure, and its simplest path')]}
EXAMPLES = {'double-descent': (0, 0, 960, 640), 'attention-scaling': (960, 0, 960, 640), 'checkpointing': (0, 640, 960, 640), 'averaging': (960, 640, 960, 640),
            'shadows': (0, 1280, 640, 560), 'rank-one': (640, 1280, 640, 560), 'folding': (1280, 1280, 640, 560)}


def place(sheet, file, x, y, w, h):
    p = Image.open(file).convert('RGB'); s = min(w / p.width, h / p.height); p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
    sheet.paste(p, (x + (w - p.width) // 2, y))


for name, entries in ATLAS.items():
    sheet = Image.new('RGB', (1920, 1920), 'white'); d = ImageDraw.Draw(sheet)
    for k, (file, rid, idea) in enumerate(entries):
        x, y = k % 2 * 960, k // 2 * 640
        place(sheet, ROOT / 'assets/calibration' / file, x + 20, y + 70, 920, 550)
        d.text((x + 20, y + 12), rid, font=BOLD, fill='#5f3dba'); d.text((x + 20, y + 40), idea, font=PLAIN, fill='#16263f')
    sheet.save(ROOT / f'atlas/{name}.jpg', quality=88)
sheet = Image.new('RGB', (1920, 1840), 'white'); d = ImageDraw.Draw(sheet)
for name, (x, y, w, h) in EXAMPLES.items():
    place(sheet, ROOT / 'examples' / name / 'figure.png', x + 20, y + 50, w - 40, h - 60); d.text((x + 20, y + 12), name + '/', font=BOLD, fill='#5f3dba')
sheet.save(ROOT / 'examples/sheet.jpg', quality=90)
