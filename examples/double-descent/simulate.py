"""Fit 8 noisy points with p waves, cos(pi k x) for k = 0 ... p-1, wave k scaled by 1/k. Smallest-norm least squares."""
import numpy as np
N, SIGMA, PMAX, DRAWS, J, UP, ALPHA = 8, .2, 800, 1000, 4, .4, 3   # ALPHA: how even the gaps between the points are (1 = uniformly random points)
f = lambda x: np.sin(2 * np.pi * x); xt = np.linspace(0, 1, 401); PS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 17, 22, 30, 45, 80, 160, 400, 800]
k = np.arange(PMAX); phi = lambda t: np.cos(np.pi * np.outer(t, k)) / np.maximum(k, 1.)
def draw(seed):
    r = np.random.default_rng(seed); x = np.cumsum(r.dirichlet([ALPHA] * (N + 1)))[:N]; return x, f(x) + SIGMA * r.normal(size=N)
solve = lambda x, p: np.linalg.pinv(phi(x)[:, :p], rcond=1e-12)
if __name__ == "__main__":
    R = np.zeros((DRAWS, len(PS), 4)); T = phi(xt)
    for s in range(DRAWS):
        x, y = draw(s); F = phi(x)
        for i, p in enumerate(PS):
            M = T[:, :p] @ np.linalg.pinv(F[:, :p], rcond=1e-12); g = M @ y; R[s, i] = np.mean((g - f(xt)) ** 2), np.abs(g).max(), UP * np.abs(M[:, J]).max(), np.sqrt(np.mean((F[:, :p] @ (np.linalg.pinv(F[:, :p], rcond=1e-12) @ y) - y) ** 2))
    m = np.median(R, 0); q = np.quantile(R[..., 0], [.25, .75], 0); i = [PS.index(p) for p in (4, 8, 800)]; gap = np.array([np.diff(draw(s)[0]).min() for s in range(DRAWS)]); o = np.argsort(9 * (gap < .035) + np.abs(np.log(R[:, i][..., :3] / m[i][..., :3])).sum((1, 2)))
    print(np.c_[PS, m.round(3)]); print(o[:8], R[o[:3]][:, i].round(2)); np.savez("sim.npz", PS=PS, m=m, q=q, o=o)
