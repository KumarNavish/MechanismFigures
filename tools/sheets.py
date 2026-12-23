#!/usr/bin/env python3
"""Build the contact sheets: atlas/*.jpg from the published figures and the landmarks, examples/sheet.jpg from the worked examples. Needs Pillow."""
import json
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BOLD, PLAIN, IDEA, HOW = [ImageFont.truetype(str(ROOT / f'kit/fonts/Inter-{w}.ttf'), s) for w, s in (('SemiBold', 24), ('Regular', 20), ('SemiBold', 20), ('Regular', 17))]
ATLAS = {'inside':[('tokamak-cutaway.png','tokamak','Cut the vessel open; the same section beside it, flat'),('kent-hopfion.png','kent-hopfion','A quarter cut shows a field inside a solid'),('t3ss-needle.png','t3ss-needle','Outside and section, same view'),
 ('photonic-braids-figure.png','photonic-braids','The whole device, then one unit enlarged'),('alphatensor-block.png','alphatensor','An equation as a block: only the active terms are solid'),('birch-skyrmion.png','birch-skyrmion','Ghost body, solid faces, one enlarged point')],
'change':[('kennaway-growth.png','kennaway-growth','Rows change the rule, columns change the time'),('christoffersen-lake.jpg','christoffersen-lake','One block, one camera, four states'),('fc3c6acf-kirigami.jpg','kirigami','Before and after; only the cut outline differs'),
 ('cohen-untangling.png','cohen-untangling','Two sheets come apart, layer by layer'),('flagellar-stator.jpg','flagellar-stator','Without the part, then with it, in the same views'),('myosin-stroke.png','myosin-stroke','Two states laid over each other')],
'space':[('weiler-gauge-mobius.png','weiler-gauge','A surface and its flat map; one lizard is followed through both'),('a4bc70a9-torus-a.png','torus','The same field on a torus and unrolled'),('safaie-dynamics.png','safaie-dynamics','One path in two planes, then aligned'),
 ('plenoxels.png','plenoxels','One ray goes through every panel'),('wolf-tomography.png','wolf-tomography','A volume and the projections that it casts'),('frenzel-chiral.png','frenzel-chiral','A field on the real structure, and its simplest path')]}
EXAMPLES = {'where-it-rests': 'No run stops where the theory says that none can', 'momentum-plateau': 'Each pixel is a run; the problem is a bar that must fit', 'adam-spike': 'The outcome above its hidden cause, and the moment', 'way-round': 'The measured loss as a surface, two routes on it',
 'mirror': 'The geometry, then the law in the same colours', 'signal-escapes': 'One eigenvalue leaves the crowd, and the signal appears', 'pin-lock': 'A device cut open: working, and stuck for one reason'}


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
marks = json.loads((ROOT / 'atlas/landmarks/landmarks.json').read_text())
sheet = Image.new('RGB', (2000, len(marks) // 4 * 490), 'white'); d = ImageDraw.Draw(sheet)
for k, m in enumerate(marks):
    x, y = k % 4 * 500 + 15, k // 4 * 490 + 10
    d.text((x, y), textwrap.fill(m['idea'], 42), font=IDEA, fill='#5f3dba', spacing=3)
    place(sheet, ROOT / f'atlas/landmarks/{m["id"]}.jpg', x, y + 75, 470, 300)
    d.text((x, y + 390), textwrap.fill(m['how'], 50), font=HOW, fill='#16263f', spacing=3)
sheet.save(ROOT / 'atlas/landmarks.jpg', quality=90)
marks = json.loads((ROOT / 'atlas/optimisation/optimisation.json').read_text())
sheet = Image.new('RGB', (2000, -(-len(marks) // 3) * 520), 'white'); d = ImageDraw.Draw(sheet)
for k, m in enumerate(marks):
    x, y = k % 3 * 667 + 15, k // 3 * 520 + 10
    d.text((x, y), textwrap.fill(m['idea'], 54), font=IDEA, fill='#5f3dba', spacing=3)
    place(sheet, ROOT / f'atlas/optimisation/{m["id"]}.jpg', x, y + 62, 637, 300)
    d.text((x, y + 374), textwrap.fill('Theory: ' + m['theory'], 74), font=HOW, fill='#16263f', spacing=3)
    d.text((x, y + 434), textwrap.fill('Practice: ' + m['practice'], 74), font=HOW, fill='#0b6e6e', spacing=3)
sheet.save(ROOT / 'atlas/optimisation.jpg', quality=90)
every = json.loads((ROOT / 'atlas/contours/contours.json').read_text())
for name, marks in (('contours', every[:12]), ('contours-more', every[12:])):
    sheet = Image.new('RGB', (2000, -(-len(marks) // 3) * 540), 'white'); d = ImageDraw.Draw(sheet)
    for k, m in enumerate(marks):
        x, y = k % 3 * 667 + 15, k // 3 * 540 + 10
        d.text((x, y), textwrap.fill(m['idea'], 54), font=IDEA, fill='#5f3dba', spacing=3)
        place(sheet, ROOT / f'atlas/contours/{m["id"]}.jpg', x, y + 62, 637, 300)
        d.text((x, y + 374), textwrap.fill(m['see'], 74), font=HOW, fill='#16263f', spacing=3)
        d.text((x, y + 454), textwrap.fill('How: ' + m['how'], 74), font=HOW, fill='#0b6e6e', spacing=3)
    sheet.save(ROOT / f'atlas/{name}.jpg', quality=90)
sheet = Image.new('RGB', (2000, -(-len(EXAMPLES) // 2) * 440), 'white'); d = ImageDraw.Draw(sheet)
for k, (name, idea) in enumerate(EXAMPLES.items()):
    x, y = k % 2 * 1000, k // 2 * 440
    place(sheet, ROOT / 'examples' / name / 'figure.png', x + 20, y + 66, 960, 360); d.text((x + 20, y + 8), name + '/', font=BOLD, fill='#5f3dba'); d.text((x + 20, y + 38), idea, font=PLAIN, fill='#16263f')
sheet.save(ROOT / 'examples/sheet.jpg', quality=90)
