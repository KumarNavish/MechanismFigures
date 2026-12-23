import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
fig = mf.Figure(180, 110)
KEY = [mf.BLUE, mf.ORANGE, mf.VIOLET]; NONE, ROOT, FULL = mf.RED, mf.GREEN, mf.INK
walk = np.loadtxt("walk.csv", delimiter=","); d = np.arange(1025); T = np.loadtxt("trend.csv", delimiter=",")
softmax = lambda s: (e := np.exp(s - s.max(1, keepdims=True))) / e.sum(1, keepdims=True)

# a
fig.title(3, 6, "a", "A score adds d random products: its spread grows as √d")
ax = fig.plot(13, 9.5, 74, 30)
ax.fill_between(d, -d**.5, d**.5, color="#d3e4fb", lw=0)
for D in (64, 256, 1024):
    sd = D**.5; y = np.linspace(-2.5, 2.5, 200) * sd; w = 1000 / sd * np.exp(-(y / sd)**2 / 2)
    ax.fill_betweenx(y, D, D + w, color="#a8e6cf", alpha=.75, lw=0, zorder=2); ax.plot(D + w, y, color="#0b7a53", lw=.7, zorder=2.1)
    ax.plot([D, D], [-sd, sd], color="#0b7a53", lw=1.6, solid_capstyle="butt", zorder=5)
    ax.text(D + (62 if D==64 else 12), (-1.35 if D > 64 else -2.2) * sd - 8, f"±{sd:.0f}", color="#0b6a48", fontsize=7.5, weight="bold", va="center", zorder=6)
for k in range(3):
    ax.plot(d, walk[:, k], color=KEY[k], lw=1.1, zorder=4); ax.plot(1024, walk[-1, k], "o", color=KEY[k], ms=4.5, zorder=6, mec="white", mew=.5)
    ax.text(1092, walk[-1, k], f"key {k+1}: {walk[-1, k]:.0f}".replace("-", "−"), color=KEY[k], va="center", fontsize=7.5, weight="bold", zorder=6)
ax.text(900, -22, "± √d", color="#0b6a48", fontsize=7.5, weight="bold", ha="center", va="center", zorder=6)
ax.text(655, -61, "signs differ, steps partly cancel:\nd × 4 only doubles the spread", color="#0b6a48", fontsize=7, ha="center", va="center", linespacing=1.25)
ax.annotate("each step: one\nproduct $q_i k_i$, variance 1", (150, walk[150, 1] + 2), (360, 60), fontsize=7, va="center", color=mf.ORANGE, linespacing=1.3, arrowprops=dict(arrowstyle="-", color=mf.ORANGE, lw=.7, shrinkB=1, shrinkA=0, relpos=(0, .2)))
ax.set(xlim=(0, 1290), ylim=(-90, 82), xticks=[0, 64, 256, 512, 1024], yticks=[-60, -30, 0, 30, 60], xlabel="dimensions added so far, d"); ax.set_ylabel("score q·k", labelpad=0)
ax.spines["bottom"].set_bounds(0, 1024)

# b
fig.title(94, 6, "b", "Softmax turns a gap g into a ratio exp(g)")
gap = walk[-1, 0] - walk[-1, 1]
for i, (s, c, name, r) in enumerate([(1, NONE, "raw", "e²⁴"), (np.sqrt(np.maximum(d, 1)), ROOT, "÷ √d", f"{np.exp(gap/32):.1f}"), (np.maximum(d, 1), FULL, "÷ d", f"{np.exp(gap/1024):.2f}")]):
    W = softmax(walk / np.reshape(s, (-1, 1))); y0_ = 12.8 + i * 9.4
    ax = fig.plot(108, y0_, 46, 7.8)
    ax.stackplot(d, W.T[::-1], colors=KEY[::-1], lw=0); ax.set(xlim=(0, 1024), ylim=(0, 1), yticks=[], xticks=[0, 512, 1024] if i == 2 else []); ax.spines[:].set_visible(False); ax.tick_params(length=0)
    if i == 2: ax.set_xlabel("dimensions d")
    fig.text(106.5, y0_ + 4.9, name, color=c, ha="right", weight="bold", size=8.5)
    fig.text(156, y0_ + 4.9, f"{[gap, gap/32, gap/1024][i]:.{[0,2,2][i]}f}", color=mf.INK); fig.text(164.5, y0_ + 4.9, r, color=mf.INK, weight="bold")
fig.text(108, 11.4, "weight of each key", color=mf.SOFT, size=6.8); fig.text(156, 11.4, "gap g", color=mf.SOFT, size=6.8); fig.text(164.5, 11.4, "ratio exp(g)", color=mf.SOFT, size=6.8)

fig.text(159.5, 45.6, "keys 1 and 2,\nat d = 1024", color=mf.SOFT, size=6.8)

# c
fig.title(3, 53, "c", "200 queries at d = 1024: only ÷ √d keeps them both high and apart")
S = {n: fig.scene("scene.cpp", n, x, 55.8) for n, x in (("none", 1), ("sqrt", 47), ("full", 93))}
for n, x, c, t, u in (("none", 24.5, NONE, "raw scores", "one key takes all:\ngradient 0.02, learning stops"), ("sqrt", 70.5, ROOT, "÷ √d", "weights shared, queries differ:\ngradient 0.52"), ("full", 116.5, FULL, "÷ d", "every query gets 1/3, 1/3, 1/3:\nthe scores no longer matter")):
    fig.text(x, 59.6, t, color=c, ha="center", weight="bold", size=9); fig.text(x, 104.6, u, color=c, ha="center", size=7)
a = S["none"]
for k, n, dx, dy in ((0, 46, 12.5, 1.5), (1, 69, -.5, 9.5), (2, 70, 2, 9.5)):
    p = a.at(a.marks[f"c{k}"]) if hasattr(a, "marks") else a.at(f"c{k}"); fig.text(p[0] + dx, p[1] + dy, f"{n} on key {k+1}", color=KEY[k], ha="center", size=7, weight="bold")
for g in (.2, .4, .6):   # contour values, on the front leg of the empty vault
    r = ((2/3 - g) / (2/3))**.5; S["full"].label((0, -r, 1.35 * g), f"gradient {g}" if g == .2 else f"{g}", dx=6 + 4 * (g > .3) , dy=1.5, color=mf.SOFT, size=6.8)
S["full"].label("c0", "0", dx=6, dy=0, color=mf.SOFT, size=6.8)
S["full"].label("all", "all 200", dx=10, dy=-5)
S["sqrt"].label((0, 0, 1.35 * 2/3), "height = gradient", dx=9, dy=-5, color=mf.SOFT, size=6.8)

# d
fig.title(143, 53, "d", "Only ÷ √d holds both")
for y0_, col, name, top in ((61, 1, "gradient strength", .8), (83, 2, "weights differ by query", .55)):
    ax = fig.plot(149, y0_, 21, 16)
    for i, c in enumerate((NONE, ROOT, FULL)): ax.plot(T[:, 0], T[:, col + 2 * i], color=c, lw=2 if i == 1 else 1.2)
    ax.set_xscale("log"); ax.set(ylim=(0, top), xlim=(1, 4096), yticks=[0, .5], yticklabels=["0", "0.5"], xticks=[1, 64, 4096], xticklabels=["1", "64", "4096"]); ax.minorticks_off()
    if col == 2: ax.set_xlabel("dimensions d")
    else: ax.set_xticklabels([])
    fig.text(149, y0_ - 1.3, name, color=mf.INK, size=7)
    for i, (c, n) in enumerate(((NONE, "raw"), (ROOT, "÷ √d"), (FULL, "÷ d"))): fig.text(171, y0_ + 16 * (1 - T[-1, col + 2 * i] / top) + .8, n, color=c, size=7, weight="bold")
fig.save()
