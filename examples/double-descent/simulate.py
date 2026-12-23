"""Random cosine features in one dimension, minimum-norm least squares. Writes sim.npz."""
import numpy as np
N, SIGMA, SCALE, DF, LAM, PMAX, DRAWS = 12, .3, 20., 2, 1., 1200, 400
f = lambda x: np.sin(2*np.pi*x)
xt = np.linspace(0, 1, 401)
PS = sorted({*range(2, 31), 34, 40, 48, 60, 80, 110, 150, 220, 320, 480, 700, PMAX})
def draw(seed):
    r = np.random.default_rng(seed); x = (np.arange(N) + r.random(N))/N
    w = SCALE*r.standard_t(DF, PMAX); b = 2*np.pi*r.random(PMAX); e = r.normal(size=N)
    phi = lambda t: np.sqrt(2)*np.cos(np.outer(t, w) + b)
    return x, f(x), f(x) + SIGMA*e, phi(x), phi(xt)
def fit(F, y, lam=0.):
    U, s, V = np.linalg.svd(F, full_matrices=False)
    return V.T@((U.T@y)*s/(s*s + lam)), s[-1]
if __name__ == "__main__":
    R = np.zeros((DRAWS, len(PS), 7))   # test, train, norm, smallest sv, test clean, test ridge, max|f|
    for k in range(DRAWS):
        x, c, y, F, T = draw(k)
        for i, p in enumerate(PS):
            v, s = fit(F[:, :p], y); g = T[:, :p]@v; v0 = fit(F[:, :p], c)[0]; vr = fit(F[:, :p], y, LAM)[0]
            R[k, i] = [np.mean((g-f(xt))**2), np.mean((F[:, :p]@v-y)**2), np.linalg.norm(v), s,
                       np.mean((T[:, :p]@v0-f(xt))**2), np.mean((T[:, :p]@vr-f(xt))**2), abs(g).max()]
    m = np.median(R, 0); i = [PS.index(p) for p in (6, 12, PMAX)]
    for a, p in zip(i, (6, 12, PMAX)): print(p, m[a].round(4))
    # displayed draw: the one closest to the median test error at the three sizes shown
    d = np.abs(np.log(R[:, i, 0]/m[i, 0])).sum(1) + np.abs(np.log(R[:, i, 2]/m[i, 2])).sum(1)
    o = np.argsort(d); print("typical draws", o[:12]); 
    for k in o[:12]: print(k, R[k, i, 0].round(3), R[k, i, 2].round(2), R[k, i, 6].round(2))
    np.savez_compressed("sim.npz", PS=PS, R=R.astype("f4"), order=o)
