import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf
fig = mf.Figure(180, 66)
a, b, c = [fig.scene("scene.cpp", n, 60 * i, 8) for i, n in enumerate(["flat", "turning", "folded"])]
fig.title(3, 6, "", "Fold first, and one cut does the work of two")
a.label("cut", "cut 1", dx=-5, dy=9, color=mf.VIOLET); a.label("cut2", "cut 2", dx=-3, dy=10, color=mf.VIOLET)
b.label("crease", "the layer folds the sheet here", dx=2, dy=8)
c.label("cut", "one cut", dx=-5, dy=9, color=mf.VIOLET)
fig.save()
