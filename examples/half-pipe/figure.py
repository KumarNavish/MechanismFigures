import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
eta, lam, loss, T = mf.run("sim.cpp")["net"].T; q = lam * eta / 2; print(len(q), "networks; curvature x step size / 2 at the end:", q.round(3)); on = q > .97
fig = mf.Paper(171, 64); s = fig.scene("scene.cpp", "pipes", 0, 0)
for k, (c, w) in enumerate(((mf.RED, "too narrow:\nit climbs out"), (mf.GOLD, "just fits:\nit swings for ever"), (mf.GREEN, "wide enough:\nit settles"))): s.label("foot%d" % k, w, 0, 6, c, leader=False, size=9)
ax = fig.panel(129, 4, 40, 44, "step size", "valley width$^2$ where training ends", "", xscale="log", yscale="log", xlim=(0.02, 0.25), ylim=(0.01, 0.125)); ax.set_xticks([.03, .1, .2], ["0.03", "0.1", "0.2"]); ax.set_xticks([], minor=True); ax.set_yticks([.01, .03, .1], ["0.01", "0.03", "0.1"]); ax.set_yticks([], minor=True)
x = np.array([.01, .3]); mf.forbid(ax, x, x / 2, up=False); mf.theory(ax, x, x / 2, "just fits", .52, off=-7)
for m, c in ((on, mf.GOLD), (~on, mf.GREEN)): ax.plot(eta[m], 1 / lam[m], "o", ms=5, color=c, mec="white", mew=.6, zorder=7)
mf.say(ax, .12, .016, "too narrow", mf.RED, halo=False); mf.say(ax, .0225, .092, "%d networks\nlearn digits" % len(q), ha="left"); fig.save()
