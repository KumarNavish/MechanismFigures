import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
d = mf.run("sim.cpp"); fig = mf.Paper(171, 66)
ax = fig.panel(11, 3, 82, 49, "step size $\\times$ curvature", "momentum $\\beta$", "(a) Each pixel is one run", xscale="log", xlim=(1e-3, 10), ylim=(0, 1))
im = mf.heat(ax, d["map"], vmin=1, vmax=1000, log=True, bad="#fbe3df"); mf.scale(ax, im, "steps to divide the error by 10", (1, 10, 100, 1000))
b = np.linspace(0, 0.9999, 500); mf.theory(ax, 2 * (1 + b), b); mf.theory(ax, (1 - np.sqrt(b)) ** 2, b); mf.along(ax, (1 - np.sqrt(b)) ** 2, b, "theory", 0.72, off=2, halo=False); mf.say(ax, 6, 0.5, "blows\nup", mf.RED, halo=False)
k = 100; best = ((k ** 0.5 - 1) / (k ** 0.5 + 1)) ** 2
for lo, beta, col in ((2 / (1 + k), 0.025, mf.BLUE), ((1 - best ** 0.5) ** 2, best, mf.GREEN)):
    ax.plot([lo, lo * k], [beta, beta], "-", lw=4.5, color="white", zorder=7); ax.plot([lo, lo * k], [beta, beta], "o-", lw=2.2, ms=5, color=col, mec="white", mew=0.8, zorder=7.1)
mf.say(ax, 0.2, 0.09, "one problem, $\\kappa = 100$", halo=False); mf.say(ax, 0.33, 0.72, "the same problem", halo=False)
bx = fig.panel(121, 3, 47, 49, "curvature ratio $\\kappa$", "steps in the slowest direction", "(b) From one $\\kappa$ to all", xscale="log", yscale="log", xlim=(2, 3e4), ylim=(1, 1e5))
K, gd, hb = d["valleys"].T; q = np.geomspace(2, 3e4, 100)
for y, th, col, name in ((gd, np.log(10) * q / 2, mf.BLUE, "no momentum: $\\propto\\kappa$"), (hb, np.log(10) * q ** 0.5 / 2, mf.GREEN, "momentum: $\\propto\\sqrt{\\kappa}$")):
    mf.theory(bx, q, th); mf.along(bx, q, th, name, 0.62, col, off=4); bx.plot(K, y, "o", ms=4, color=col, mec="white", mew=0.5, zorder=7)
fig.save()
