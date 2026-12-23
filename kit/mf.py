"""Lay out a mechanism figure: ray-traced scenes from mf.hpp, vector labels on them, and flat plots beside them.

    import sys; sys.path.insert(0, "<repo>/kit"); import mf
    fig = mf.Figure(180, 90)                       # mm on the page
    a = fig.scene("scene.cpp", "valley", x=0, y=8) # compiles and renders when the code changed; x, y from the top left
    a.label("bottom", "lowest loss", dx=8, dy=6)   # a point that the C++ code named with s.mark("bottom", ...)
    ax = fig.plot(120, 12, 55, 40)                 # a matplotlib axes, already styled
    fig.save("figure")                             # figure.pdf, figure.png, figure-review.png and a printed check

Command line:  python3 mf.py sketch ideas.cpp      # fast draft of every scene in the file, side by side: ideas.png
               python3 mf.py turn scene.cpp name  # one scene from nine directions: name-turn.png
Needs g++ or clang++ (C++20), and Python with matplotlib, numpy and pillow. Set CXX to choose the compiler.
"""
import hashlib, json, os, re, subprocess, sys, textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch
from PIL import Image

KIT = Path(__file__).resolve().parent
INK, CONTEXT, QUIET, BLUE, ORANGE = "#16263f", "#cfe1f5", "#e8f1fb", "#2b6fdb", "#ee7b1f"
GREEN, RED, VIOLET, GOLD = "#1f9d72", "#d03a2f", "#5f3dba", "#e0ac1b"
SKY, PEACH, MINT, ROSE, LILAC, SAND = "#a9cdf7", "#ffd0a6", "#a8e6cf", "#f9bcb4", "#cdbcf2", "#fbe6a6"
SOFT = "#4c6690"                                   # secondary text and axes
TEXT = {BLUE: "#1f5cc0", ORANGE: "#b9540a", GREEN: "#12795a", GOLD: "#8d6a00", CONTEXT: SOFT}  # the same hue, readable as text
PT = 25.4 / 72                                     # points to mm

for f in (KIT / "fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(str(f))
_have = {f.name for f in font_manager.fontManager.ttflist}
FONT = next((f for f in ("Inter MF", "Inter", "Helvetica Neue", "Helvetica", "Arial", "Liberation Sans") if f in _have), "DejaVu Sans")
plt.rcParams.update({"font.family": FONT, "font.size": 7.5, "mathtext.fontset": "custom", "mathtext.rm": FONT, "mathtext.it": f"{FONT}:italic",
    "mathtext.bf": f"{FONT}:bold", "mathtext.cal": FONT, "mathtext.sf": FONT, "mathtext.tt": FONT, "text.color": INK, "axes.edgecolor": SOFT, "axes.labelcolor": INK, "xtick.color": SOFT, "ytick.color": SOFT,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 2.2, "ytick.major.size": 2.2,
    "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 1.4, "legend.frameon": False, "pdf.fonttype": 42, "svg.fonttype": "none"})


def render(cpp, draft=False, dpi=None):
    """Compile and run a scene file. The result is reused while the code, mf.hpp and data files beside it are unchanged."""
    cpp = Path(cpp).resolve(); out = cpp.parent / "build"; out.mkdir(exist_ok=True)
    src = [cpp, KIT / "mf.hpp", *sorted(q for q in cpp.parent.iterdir() if q.suffix in {".hpp", ".h", ".csv", ".txt", ".dat", ".bin"} and q.name != "caption.txt")]
    key = hashlib.sha1(b"".join(q.read_bytes() for q in src) + f"{draft}{dpi}".encode()).hexdigest()[:12]
    stamp = out / f"{cpp.stem}.done"
    if stamp.exists() and stamp.read_text() == key:
        return out
    stamp.unlink(missing_ok=True); exe = out / cpp.stem; cxx = os.environ.get("CXX", "g++")
    cmd = [cxx, "-std=c++20", "-O3", "-march=native", "-pthread", f"-I{KIT}", str(cpp), "-o", str(exe)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("\n".join(x for x in r.stderr.splitlines() if "error" in x or "|" in x)[:3000] or r.stderr[:3000])
    env = {**os.environ, "MF_DRAFT": "1" if draft else "0", **({"MF_DPI": str(dpi)} if dpi else {})}
    # Scenes run in build/, so render("name") writes there. Data files: open "../data.csv".
    r = subprocess.run([str(exe)], cwd=out, env=env, text=True, capture_output=True)
    print(r.stdout, end=""); print(r.stderr, end="", file=sys.stderr)
    if r.returncode:
        sys.exit(f"{cpp.name} stopped with code {r.returncode}")
    stamp.write_text(key); (out / f"{cpp.stem}.scenes").write_text("\n".join(re.findall(r"^(.+)\.png  \d+ x", r.stdout, re.M)))
    return out


class Scene:
    """One rendered panel. Positions are in mm from the top left of the figure."""
    def __init__(self, fig, path, x, y):
        self.fig, self.x, self.y, self.name = fig, x, y, path.name
        self.meta = json.loads(path.with_suffix(".json").read_text())
        w, h = self.meta["width"], self.meta["height"]
        im = np.asarray(Image.open(path.with_suffix(".png")).convert("RGB"))
        if any(x < X + W and X < x + w and y < Y + H and Y < y + h for _, X, Y, W, H in fig.pictures):
            v = im / 255.0; a = 1 - v.min(2, keepdims=True); im = np.concatenate([np.where(a > 0, (v - 1 + a) / np.maximum(a, 1e-6), 1), a], 2)  # white becomes clear, so scenes can overlap
        fig.pictures.append((im, x, y, w, h))
        fig.canvas.imshow(im, extent=(x, x + w, y + h, y), interpolation="lanczos", zorder=1, aspect="auto")
        fig.canvas.set(xlim=(0, fig.w), ylim=(fig.h, 0))

    def at(self, p):
        """Page position (mm) of a mark, or of a 3D point (x, y, z)."""
        m = self.meta
        if isinstance(p, str):
            if p not in m["marks"]:
                sys.exit(f'scene {self.name} has no mark "{p}". It has: {", ".join(m["marks"]) or "none"}')
            return self.x + m["marks"][p][0], self.y + m["marks"][p][1]
        q = np.subtract(p, m["centre"])
        return self.x + m["width"] / 2 + q @ np.array(m["right"]) * m["mm_per_unit"], self.y + m["height"] / 2 - q @ np.array(m["up"]) * m["mm_per_unit"]

    def label(self, p, text, dx=6, dy=-6, color=INK, leader=True, **kw):
        """Text beside a point, with a thin line to it. dx, dy in mm (dy down). The words are centred over or under the
        point when the line is steep, else they start (or end) at its tip. Pass ha=, va=, size=, weight= to override."""
        x, y = self.at(p)
        if isinstance(p, str) and self.meta["marks"][p][2] and leader:
            self.fig.warn.append(f'label "{text}": its point is hidden behind {self.meta["marks"][p][2]}')
        return self.fig.label(x, y, text, dx, dy, color, leader, **kw)


    def axis(self, a, b, ticks, name="", dx=0, dy=3.5, color=SOFT, arrow=False):
        """Numbers along a 3D line from a to b. ticks: {value: fraction of the way}, or a list of words spread evenly. dx, dy: from line to words, mm."""
        if not isinstance(ticks, dict): ticks = {t: i / max(1, len(ticks) - 1) for i, t in enumerate(ticks)}
        p, q = np.array(self.at(a)), np.array(self.at(b)); at = {"ha": "center" if abs(dx) < 1 else "left" if dx > 0 else "right", "va": "center", "color": color}
        for t, f in ticks.items():
            x, y = p + (q - p) * f; L = np.hypot(dx, dy); self.fig.top.plot([x, x + dx / L * 0.9], [y, y + dy / L * 0.9], color=color, lw=0.6); self.fig.text(x + dx, y + dy, str(t), size=7, **at)
        if arrow: self.fig.link(p + [dx * 0.3, dy * 0.3], q + [dx * 0.3, dy * 0.3], color=color)
        if name: x, y = (p + q) / 2; self.fig.text(x + 2.1 * dx, y + 2.1 * dy, name, **{**at, "color": INK})


class Figure:
    def __init__(self, width=180, height=100):
        self.w, self.h, self.warn, self.texts, self.pictures = width, height, [], [], []
        self.f = plt.figure(figsize=(width / 25.4, height / 25.4), facecolor="white")
        self.canvas = self.f.add_axes((0, 0, 1, 1)); self.canvas.set(xlim=(0, width), ylim=(height, 0)); self.canvas.axis("off")
        self.top = self.f.add_axes((0, 0, 1, 1), zorder=10); self.top.set(xlim=(0, width), ylim=(height, 0)); self.top.axis("off"); self.top.patch.set_alpha(0)
        self.draft = "--draft" in sys.argv

    def scene(self, cpp, name, x=0, y=0):
        return Scene(self, render(Path(sys.argv[0]).resolve().parent / cpp, self.draft) / name, x, y)

    def text(self, x, y, s, size=7.5, color=INK, weight="normal", ha="left", va="baseline", halo=True, **kw):
        t = self.top.text(x, y, s, fontsize=size, color=TEXT.get(color, color), weight=weight, ha=ha, va=va, linespacing=1.25, **kw)
        if halo:
            from matplotlib.patheffects import withStroke
            t.set_path_effects([withStroke(linewidth=1.6, foreground="white")])
        self.texts.append(t); return t

    def title(self, x, y, letter, s):
        """Panel letter and its claim, as a sentence."""
        self.text(x, y, letter, 10, weight="bold"); return self.text(x + (5 if letter else 0), y - 2.9, s, 8.5, weight="bold", va="top")

    def label(self, x, y, s, dx=6, dy=-6, color=INK, leader=True, **kw):
        c = TEXT.get(color, color); L = float(np.hypot(dx, dy))
        if leader and L > 28: self.warn.append(f'label "{s}": its line is {L:.0f} mm long, move the words nearer')
        if leader and L > 2.5:
            k = 1 - 1.0 / L; self.top.plot([x, x + dx * k], [y, y + dy * k], color=c, lw=0.6, solid_capstyle="round", zorder=2); self.top.plot([x], [y], "o", ms=2, color=c, mec="white", mew=0.4, zorder=3)
        steep = abs(dy) > 1.6 * abs(dx)
        return self.text(x + dx, y + dy, s, color=color, **{"ha": "center" if steep or abs(dx) < 0.5 else "left" if dx > 0 else "right",
                         "va": ("top" if dy > 0 else "bottom") if steep else "center", **kw})

    def link(self, a, b, color=INK, bend=0.0, lw=0.9, style="-|>", ls="-"):
        """Flat arrow between two page positions: 'then' or 'becomes'. A physical direction is a solid arrow() in the scene."""
        self.top.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=6, lw=lw, color=TEXT.get(color, color), ls=ls, connectionstyle=f"arc3,rad={bend}", shrinkA=0, shrinkB=0, capstyle="round" if style == "-" else "butt"))

    def plot(self, x, y, w, h):
        """Matplotlib axes whose plot area has this position and size in mm."""
        return self.f.add_axes((x / self.w, 1 - (y + h) / self.h, w / self.w, h / self.h), zorder=5)

    def save(self, name="figure", dpi=300):
        name = Path(sys.argv[0]).resolve().parent / name
        self.f.canvas.draw(); r = self.f.canvas.get_renderer(); s = self.f.dpi / 25.4; own = {id(t) for t in self.texts}; items = list(self.texts)
        for ax in self.f.axes:
            if ax not in (self.canvas, self.top):
                items += [t for t in ax.findobj(matplotlib.text.Text) if t.get_text().strip() and t.get_visible() and id(t) not in own]
        boxes = []; words = 0; W, H = self.w * s, self.h * s
        for t in items:
            txt = t.get_text().replace("\n", " "); b = t.get_window_extent(r); words += len(re.findall(r"[A-Za-z]{2,}", txt))
            if b.width < 1: continue
            if t.get_fontsize() < 6.5: self.warn.append(f'"{txt}": {t.get_fontsize():.1f} pt, the smallest readable size is 6.5')
            if b.x0 < -1 or b.y0 < -1 or b.x1 > W + 1 or b.y1 > H + 1: self.warn.append(f'"{txt}" leaves the page')
            if t.get_rotation() % 90: continue               # the box of slanted text is larger than the text
            for q, o, _ in boxes:
                if min(b.x1, o.x1) - max(b.x0, o.x0) > 1 and min(b.y1, o.y1) - max(b.y0, o.y0) > 0.3 * t.get_fontsize() * r.dpi / 72: self.warn.append(f'"{txt}" overlaps "{q}"')
            boxes.append((txt, b, id(t) in own))
        self.f.savefig(f"{name}.pdf", dpi=600 if not self.draft else 150); self.f.savefig(f"{name}.png", dpi=dpi)
        full = Image.open(f"{name}.png").convert("RGB")
        a = np.asarray(full.resize((full.width // 4, full.height // 4))).astype(int); sp = a.max(2) - a.min(2); grey = ((sp < 14) & (a.max(2) < 225) & (a.max(2) > 70)).mean()
        if grey > 0.02: self.warn.append(f"{grey:.0%} of the page is grey")
        # The review sheet: the figure, the figure without words, and the figure in greyscale, in one image to open.
        vis = [(t, t.get_visible()) for t in items]; leaders = [(l, l.get_visible()) for l in self.top.lines]
        for t, _ in vis + leaders: t.set_visible(False)
        self.f.savefig(f"{name}-tmp.png", dpi=dpi); bare = Image.open(f"{name}-tmp.png").convert("RGB"); os.remove(f"{name}-tmp.png")
        for t, v in vis + leaders: t.set_visible(v)
        g = np.asarray(bare.convert("L")).astype(float); step = np.maximum(np.abs(np.diff(g, axis=0, append=g[-1:])), np.abs(np.diff(g, axis=1, append=g[:, -1:]))); z = full.width / W
        for txt, b, mine in boxes:
            under = step[max(0, int((H - b.y1) * z)):max(0, int((H - b.y0) * z)), max(0, int(b.x0 * z)):max(0, int(b.x1 * z))]
            if mine and under.size and (under > 30).mean() > 0.035: self.warn.append(f'"{txt}" lies on lines or edges of the picture, move it to a calm place')
        half = (full.width // 2 - 10, full.height // 2 * (full.width - 20) // full.width); sheet = Image.new("RGB", (full.width, full.height + half[1] + 30), VIOLET)
        sheet.paste(full, (0, 0)); sheet.paste(bare.resize(half), (0, full.height + 30)); sheet.paste(full.convert("L").convert("RGB").resize(half), (half[0] + 20, full.height + 30)); sheet.save(f"{name}-review.png")
        if words > 45: self.warn.append(f"{words} words: a figure with one idea needs about 30. What can go, or move to the caption?")
        pic = sum(w * h for _, _, _, w, h in self.pictures) / (self.w * self.h)
        print(f"{name}.pdf, .png\nopen {name}-review.png: the figure, then without words, then in greyscale\nwords: {words}   scenes cover {pic:.0%} of the page")
        print("\n".join("check: " + w for w in dict.fromkeys(self.warn)) or "no layout faults found; the check does not see the picture, you must")


def sketch(cpp):
    """Draft every scene of a file and put the drafts side by side, for choosing between constructions."""
    out = render(cpp, draft=True); names = (out / f"{Path(cpp).stem}.scenes").read_text().split("\n")
    sheet([(n, Image.open(out / f"{n}.png").convert("RGB")) for n in names], Path(cpp).with_suffix(".png"))


def turn(cpp, name):
    """Draft one scene from nine directions, for choosing a camera that hides nothing."""
    out = render(cpp, draft=True); tmp = out / "turn"; tmp.mkdir(exist_ok=True); ims = []
    for de in (12, 0, -12):
        for da in (-25, 0, 25):
            r = subprocess.run([str(out / Path(cpp).stem)], cwd=out, env={**os.environ, "MF_DRAFT": "1", "MF_ONLY": name, "MF_TURN": f"{da},{de}", "MF_OUT": "turn/"}, text=True, capture_output=True)
            if r.returncode or not (tmp / f"{name}.png").exists(): sys.exit(f"no scene {name} in {cpp} " + r.stderr[:500])
            ims.append((f"azim {da:+d}, elev {de:+d}", Image.open(tmp / f"{name}.png").convert("RGB")))
    sheet(ims, Path(cpp).with_name(f"{name}-turn.png"), 560)


def sheet(ims, p, cw=900):
    from PIL import ImageDraw, ImageFont
    cols = 2 if len(ims) in (2, 4) else min(3, len(ims)); cell = [im.resize((cw, im.height * cw // im.width)) for _, im in ims]; ch = max(c.height for c in cell) + 46
    S = Image.new("RGB", (cols * cw, ch * -(-len(ims) // cols)), "white"); d = ImageDraw.Draw(S); font = ImageFont.truetype(font_manager.findfont(FONT), 28)
    for i, (n, _) in enumerate(ims):
        x, y = i % cols * cw, i // cols * ch; d.text((x + 12, y + 6), n, fill=INK, font=font); S.paste(cell[i], (x, y + 44))
    S.save(p); print(f"open {p.resolve()}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "sketch": sketch(sys.argv[2])
    elif len(sys.argv) == 4 and sys.argv[1] == "turn": turn(*sys.argv[2:])
    else: print(textwrap.dedent(__doc__))
