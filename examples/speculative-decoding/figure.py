import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
fig = mf.Figure(180, 70); a = fig.plot(0, 0, 180, 70); a.set(xlim=(0, 180), ylim=(70, 0)); a.axis("off"); L, S, G = 50, 6, 1.5
def block(x, y, w, c, word=None, col=mf.INK, dy=17, size=10): a.add_patch(mf.plt.Rectangle((x, y), w - G, 11, color=c, lw=0)); word and a.text(x + (w - G) / 2, y + dy, word, ha="center", color=col, fontsize=size, weight="bold")
fig.text(5, 7, "The large model alone: one word per pass", 11, weight="bold")
for k, w in enumerate(["on", "the", "mat"]): block(5 + L * k, 11, L, mf.BLUE, w, mf.BLUE)
fig.text(5, 44, "A small model guesses ahead, one large pass checks every guess", 11, weight="bold")
for k in range(3): block(5 + S * k, 48, S, mf.ORANGE)
a.text(5, 65, "on the floor", ha="left", color=mf.TEXT[mf.ORANGE], fontsize=9, weight="bold")
block(5 + 3 * S, 48, L, mf.BLUE); x = 5 + 3 * S + L + 3
for w, c, dx in (("on", mf.TEXT[mf.ORANGE], 9), ("the", mf.TEXT[mf.ORANGE], 11), ("floor", mf.RED, 15), ("mat", mf.BLUE, 0)):
    a.text(x, 55.5, w, color=c, fontsize=11, weight="bold"); w == "floor" and a.plot([x - 1, x + 11], [54, 54], color=mf.RED, lw=1.6); x += dx
a.annotate("", (175, 66), (150, 66), arrowprops=dict(arrowstyle="-|>", color=mf.SOFT, lw=1.2)); a.text(148, 67.2, "time", color=mf.SOFT, fontsize=9, ha="right")
fig.save()
