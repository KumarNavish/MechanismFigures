import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
from simulate import draw, fit, f, xt, N, SIGMA, LAM, PMAX
TEAL = "#0a8296"; fig = mf.Figure(180, 110); COL = [mf.VIOLET, mf.RED, mf.GREEN]; TINT = [mf.LILAC, mf.ROSE, mf.MINT]
D = np.load("sim.npz"); PS, R = D["PS"], D["R"]; K = int(D["order"][0]); X = [3, 48, 93]; SHOW = (6, N, PMAX)

fig.title(3, 6, "a", f"Same {N} noisy points, fitted with more and more features: the fit goes wild at p = n")
x, c, y, F, T = draw(K)
for i, p in enumerate(SHOW):
    w, _ = fit(F[:, :p], y); g = T[:, :p]@w; ax = fig.plot(X[i] + 1, 16, 39, 25)
    ax.fill_between(xt, f(xt), g, color=TINT[i], lw=0); ax.plot(xt, f(xt), color=mf.SOFT, lw=1, ls=(0, (3, 1.5)))
    ax.plot(xt, g, color=COL[i], lw=1.6); ax.plot(x, y, "o", color=mf.INK, ms=3.4, mec="white", mew=.5, zorder=5)
    ax.set(xlim=(-.02, 1.02), ylim=(-3.2, 3.9), xticks=[], yticks=[]); ax.spines[:].set_visible(False)
    fig.text(X[i] + 1, 14, [f"p = {p} < n", f"p = {p} = n", f"p = {p} > n"][i], color=COL[i], weight="bold", size=8)
    fig.text(X[i] + [16, 16.5, 20][i], 14, ["misses the points", "hits all 12, wild", "hits all 12, calm"][i])
    fig.text(X[i] + 1, 45, f"size of weights ‖$w$‖ = {np.linalg.norm(w):.2g}", color=COL[i], weight="bold")
    if i == 0:
        fig.text(X[0] + 23, 20.5, "true function", color=mf.SOFT); fig.link((X[0]+26, 21.3), (X[0]+18, 24.6), color=mf.SOFT, lw=.6, style="-")

fig.title(3, 54, "b", "Why: each point allows only the weights on its own line or plane (two points here)")
B = [3, 35, 86]
s1 = fig.scene("scene.cpp", "p1", 2, 61); s2 = fig.scene("scene.cpp", "p2", 35, 62.5); s3 = fig.scene("scene.cpp", "p3", 85, 62.5)
for i, (h, t) in enumerate((("p = 1", "no weight\nfits both"), ("p = 2", "one crossing:\nnoise throws it far"), ("p = 3", "planes meet in a line:\ntake its nearest point"))):
    fig.text(B[i] + 1, 60.5, h, color=COL[i], weight="bold", size=8); fig.text(B[i] + 10.5, 58.1, t, va="top")
A = lambda s, m, t, dx=1.4, dy=0: s.label(m, t, dx, dy, leader=False, size=7, color=mf.SOFT)
A(s1, "w1", "$w_1$", 0, 2.2)
for s in (s2, s3): A(s, "w1", "$w_1$", 0, 2.2); A(s, "w2", "$w_2$")
A(s3, "w3", "$w_3$", -1.8, 0)
s1.label("one", "point 1", -1, 10, mf.BLUE); s1.label("two", "point 2", 4, 8, mf.ORANGE); s1.label("fit", "compromise", 1, -7, mf.VIOLET); s1.label("o", "zero", -3.5, 6)
s2.label("far", "‖$w$‖ = 3.0", -9, -4, mf.RED, weight="bold"); s2.label("clean", "without\nnoise: 1.2", 10.8, -8.5)
s2.label("l1", "point 1", -5, 3, mf.BLUE); s2.label("l2", "point 2", -7, 4, mf.ORANGE)
s3.label("far", "still allowed", 5.5, 2, mf.RED, ha="left"); s3.label("near", "‖$w$‖ = 1.25", 13.5, 8, mf.GREEN, weight="bold"); s3.label("end", "all exact fits", -9, 8.5)

fig.title(139, 6, "c", "No noise, no peak")
def curve(ax, col, color, **k): ax.plot(PS, np.median(R[:, :, col], 0), color=color, **k)
def dress(ax, last):
    ax.set_xscale("log"); ax.set(xlim=(2, PMAX*1.2), xticks=[2, N, 100, PMAX]); ax.minorticks_off()
    ax.set_xticklabels(["2", "n = 12", "100", "1200"] if last else []); ax.axvline(N, color=mf.ROSE, lw=3, zorder=0)
ax = fig.plot(147, 12, 28, 33); ax.fill_between(PS, 0, np.median(R[:, :, 1], 0), color=mf.CONTEXT, lw=0)
curve(ax, 4, mf.GOLD); curve(ax, 5, mf.INK, ls=(0, (2.5, 1.3)), lw=1.1); curve(ax, 0, mf.INK, lw=1.8)
for p, q in zip(SHOW, COL): ax.plot(p, np.median(R[:, list(PS).index(p), 0]), "o", color=q, ms=5, mec="white", mew=.7, zorder=6)
ax.set(ylim=(0, 2.05), yticks=[0, 1, 2], ylabel="error"); dress(ax, True); ax.set_xlabel("features p", labelpad=1)
fig.text(158, 18, "test error,\nwith noise", weight="bold", va="center"); fig.text(160, 33.5, "small ridge"); fig.link((163, 34.3), (157.5, 42.1), lw=.6, style="-")
fig.text(163, 37.8, "no noise", color=mf.GOLD); fig.link((169, 38.6), (167, 44.2), color=mf.GOLD, lw=.6, style="-")
fig.text(147.6, 33, "train", color=mf.SOFT, size=6.8); fig.link((150, 33.8), (149, 40.5), color=mf.SOFT, lw=.6, style="-")
fig.title(139, 58, "d", "Why at n: one direction\nis barely covered")
ax = fig.plot(147, 71, 28, 29)
curve(ax, 2, mf.INK, lw=1.8); s = 1/np.median(R[:, :, 3], 0); ax.plot(PS, s, color=TEAL, lw=1.4)
ax.set_yscale("log"); ax.set(yticks=[.1, 1, 10, 100], yticklabels=["0.1", "1", "10", "100"], ); dress(ax, True); ax.set_xlabel("features p", labelpad=1)
fig.text(158, 74, "1 / smallest\nsingular value", color=TEAL); fig.text(158.3, 84.5, "size of weights", weight="bold")
fig.save()
