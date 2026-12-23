import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
from simulate import draw, phi, solve, f, xt, N, PMAX, J, UP
Z = np.load("sim.npz"); PS, M, Q = Z["PS"], Z["m"][:, 0], Z["q"]; s = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else int(Z["o"][0]); x, y = draw(s); T = phi(xt); r = np.random.default_rng(0)
fig = mf.Figure(180, 142); COL = [mf.VIOLET, mf.RED, mf.GREEN]; TINT = [mf.LILAC, mf.ROSE, mf.MINT]; SHOW = (4, N, PMAX); X = (24, 77, 130); W = 47
HEAD = ["4 waves", "8 waves", "800 waves"]; ONE = ["No curve can reach all 8 points", "Exactly one curve can", "Countless can; it takes the calmest"]; TWO = ["The curve gives a little", "The whole curve is thrown", "Only the neighbourhood moves"]
y2 = y.copy(); y2[J] += UP; rest = [j for j in range(N) if j != J]; dot = dict(mec="white", mew=.6, zorder=6)
for i, p in enumerate(SHOW):
    A = solve(x, p); g, g2 = T[:, :p] @ (A @ y), T[:, :p] @ (A @ y2)
    fig.text(X[i], 6, HEAD[i], 10, COL[i], "bold"); fig.text(X[i], 12, ONE[i], 7.8)
    a, b = fig.plot(X[i], 15, W, 33), fig.plot(X[i], 57, W, 33)
    if p > N:
        P = np.eye(p) - A @ phi(x)[:, :p]
        for _ in range(12):
            h = T[:, :p] @ (P @ (r.normal(size=p) * (np.arange(p) < 24))); a.plot(xt, g + h * r.uniform(.6, 1) / np.abs(h).max() * 1.5, color="#86cfb0", lw=.7, zorder=1)
    for ax in (a, b): ax.set(xlim=(-.02, 1.02), ylim=(-4, 4), xticks=[], yticks=[]); ax.spines[:].set_visible(False)
    a.plot(xt, f(xt), color=mf.INK, lw=.9, ls=(0, (3, 2)), zorder=2); a.plot(xt, g, color=COL[i], lw=2, zorder=3); a.plot(x, y, "o", color=mf.INK, ms=5, **dot)
    b.fill_between(xt, g, g2, color=TINT[i], lw=0, zorder=1); b.plot(xt, g, color=COL[i], lw=.9, zorder=3); b.plot(xt, g2, color=COL[i], lw=2, zorder=4)
    b.plot(x[rest], y[rest], "o", color=mf.INK, ms=5, **dot); b.plot(x[J], y[J], "o", color="white", mec=mf.INK, mew=.9, ms=4.4, zorder=5); b.plot(x[J], y2[J], "o", color=mf.ORANGE, ms=5, **dot)
    fig.text(X[i], 53, TWO[i], 7.8)
fig.text(3, 12, "Fit the same\n8 points", 8, weight="bold"); fig.text(3, 53, "Now raise\none point", 8, mf.TEXT[mf.ORANGE], "bold"); fig.text(3, 94, "Error on\nnew points", 8, weight="bold")
e = fig.plot(X[0], 94, W + X[2] - X[0], 35); q = np.arange(len(PS)); e.fill_between(q, Q[0], Q[1], color=mf.QUIET, lw=0); e.plot(q, M, color=mf.INK, lw=1.4); e.set(yscale="log", xlim=(-.3, len(PS) - .7), xlabel="number of waves in the model")
e.yaxis.set_major_locator(mf.plt.matplotlib.ticker.FixedLocator([.01,.1,1,10])); e.yaxis.set_major_formatter(lambda v, _: f"{v:g}"); e.yaxis.set_minor_locator(mf.plt.matplotlib.ticker.NullLocator())
t = [PS.tolist().index(p) for p in (1, 4, 8, 14, 30, 80, 800)]; e.set_xticks(t, [PS[j] for j in t])
for p, c in zip(SHOW, COL): j = PS.tolist().index(p); e.plot(j, M[j], "o", color=c, ms=8, **dot)
fig.text(X[0] + 13, 23.5, "dashed: the truth", 7, mf.SOFT)
fig.text(X[1] + 11.5, 61, "before", 7, mf.RED); fig.text(X[1] + 11.2, 78.5, "after", 7.5, mf.RED, "bold"); fig.text(X[1] + 14, 98, "middle half of 1000 data sets", 7, mf.SOFT)
fig.save()
