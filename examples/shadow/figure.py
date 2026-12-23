import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
rng = np.random.default_rng(0); n = 60; P = np.arange(4, 61, 4); share = []       # least squares with p random features on n = 60 measurements: what part of the noise ends up in the fit
for p in P: Q = np.linalg.qr(rng.normal(size=(n, p)))[0]; e = rng.normal(size=(n, 400)); share.append(((Q.T @ e) ** 2).sum() / (e ** 2).sum())
fig = mf.Paper(171, 62); W = []
for k, w in enumerate(("one parameter:\na line", "two:\na floor", "as many as data:\nthe whole room")): s = fig.scene("scene.cpp", "p%d" % (k + 1), 1 + 41 * k, 0); W.append(s); fig.text(1 + 41 * k + 19.5, 51, w, 9.5, ha="center")
W[0].label("noise", "noise", -3, -3, leader=False, size=8.5); W[0].label("shadow", "its shadow", 1, 4.4, mf.RED, leader=False, size=8.5)
ax = fig.panel(133, 3, 36, 40, "parameters / data points", "(shadow / noise)$^2$", "", xlim=(0, 1.04), ylim=(0, 1.04), xticks=(0, .5, 1), yticks=(0, .5, 1)); ax.minorticks_off(); x = np.array([0, 1]); mf.theory(ax, x, x, "theory", .72, off=5)
ax.plot(P / n, share, "o", ms=5, color=mf.RED, mec="white", mew=.6, zorder=7); fig.save()
