import sys; sys.dont_write_bytecode = True; import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
from scipy.stats import norm
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
# Noise N(0,1). Data: equal mixture of N(-M,S^2) and N(+M,S^2). Random (independent) pairs, so v(x,t) is exact.
M, S, N = 1.6, .2, 6
def v(x, t):                                         # E[x1 - x0 | (1-t) x0 + t x1 = x]
    x = np.asarray(x, float); var = (1 - t) ** 2 + (t * S) ** 2; w = np.tanh(t * M * x / var); out = 0
    for m, p in ((M, (1 + w) / 2), (-M, (1 - w) / 2)): out = out + p * (m + (t * S * S - (1 - t)) / var * (x - t * m))
    return out
q = (np.arange(N) + .5) / N; x0 = norm.ppf(q)        # six even quantiles of the noise, and of the data
x1 = np.array([brentq(lambda z: .5 * norm.cdf((z - M) / S) + .5 * norm.cdf((z + M) / S) - p, -4, 4) for p in q])
sol = solve_ivp(lambda t, x: v(x, t), (0, 1), x0, rtol=1e-8, atol=1e-9, dense_output=True); end = sol.y[:, -1]
perm = np.array([4, 3, 0, 5, 2, 1])                  # one random pairing: half of each side changes sides
K = 5                                                # the noise point that is followed
A, B = x1[perm[0]] - x0[0], x1[perm[K]] - x0[K]; tc = (x0[K] - x0[0]) / (A - B); xc = x0[0] + tc * A   # where the lines of the two outer points cross
print("crossing", tc, xc, "directions", A, B, "average over all pairs", v(xc, tc))
print("learned end - data quantile, max", np.abs(end - x1).max(), "| one step of flow 1 ends at", x0 + v(x0, 0.))
if __name__ == "__main__":
    fig = mf.Figure(180, 76); T = np.linspace(0, 1, 200); to = lambda e: mf.BLUE if e > 0 else mf.ORANGE
    def arrow(a, p, r): a.annotate("", r, p, arrowprops=dict(arrowstyle="-|>,head_width=.32,head_length=.6", color=mf.RED, lw=3.2, shrinkA=0, shrinkB=0), zorder=6)
    for i, (head, sub) in enumerate([("Pair at random", "Lines cross: directions conflict"), ("Follow the average", "Paths bend, one step misses"), ("Pair along the paths", "No crossings: one step arrives")]):
        X = 6 + 60 * i; fig.text(X, 6, head, 11, weight="bold"); fig.text(X, 12, sub, 9)
        a = fig.plot(X - 2, 16, 52, 52); a.set(xlim=(-.05, 1.05), ylim=(-2.1, 2.1), xticks=[], yticks=[]); a.spines[:].set_visible(False)
        e = [x1[perm], end, end][i]
        for k in range(N):
            if (i, k) != (2, K): a.plot(T, sol.sol(T)[k] if i == 1 else x0[k] + T * (e[k] - x0[k]), color=to(e[k]), lw=2.2, zorder=2)
        if i == 0:
            arrow(a, (tc, xc), (tc + .25, xc + .25 * v(xc, tc))); a.text(tc + .275, xc, "average", color=mf.RED, fontsize=9, weight="bold", va="center")
        if i == 1: arrow(a, (0, x0[K]), (1, x0[K] + v(x0[K], 0.))); a.text(1, -.3, "one step", color=mf.RED, fontsize=9, weight="bold", ha="right", va="center")
        if i == 2: arrow(a, (0, x0[K]), (.985, end[K]))
        a.plot(0 * x0, x0, "o", color=mf.INK, mec="white", mew=.8, ms=6.5, zorder=7, clip_on=False); a.plot(0 * x1 + 1, x1, "o", color=mf.INK, mec="white", mew=.8, ms=6.5, zorder=7, clip_on=False)
        fig.text(X, 73, "noise", 9, ha="left"); fig.text(X + 48, 73, "data", 9, ha="right")
    fig.save()
