import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf
fig = mf.Figure(130, 90)
a = fig.scene("scene.cpp", "valley", 2, 7)
fig.title(4, 6, "", "The average of the weights lies below every iterate")
a.label("iterate", "every iterate sits\non a wall", dx=26, dy=6, color=mf.ORANGE)
a.label("avg", "mean of the losses", dx=-2, dy=-25, color=mf.ORANGE)
a.label("mean", "loss at the mean weights", dx=-9, dy=18, color=mf.VIOLET)
fig.save()
