import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
# Least squares with p of the n = 60 possible directions, noise of variance 1: the error on the data it was fitted to, and on new data from the same truth.
n, rng = 60, np.random.default_rng(0); P = np.arange(0, 61, 5); old, new = [], []
for p in P:
    Q = np.linalg.qr(rng.normal(size=(n, max(p, 1))))[0]; e, e2 = rng.normal(size=(2, n, 4000)); fit = Q @ (Q.T @ e) * (p > 0); old.append(((e - fit) ** 2).mean()); new.append(((e2 - fit) ** 2).mean())
fig = mf.Paper(171, 60); s = fig.scene("scene.cpp", "scene", 0, 0)
s.label("truth", "truth", -3, -3, leader=False, size=8.5); s.label("data", "noisy data", 0, -3.4, leader=False, size=8.5); s.label("fit", "fit", 3.6, 3, leader=False, size=8.5)
s.label("all", "all noise", -3, -4, leader=False, size=8.5); s.label("left", "noise left over", 3, 0, mf.BLUE, leader=False, size=8.5); s.label("added", "noise taken in", -5, 4.2, mf.RED, leader=False, size=8.5)
ax = fig.panel(104, 3, 62, 43.2, "parameters / measurements", "squared error / noise", "(b) It lowers one error and raises the other", xlim=(-0.02, 1.02), ylim=(-0.05, 2.05), yticks=(0, 1, 2)); r = P / n; ax.minorticks_off()
fig.text(39, 57.4, "(a) The plane: everything the model can say", 8.5, ha="center")
ax.plot([-1, 2], [1, 1], color=mf.INK, lw=0.6); q = np.array([0, 1])
for sign, y, col, word in ((1, new, mf.RED, "new data"), (-1, old, mf.BLUE, "fitted data")): mf.theory(ax, q, 1 + sign * q, "theory" if sign > 0 else "", 0.86); mf.along(ax, q, 1 + sign * q, word, 0.4, col, off=6 * sign); ax.plot(r, y, "o", ms=5, color=col, mec="white", mew=0.6, zorder=7)
i = 9; ax.annotate("", (r[i], 1), (r[i], new[i] - 0.06), arrowprops=dict(arrowstyle="<->", color=mf.RED, lw=0.9)); ax.annotate("", (r[i], 1), (r[i], old[i] + 0.06), arrowprops=dict(arrowstyle="<->", color=mf.RED, lw=0.9))
fig.save()
