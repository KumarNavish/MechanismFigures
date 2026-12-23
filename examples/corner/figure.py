import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import brentq, linprog
from scipy.stats import norm
N, K, M, R = 100, 8, np.arange(4, 61, 4), 60                                    # 100 unknowns, 8 of them not zero, M measurements, R random problems for each M
def recovered(a):
    m, r = a; g = np.random.default_rng([m, r]); A = g.normal(size=(m, N)); x = np.zeros(N); x[g.choice(N, K, False)] = g.normal(size=K)
    c = linprog(np.ones(2 * N), A_eq=np.c_[A, -A], b_eq=A @ x, bounds=(0, None), method="highs").x; return [np.linalg.norm(z - x) < 1e-3 * np.linalg.norm(x) for z in (c[:N] - c[N:], np.linalg.pinv(A) @ (A @ x))]
def edge():                                                                    # Amelunxen, Lotz, McCoy, Tropp 2014: how sharp the corner is, counted in measurements
    t = brentq(lambda t: K * t - (N - K) * 2 * (norm.pdf(t) - t * norm.sf(t)), 1e-3, 10); return K * (1 + t * t) + (N - K) * 2 * ((1 + t * t) * norm.sf(t) - t * norm.pdf(t))
if __name__ == "__main__":
    f = pathlib.Path(__file__).with_name("build") / "runs.npy"
    if not f.exists():
        f.parent.mkdir(exist_ok=True)
        with ProcessPoolExecutor() as ex: np.save(f, np.reshape(list(ex.map(recovered, [(m, r) for m in M for r in range(R)], chunksize=20)), (len(M), R, 2)).mean(1))
    corner, ball = np.load(f).T; print(corner.round(2), ball.max(), "theory", edge())
    fig = mf.Paper(171, 64)
    for i, (name, words) in enumerate((("l2", "a ball touches anywhere:\nevery unknown is used"), ("l1", "a corner touches first:\nonly one unknown is used"))): s = fig.scene("scene.cpp", name, 1 + 61 * i, 0); fig.text(30 + 61 * i, 55, words, 9.5, ha="center"); s.label("wall", "all solutions", 5, -11, mf.ORANGE, leader=False, size=8.5)
    ax = fig.panel(135, 4, 34, 42, "measurements (100 unknowns)", "sparse answer found", "", xlim=(0, 62), ylim=(-.04, 1.06), xticks=(0, 20, 40, 60), yticks=(0, .5, 1)); ax.set_yticks([0, .5, 1], ["0%", "50%", "100%"]); ax.minorticks_off()
    ax.plot(M, corner, "-o", ms=5, lw=.8, color=mf.BLUE, mec="white", mew=.6, zorder=7); ax.plot(M, ball, "-o", ms=5, lw=.8, color=mf.INK, mec="white", mew=.6, zorder=7); mf.theory(ax, [edge()] * 2, [-.1, 1.1], "theory", .72, off=3)
    mf.say(ax, 47, .9, "corner", mf.BLUE); mf.say(ax, 48, .09, "ball"); fig.save()
