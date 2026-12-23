import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
# Expected scores of 5 random keys, sorted: order statistics of 5 normal draws, times sqrt(d).
z = np.array([1.163, .495, 0, -.495, -1.163]); soft = lambda s: np.exp(s) / np.exp(s).sum(); fig = mf.Figure(180, 78); PALE = "#b9d3f5"
fig.text(5, 33, "scores of\n5 keys", 9); fig.text(5, 74, "attention", 9)
for i, (s, head, sub) in enumerate([(2, "Short vectors", "The keys share the attention"), (8, "Long vectors", "Scores grow: one key takes all"), (1, "Long, divided by √d", "Shared again")]):
    X = 26 + 53 * i; fig.text(X, 6, head, 11, mf.RED if i == 1 else mf.INK, "bold"); fig.text(X, 12, sub, 8.5)
    for v, y0, h, lim in ((z * s, 16, 32, (-9.5, 9.5)), (soft(z * s), 54, 20, (0, 1))):
        a = fig.plot(X, y0, 32, h); a.bar(range(5), v, .8, color=[mf.RED if i == 1 else mf.BLUE] + [PALE] * 4); a.axhline(0, color=mf.INK, lw=1); a.set(xlim=(-.6, 4.6), ylim=lim, xticks=[], yticks=[]); a.spines[:].set_visible(False)
fig.save()
