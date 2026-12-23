import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
from simulate import draw, phi, solve, f, xt, N, PMAX
x, y = draw(int(np.load("sim.npz")["o"][0])); T = phi(xt); r = np.random.default_rng(0); fig = mf.Figure(180, 66)
for i, (p, c, head, sub) in enumerate([(4, mf.BLUE, "4 parameters", "Too few to reach every point"), (N, mf.RED, "8 parameters", "One curve reaches them all"), (PMAX, mf.BLUE, "800 parameters", "Many do. Take the calmest")]):
    X = 5 + 60 * i; A = solve(x, p); g = T[:, :p] @ (A @ y); a = fig.plot(X, 17, 50, 45); a.set(xlim=(-.02, 1.02), ylim=(-3.1, 3.7), xticks=[], yticks=[]); a.spines[:].set_visible(False)
    if p > N:
        P = np.eye(p) - A @ phi(x)[:, :p]
        for _ in range(7): h = T[:, :p] @ (P @ (r.normal(size=p) * (np.arange(p) < 16))); a.plot(xt, g + 1.3 * h / np.abs(h).max(), color="#b9d3f5", lw=1)
    a.plot(xt, g, color=c, lw=2.6); a.plot(x, y, "o", color=mf.INK, mec="white", mew=.8, ms=6.5, zorder=5)
    fig.text(X, 6, head, 11, c, "bold"); fig.text(X, 12, sub, 9)
fig.save()
