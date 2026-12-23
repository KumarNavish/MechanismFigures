import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
d = mf.run("sim.cpp"); n = len(d["after"]); x, y = d["after"].T; w = ((x - 1.9) ** 2 + y ** 2) / .66 ** 2 < (x ** 2 + y ** 2) / .4 ** 2; print("in the wide hole:", w.sum(), "of", n)
fig = mf.Paper(171, 58)
for k, (s, t) in enumerate((("before", "two equally deep holes,\nall %d marbles in the narrow one" % n), ("after", "after shaking,\n%d are in the wide one" % w.sum()))): fig.scene("scene.cpp", s, 1 + 61 * k, 0, data=d); fig.text(30 + 61 * k, 48, t, 9.5, ha="center")
ax = fig.panel(134, 4, 35, 38, "how much wider the hole is", "share of marbles in it", "", xlim=(.95, 2.45), ylim=(0, 1.04), xticks=(1, 1.5, 2), yticks=(0, .5, 1)); ax.minorticks_off(); r = np.linspace(1, 2.45, 100)
for q, c, t, at in ((2, mf.BLUE, "2 dimensions", .62), (10, mf.VIOLET, "10 dimensions", .62)): _, a, share, _ = d["share"][d["share"][:, 0] == q].T; mf.theory(ax, r, r ** q / (1 + r ** q)); mf.along(ax, r, r ** q / (1 + r ** q), t, at, c, off=-9); ax.plot(a, share, "o", ms=5, color=c, mec="white", mew=.6, zorder=7)
fig.save()
