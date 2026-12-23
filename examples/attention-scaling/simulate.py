"""Everything drawn in the figure: q, k ~ N(0,1) i.i.d., 3 keys. Writes the CSV files that scene.cpp and figure.py read."""
import numpy as np
D, K = 1024, 3
def softmax(s):
    e = np.exp(s - s.max(-1, keepdims=True)); return e / e.sum(-1, keepdims=True)
DIV = [("none", lambda d: 1.0), ("sqrt", lambda d: d ** .5), ("full", lambda d: float(d))]

# a, b: one query and three keys, partial sums over the dimensions. The first seed (of 0, 1, 2...) that is readable:
# the lead changes hands, and the end scores are typical and well apart.
for seed in range(20000):
    r = np.random.default_rng(seed); q = r.standard_normal(D); k = r.standard_normal((K, D))
    walk = np.vstack([np.zeros(K), np.cumsum(k * q, 1).T]); s = walk[-1]; o = np.sort(s)[::-1]
    if s.argmax() == 0 and 28 < o[0] < 42 and 14 < o[0] - o[1] < 24 and 14 < o[1] - o[2] < 40 and s.argsort()[1] == 1 \
       and walk[256].argmax() == 1 and walk[256].max() - np.sort(walk[256])[1] > 8 and abs(walk).max() < 60: break
np.savetxt("walk.csv", walk, delimiter=",", fmt="%.4f")
print("seed", seed, "end scores", s)
for n, f in DIV: print(n, softmax(s / f(D)).round(4))

# c: 200 queries, each with its own three keys, d = 1024
r = np.random.default_rng(1); q = r.standard_normal((200, 1, D)); k = r.standard_normal((200, K, D)); S = (q * k).sum(-1)
for n, f in DIV:
    w = softmax(S / f(D)); np.savetxt(f"w_{n}.csv", w, delimiter=",", fmt="%.6f")
    print(n, "max>0.99:", (w.max(1) > .99).sum(), "mean gradient", (1 - (w ** 2).sum(1)).mean(), "range of w", w.min(), w.max())

# d: means over 20000 queries for each d
rows = []
r = np.random.default_rng(2)
for d in [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096]:
    S = []
    for _ in range(20):
        # exact and cheap: given q, the scores are |q| times independent normals
        S.append(np.sqrt(r.chisquare(d, (1000, 1))) * r.standard_normal((1000, K)))
    S = np.concatenate(S); row = [d]
    for n, f in DIV:
        w = softmax(S / f(d)); row += [(1 - (w ** 2).sum(1)).mean(), w.std()]
    rows.append(row)
np.savetxt("trend.csv", rows, delimiter=",", fmt="%.5f", header="d,grad_none,sd_none,grad_sqrt,sd_sqrt,grad_full,sd_full"); print(np.array(rows).round(3))
