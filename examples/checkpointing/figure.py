import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
fig = mf.Figure(180, 70); n = 16
full = list(range(1, n + 1)) + list(range(n, 0, -1)); keep = [-(-t // 4) for t in range(1, n + 1)]; redo = [0] * n
for s in (4, 3, 2, 1): keep += [s] * 7; redo += [1, 2, 3, 3, 2, 1, 0]
a = fig.plot(5, 18, 170, 46); a.set(xlim=(0, 82), ylim=(0, 17.5), xticks=[], yticks=[]); a.spines[:].set_visible(False)
a.bar(np.arange(32) + .5, full, 1.02, color=mf.BLUE, lw=0); x = np.arange(44) + 37.5; a.bar(x, keep, 1.02, color=mf.BLUE, lw=0); a.bar(x, redo, 1.02, bottom=keep, color=mf.ORANGE, lw=0)
fig.text(5, 6, "Keep every layer", 11, weight="bold"); fig.text(5, 12, "16 in memory at the peak", 9)
X = 5 + 170 * 37 / 82; fig.text(X, 6, "Keep every fourth, recompute the rest", 11, weight="bold"); fig.text(X, 12, "7 in memory at the peak, 12 extra steps", 9)
a.text(62, 7.6, "recomputed", color=mf.TEXT[mf.ORANGE], fontsize=9, weight="bold")
fig.save()
