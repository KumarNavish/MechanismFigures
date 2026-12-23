import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf
fig = mf.Figure(120, 100)
a = fig.scene("scene.cpp", "shadows", 5, 8)
fig.title(4, 6, "", "Each view is right, and none of them identifies the solid")
a.label("circle", "a disc", dx=14, dy=8, color=mf.BLUE)
a.label("square", "a square", dx=14, dy=-9, color=mf.BLUE)
a.label("triangle", "a triangle", dx=-6, dy=24, color=mf.BLUE)
fig.save()
