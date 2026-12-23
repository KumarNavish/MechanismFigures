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


def render(cpp, draft=False, dpi=None, data=None):
    """Compile and run a scene file. The result is reused while the code, mf.hpp and data files beside it are unchanged.
    data: a dict of arrays, as mf.run returns it. The scene reads one with Table z = load("name")."""
    cpp = Path(cpp).resolve(); out = cpp.parent / "build"; out.mkdir(exist_ok=True); tables = b""
    for k, a in (data or {}).items():
        a = np.atleast_1d(np.asarray(a, np.float32)); a = a.reshape(len(a), -1); raw = np.array(a.shape, np.int32).tobytes() + a.tobytes(); (out / f"{k}.table").write_bytes(raw); tables += raw
    src = [cpp, KIT / "mf.hpp", *sorted(q for q in cpp.parent.iterdir() if q.suffix in {".hpp", ".h", ".csv", ".txt", ".dat", ".bin"} and q.name != "caption.txt")]
    key = hashlib.sha1(b"".join(q.read_bytes() for q in src) + tables + f"{draft}{dpi}".encode()).hexdigest()[:12]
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
    most_words = 45
    def __init__(self, width=180, height=100):
        self.w, self.h, self.warn, self.texts, self.pictures = width, height, [], [], []
        self.f = plt.figure(figsize=(width / 25.4, height / 25.4), facecolor="white")
        self.canvas = self.f.add_axes((0, 0, 1, 1)); self.canvas.set(xlim=(0, width), ylim=(height, 0)); self.canvas.axis("off")
        self.top = self.f.add_axes((0, 0, 1, 1), zorder=10); self.top.set(xlim=(0, width), ylim=(height, 0)); self.top.axis("off"); self.top.patch.set_alpha(0)
        self.draft = "--draft" in sys.argv

    def scene(self, cpp, name, x=0, y=0, data=None):
        """One rendered scene at x, y mm. data: arrays that the scene reads with load("name")."""
        return Scene(self, render(Path(sys.argv[0]).resolve().parent / cpp, self.draft, data=data) / name, x, y)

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
        off = set()                                          # tick labels outside the limits are not drawn
        for ax in self.f.axes:
            for q, k in ((ax.xaxis, 0), (ax.yaxis, 1)):
                lo, hi = sorted((ax.get_xlim, ax.get_ylim)[k]()); off |= {id(l) for m in (q.get_major_ticks(), q.get_minor_ticks()) for tick in m if not lo - 1e-9 * abs(hi - lo) <= tick.get_loc() <= hi + 1e-9 * abs(hi - lo) for l in (tick.label1, tick.label2)}
        boxes = []; words = 0; W, H = self.w * s, self.h * s
        for t in items:
            if id(t) in off: continue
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
        if words > self.most_words: self.warn.append(f"{words} words, more than {self.most_words}: what can go, or move to the caption?")
        pic = sum(w * h for _, _, _, w, h in self.pictures) / (self.w * self.h)
        print(f"{name}.pdf, .png\nopen {name}-review.png: the figure, then without words, then in greyscale\nwords: {words}   scenes cover {pic:.0%} of the page")
        print("\n".join("check: " + w for w in dict.fromkeys(self.warn)) or "no layout faults found; the check does not see the picture, you must")


# ---- Paper panels: a real run on ordinary axes, with its theory on it. -----------------------------------------------
PAPER = {"font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 8.5, "axes.labelsize": 8.5, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": True, "axes.spines.right": True, "axes.linewidth": 0.5, "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True, "ytick.right": True, "xtick.minor.visible": True, "ytick.minor.visible": True,
    "xtick.major.size": 3, "ytick.major.size": 3, "xtick.minor.size": 1.5, "ytick.minor.size": 1.5, "xtick.major.width": 0.5, "ytick.major.width": 0.5, "xtick.minor.width": 0.5, "ytick.minor.width": 0.5, "axes.labelpad": 2.5, "axes.titlesize": 8.5}


def ramp(*colours):
    """A colour map through these colours, light to dark: ramp("#ffffff", mf.BLUE)."""
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list("mf", colours)


LAND = ramp("#ffffff", "#eaf3fc", "#d5e6f8", "#bcd6f2")      # a loss landscape, pale, so that paths stay in front
HEAT = ramp("#fff6d8", "#fdd27a", "#f39a4a", "#cf4f45", "#7d2a5e", "#2a1a4a")  # one value for each run


def run(cpp, **defines):
    """Compile and run a C++ file that uses run.hpp. Returns a dict of the arrays it saved. Reused while the code is unchanged."""
    cpp = (Path(sys.argv[0]).resolve().parent / cpp).resolve(); D = [f"-D{k}={v}" for k, v in defines.items()]
    key = hashlib.sha1(cpp.read_bytes() + (KIT / "run.hpp").read_bytes() + " ".join(D).encode()).hexdigest()[:12]; out = cpp.parent / "build" / f"{cpp.stem}-{key}"
    if not (out / "done").exists():
        out.mkdir(parents=True, exist_ok=True)
        r = subprocess.run([os.environ.get("CXX", "g++"), "-std=c++20", "-O3", "-march=native", "-ffast-math", "-fno-finite-math-only", "-pthread", f"-I{KIT}", *D, str(cpp), "-o", str(out / "run")], capture_output=True, text=True)
        if r.returncode: sys.exit(r.stderr[:3000])
        r = subprocess.run([str(out / "run")], cwd=out, capture_output=True, text=True); print(r.stdout, end="")
        if r.returncode: sys.exit(f"{cpp.name} stopped with code {r.returncode}\n{r.stderr[:1000]}")
        (out / "done").touch()
    return {q.stem: np.load(q) for q in out.glob("*.npy")}


class Paper(Figure):
    """A paper figure of ordinary panels. Width in mm: 171 for two ICML columns, 82 for one, 140 for NeurIPS."""
    most_words = 65
    def __init__(self, width=171, height=52):
        plt.rcParams.update(PAPER); super().__init__(width, height)

    def panel(self, x, y, w, h, xlabel="", ylabel="", sub="", **kw):
        """Axes whose plot area has this position and size in mm. kw goes to ax.set(): xlim, ylim, xscale, yscale, xticks, ...  sub: words under the panel."""
        ax = self.f.add_axes((x / self.w, 1 - (y + h) / self.h, w / self.w, h / self.h), zorder=5); ax.set(xlabel=xlabel, ylabel=ylabel, **kw); ax.patch.set_alpha(0)
        if sub: ax.text(0.5, -11.2 / h, sub, transform=ax.transAxes, ha="center", va="baseline", fontsize=8.5)
        return ax

    def moment(self, axes, x, text="", color=RED, **kw):
        """One vertical line through several panels at the same x: the instant when the cause arrives and the effect begins."""
        from matplotlib.patches import ConnectionPatch
        a, b = axes[0], axes[-1]
        self.f.add_artist(ConnectionPatch((x, 1), (x, 0), a.get_xaxis_transform(), b.get_xaxis_transform(), color=color, lw=0.8, ls=(0, (1, 1.6)), zorder=9))
        if text: a.text(x, 1.03, text, transform=a.get_xaxis_transform(), color=TEXT.get(color, color), ha="center", va="bottom", **kw)


def _halo(t, w=1.6):
    from matplotlib.patheffects import withStroke
    t.set_path_effects([withStroke(linewidth=w, foreground="white")]); return t


def landscape(ax, f, levels=9, cmap=LAND, line="#ffffff", n=500, power=0.5, vmax=None):
    """A function f(x, y) over the limits of ax: pale filled levels with thin lines, closer where it is steep. power below 1 opens up the valley floor."""
    x = np.linspace(*ax.get_xlim(), n); y = np.linspace(*ax.get_ylim(), n); Z = np.asarray(f(*np.meshgrid(x, y)), float); top = np.nanmax(Z) if vmax is None else vmax
    lev = np.nanmin(Z) + (top - np.nanmin(Z)) * np.linspace(0, 1, levels + 1) ** (1 / power)
    ax.contourf(x, y, Z, lev, cmap=cmap, norm=matplotlib.colors.BoundaryNorm(lev, 256), extend="max", zorder=0); ax.contour(x, y, Z, lev[1:], colors=line, linewidths=0.4, zorder=0.5); return Z


def heat(ax, Z, cmap=HEAT, vmin=None, vmax=None, bad="#ffffff", log=False):
    """A grid from run.hpp, or any array with row 0 at the lowest y, over the limits of ax. Works on log axes too, if the grid was made with logx, logy."""
    cm = (plt.get_cmap(cmap) if isinstance(cmap, str) else cmap).copy(); cm.set_bad(bad); (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
    im = ax.inset_axes((0, 0, 1, 1), zorder=0); im.axis("off"); ax.set_axisbelow(False)
    return im.imshow(np.ma.masked_invalid(Z), origin="lower", aspect="auto", cmap=cm, norm=(matplotlib.colors.LogNorm if log else matplotlib.colors.Normalize)(vmin, vmax), interpolation="nearest" if Z.shape[1] < 60 else "antialiased")


def scale(ax, im, text, ticks=None, gap=1.6, width=1.8):
    """The colour scale of heat(), at the right side of the panel. gap and width in mm: leave 13 mm for it."""
    w = ax.get_position().width * ax.figure.get_figwidth() * 25.4; c = ax.inset_axes((1 + gap / w, 0, width / w, 1)); b = ax.figure.colorbar(im, cax=c, ticks=ticks); b.outline.set_linewidth(0.5); c.minorticks_off(); c.tick_params(length=1.5, labelsize=7.5, pad=1.5, left=False)
    if ticks is not None: c.set_yticklabels([f"{t:g}" for t in ticks])
    c.set_ylabel(text, labelpad=2); return b


def path(ax, x, y, color=RED, lw=1.1, dots=2.2, arrows=0, start=True, end=True, zorder=4):
    """A run on a map: a line with a dot for each step, an open circle where it starts and a full one where it ends. arrows=3 puts heads on the first steps."""
    from matplotlib.patheffects import withStroke, Normal
    x, y = np.asarray(x), np.asarray(y); ln, = ax.plot(x, y, "-", color=color, lw=lw, zorder=zorder, path_effects=[withStroke(linewidth=lw + 1.2, foreground="white"), Normal()])
    if dots: ax.plot(x[1:-1], y[1:-1], "o", ms=dots, color=color, mew=0, zorder=zorder + 0.1)
    for i in range(min(arrows, len(x) - 1)): ax.annotate("", (x[i + 1], y[i + 1]), (x[i], y[i]), arrowprops=dict(arrowstyle="-|>", color=color, lw=0, mutation_scale=7, shrinkA=0, shrinkB=0), zorder=zorder + 0.2)
    if start: ax.plot(x[0], y[0], "o", ms=4.6, mfc="white", mec=color, mew=1.1, zorder=zorder + 0.3)
    if end: ax.plot(x[-1], y[-1], "o", ms=4.8, color=color, mec="white", mew=0.7, zorder=zorder + 0.4)
    return ln


def theory(ax, x, y, text="", at=0.5, color=INK, off=2.2, **kw):
    """The prediction: a dashed line over the runs, with its name along it. off as in along()."""
    ln, = ax.plot(x, y, color=color, **{"lw": 1.1, "ls": (0, (4, 2)), "zorder": 6, **kw})
    if text: along(ax, x, y, text, at, color, off)
    return ln


def along(ax, x, y, text, at=0.5, color=INK, off=2.2, size=8, halo=True, **kw):
    """Words that follow a curve. at: how far along it, 0 to 1. off: distance from the curve in points, negative for below. Call it after the limits are set."""
    p = ax.transData.transform(np.column_stack(np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)))); p = p[np.isfinite(p).all(1)]
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; q = [np.array([np.interp(t * s[-1], s, p[:, k]) for k in (0, 1)]) for t in (max(0, at - 0.06), at, min(1, at + 0.06))]
    d = q[2] - q[0]; a = np.degrees(np.arctan2(d[1], d[0])); a = a - 180 if a > 90 else a + 180 if a < -90 else a; n = np.array([-np.sin(np.radians(a)), np.cos(np.radians(a))])
    t = ax.annotate(text, ax.transData.inverted().transform(q[1]), n * off, textcoords="offset points", rotation=a, rotation_mode="anchor", ha="center", va="bottom" if off >= 0 else "top", color=TEXT.get(color, color), fontsize=size, zorder=8, **kw); return _halo(t) if halo else t


def forbid(ax, x, y, up=True, color="#fae1dd", alpha=0.85):
    """Tint the side of a curve where the theory says that nothing can be. The same tint in every panel makes them one picture."""
    lim = ax.get_xlim(), ax.get_ylim(); ax.fill_between(x, y, 1e9 if up else -1e9, color=color, alpha=alpha, lw=0, zorder=1.5); ax.set(xlim=lim[0], ylim=lim[1])


def say(ax, x, y, text, color=INK, size=8, ha="center", va="center", to=None, halo=True, **kw):
    """Words at a data point. to=(x, y): a thin line from the words to that point. halo=False on a coloured map."""
    c = TEXT.get(color, color)
    t = ax.annotate(text, to or (x, y), (x, y), color=c, fontsize=size, ha=ha, va=va, zorder=9, arrowprops=dict(arrowstyle="-", lw=0.6, color=c, shrinkA=1, shrinkB=2) if to else None, linespacing=1.15, **kw)
    return _halo(t) if halo else t


def ideas(*draw, name="ideas", cols=4, size=(55, 42)):
    """Several pictures of the same run on one sheet, to choose from. Each argument is a function that draws on the axes it gets; its name is the title."""
    plt.rcParams.update(PAPER); rows = -(-len(draw) // cols); f, ax = plt.subplots(rows, cols, figsize=(cols * size[0] / 25.4, rows * size[1] / 25.4), squeeze=False, layout="constrained")
    for a, d in zip(ax.flat, draw): d(a); a.set_title(d.__name__.replace("_", " "))
    for a in ax.flat[len(draw):]: a.axis("off")
    p = Path(sys.argv[0]).resolve().parent / f"{name}.png"; f.savefig(p, dpi=170); print(f"open {p}")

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
