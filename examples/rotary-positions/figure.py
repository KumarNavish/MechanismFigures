import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
from matplotlib.patches import Wedge
fig = mf.Figure(180, 56); st = 24
for i, (words, head, sub) in enumerate([("the cat sat down", "Each word is one step on", "Attention sees only the angle"), ("so then the cat sat down", "Add words in front", "Both turn: same angle"), ("the cat got up and sat down", "Add words between", "One turns: new angle")]):
    X = 4 + 60 * i; W = words.split(); fig.text(X, 6, head, 11, weight="bold"); fig.text(X, 12, sub, 9)
    a = fig.plot(X - 2, 12.5, 52, 40); a.set(xlim=(-1.42, 1.42), ylim=(-.5, 1.685), xticks=[], yticks=[]); a.spines[:].set_visible(False); ang = [180 - st * W.index(w) for w in ("cat", "down")]
    a.add_patch(Wedge((0, 0), .55, ang[1], ang[0], color=mf.SAND, lw=0))
    for k, w in enumerate(W):
        t = np.radians(180 - st * k); c = {"cat": mf.BLUE, "down": mf.TEXT[mf.ORANGE], "so": mf.INK, "then": mf.INK, "got": mf.INK, "up": mf.INK, "and": mf.INK}.get(w, mf.SOFT); a.text(1.2 * np.cos(t), 1.14 * np.sin(t), w, color=c, fontsize=9.5 if c != mf.SOFT else 8.5, weight="bold" if c != mf.SOFT else "normal", ha="center", va="center")
    for t, col in zip(ang, (mf.BLUE, mf.ORANGE)): t = np.radians(t); a.annotate("", (.97 * np.cos(t), .97 * np.sin(t)), (0, 0), arrowprops=dict(arrowstyle="-|>,head_width=.3,head_length=.55", color=col, lw=3.2, shrinkA=0, shrinkB=0))
fig.save()
