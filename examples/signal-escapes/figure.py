import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
# A direction u hidden in a noisy symmetric matrix: s u u^T + noise. One matrix for each signal strength s, all its eigenvalues kept.
n, rng = 1200, np.random.default_rng(1); u = np.ones(n) / n ** 0.5; S = np.linspace(0, 2.5, 51); val, seen = [], []
for s in S:
    W = rng.normal(size=(n, n)); l, V = np.linalg.eigh((W + W.T) / (2 * n) ** 0.5 + s * np.outer(u, u)); val.append(l); seen.append((V[:, -1] @ u) ** 2)
fig = mf.Paper(82, 78); X = (0, 2.5); q = np.linspace(1, 2.5, 100)
top = fig.panel(12, 2, 67, 36, ylabel="eigenvalues", xlim=X, ylim=(-0.3, 3.2), xticklabels=[]); low = fig.panel(12, 41, 67, 24, "signal strength", "overlap with the signal", xlim=X, ylim=(-0.04, 1))
top.hlines(np.concatenate(val), np.repeat(S, n) - 0.026, np.repeat(S, n) + 0.026, lw=0.25, color=mf.BLUE, alpha=0.3); mf.say(top, 0.5, 0.75, "noise", mf.BLUE)
on = S > 1; L = np.array([l[-1] for l in val]); top.plot(S[on], L[on], "o", ms=3.6, color=mf.RED, mec="white", mew=0.4, zorder=4); top.plot(S[~on], L[~on], "o", ms=3.6, color=mf.BLUE, mec="white", mew=0.4, zorder=4); mf.theory(top, q, q + 1 / q); mf.along(top, q, q + 1 / q, "signal", 0.45, mf.RED, off=5); mf.along(top, q, q + 1 / q, "theory", 0.82, off=5)
low.plot(S, seen, "o", ms=3.6, color=mf.RED, mec="white", mew=0.4, zorder=4); mf.theory(low, np.r_[0, q], np.r_[0, 1 - 1 / q ** 2]); fig.moment((top, low), 1, color=mf.INK)
fig.save()
