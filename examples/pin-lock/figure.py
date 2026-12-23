import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf
fig = mf.Figure(180, 66)
for i, (name, head, sub) in enumerate([("right", "Right key", "All five joints on the line: it turns"), ("deep", "One cut too deep", "Upper pin crosses the line: stuck"), ("shallow", "One cut too shallow", "Lower pin crosses the line: stuck")]):
    X = 1 + 60 * i; fig.scene("scene.cpp", name, X, 14.5); fig.text(X + 3, 7, head, 11, mf.RED if i else mf.INK, "bold"); fig.text(X + 3, 13, sub, 8.5)
fig.save()
