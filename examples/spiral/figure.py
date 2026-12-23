import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
from matplotlib.patches import Circle
# Player 1 wants x*y small, player 2 wants it large. Their two gradients together always point along the circle around the solution.
def step(x, y, e, look, A=None):
    A = np.eye(len(x)) if A is None else A; g = lambda x, y: (-A @ y, A.T @ x)
    p = g(x, y); p = g(x + e * p[0], y + e * p[1]) if look else p; return x + e * p[0], y + e * p[1]
def run(e, n, look):
    P = [(np.array([1.]), np.array([0.]))]
    for _ in range(n): P.append(step(*P[-1], e, look))
    return np.array(P)[..., 0].T
fig = mf.Paper(171, 72); r = 2.3; ax = fig.panel(2, 2, 66, 66, xlim=(-r, r), ylim=(-r, r), xticks=(), yticks=()); ax.minorticks_off(); ax.spines[:].set_visible(False)
for q in np.arange(.25, 2.3, .25): ax.add_patch(Circle((0, 0), q, fc="none", ec="#c4dbf5", lw=.7))
ax.add_patch(Circle((0, 0), 1, fc="none", ec=mf.BLUE, lw=1.5))
for look, n, c in ((False, 5, mf.RED), (True, 11, mf.GREEN)): x, y = run(.6, n, look); ax.plot(x, y, "-o", color=c, lw=2, ms=5, mec="white", mew=.6, zorder=6)
for a in ((1, .6), (1, 0)): ax.annotate("", (a[0] - .36, a[1] + .6), a, arrowprops=dict(arrowstyle="-|>", color=mf.GREEN, lw=1.4, mutation_scale=9, shrinkA=3, shrinkB=0 if a[1] else 3), zorder=7)
ax.plot(1, 0, "o", ms=6.5, mfc="white", mec=mf.INK, mew=1.2, zorder=8); ax.plot(0, 0, "o", color=mf.INK, ms=5.5, zorder=8)
mf.say(ax, 1.12, -.05, "start", ha="left"); mf.say(ax, -.1, 1.95, "straight ahead:\nit leaves the circle", mf.RED); mf.say(ax, 1.12, .62, "look here\nfirst", mf.GREEN, ha="left"); mf.say(ax, 0, -.62, "then step:\nit comes in", mf.GREEN)
# The same in a game with 2 x 50 weights and a random orthogonal payoff matrix: how much farther from the solution is one step, on average over 40 steps?
rng = np.random.default_rng(0); A = np.linalg.qr(rng.normal(size=(50, 50)))[0]; E = np.linspace(.1, 1.3, 13); G = []
for e in E:
    for look in (False, True):
        x, y = rng.normal(size=(2, 50)); r0 = np.hypot(np.linalg.norm(x), np.linalg.norm(y))
        for _ in range(40): x, y = step(x, y, e, look, A)
        G.append((np.hypot(np.linalg.norm(x), np.linalg.norm(y)) / r0) ** (1 / 40))
G = np.reshape(G, (-1, 2)); q = np.linspace(0, 1.4, 200); bx = fig.panel(100, 8, 66, 50, "step size", "distance after a step / before", "", xlim=(0, 1.35), ylim=(.8, 1.7), xticks=(0, .5, 1), yticks=(.8, 1, 1.2, 1.4, 1.6)); bx.minorticks_off(); print(np.abs(G / np.c_[np.sqrt(1 + E ** 2), np.sqrt((1 - E ** 2) ** 2 + E ** 2)] - 1).max())
bx.axhspan(.8, 1, color="#e3f5ec", lw=0); bx.axhline(1, color=mf.BLUE, lw=1.5); mf.theory(bx, q, np.sqrt(1 + q ** 2), "straight ahead", .55, mf.INK, 5); mf.theory(bx, q, np.sqrt((1 - q ** 2) ** 2 + q ** 2), "look ahead", .72, mf.INK, 5)
for k, c in enumerate((mf.RED, mf.GREEN)): bx.plot(E, G[:, k], "o", ms=5, color=c, mec="white", mew=.6, zorder=7)
mf.say(bx, 1.17, .965, "on the circle", mf.BLUE); mf.say(bx, .55, .835, "comes closer", mf.GREEN, halo=False); fig.save()
