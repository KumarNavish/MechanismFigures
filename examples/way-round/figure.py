import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
d = mf.run("sim.cpp"); L = d["along"][:, ::-1]; t = np.linspace(0, 1, L.shape[1]); print("highest loss: straight", L[::2].max(1).round(3), "round", L[1::2].max(1).round(3), "ends", L[:, [0, -1]].max().round(4))
fig = mf.Paper(171, 68); s = fig.scene("scene.cpp", "scene", 0, 0, data=d)
s.label("one", "network 2", 2, 1.4, leader=False, size=8.5); s.label("two", "network 1", -16, 13, size=8.5)
s.label("over", "over the hill", -17, -5, mf.RED, leader=False, size=9.5); s.label("round", "round it", 6, 6, mf.GREEN, leader=False, size=9.5)
ax = fig.panel(131, 10, 38, 42, "way from 1 to 2", "loss of the network", "", yscale="log", xlim=(0, 1), xticks=(0, .5), ylim=(0.005, 2))
for k, y in enumerate(L): ax.plot(t, y, color=(mf.RED, mf.GREEN)[k % 2], lw=2 if k // 2 == 4 else 0.6, zorder=5 if k // 2 == 4 else 3)
mf.say(ax, 0.5, 1.45, "over", mf.RED); mf.say(ax, 0.5, 0.0072, "round", mf.GREEN); fig.save()
