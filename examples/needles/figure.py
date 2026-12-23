import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
k = lambda A, B, s: np.exp(-((A[:, None] - B[None]) ** 2).sum(-1) / (2 * s * s))
def fit(X, y, w): a = np.linalg.solve(k(X, X, w) + 1e-10 * np.eye(len(X)), y); return lambda Z: k(Z, X, w) @ a          # the smoothest model of this width that gives every example its label
def data(rng, m=8, wrong=9): g = (np.arange(m) + .5) / m * 2 - 1; X = np.stack(np.meshgrid(g, g), -1).reshape(-1, 2) + rng.uniform(-.06, .06, (m * m, 2)); y = np.zeros(m * m); y[rng.choice(m * m, wrong, False)] = 1; return X, y
X, y = data(np.random.default_rng(11)); t = np.linspace(-1, 1, 640); Z = np.stack(np.meshgrid(t, t), -1).reshape(-1, 2); D = {"pts": np.c_[X, y]}; W = {"fat": .15, "thin": .035}
for name, w in W.items(): D[name] = fit(X, y, w)(Z).reshape(640, 640)
ws, E = np.sort(np.r_[np.geomspace(.01, .15, 9), .035]), []
for w in ws:                                                                                                         # share of 30,000 new points on which the model repeats a wrong label, 12 data sets
    e = []
    for q in range(12): r = np.random.default_rng(q); X, y = data(r); h = fit(X, y, w); e.append((h(r.uniform(-1, 1, (30000, 2))) > .5).mean()); assert ((h(X) > .5) == (y > .5)).all()
    E.append(np.mean(e))
line = lambda w: 9 * np.pi * 2 * np.log(2) * w ** 2 / 4; print(np.c_[ws, E, np.array(E) / line(ws)].round(4))          # area in which nine bumps of width w are higher than one half
fig = mf.Paper(171, 60)
S = []
for i, (name, words) in enumerate((("fat", "wide bumps:\nthe neighbours fall with them"), ("thin", "needles:\nalmost nobody else is hurt"))): s = fig.scene("scene.cpp", name, 1 + 62 * i, 0, data=D); fig.text(30 + 62 * i, 50.5, words, 9.5, ha="center"); S.append(s)
S[0].label("wrong", "wrong label, learned", 0, -4, mf.GOLD, leader=False, size=8.5); S[0].label("side", "answers\nwrongly", 6, 0, mf.ORANGE, leader=False, size=8.5)
ax = fig.panel(135, 4, 34, 38, "width of a bump", "new points answered wrongly", "", xscale="log", yscale="log", xlim=(.008, .2), ylim=(4e-4, .4)); ax.set_xticks([.01, .1], ["0.01", "0.1"]); ax.set_yticks([.001, .01, .1], ["0.1%", "1%", "10%"])
x = np.array([.008, .2]); mf.theory(ax, x, line(x), "area of the tips", .4, off=5); ax.plot(ws, E, "o", ms=5, color=mf.ORANGE, mec="white", mew=.6, zorder=7); fig.save()
