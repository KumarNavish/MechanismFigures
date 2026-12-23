"""Why rotary position embedding sees only relative position. Run: python3 figure.py"""
import sys; sys.dont_write_bytecode = True; import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
from matplotlib.patches import Wedge, Rectangle, FancyBboxPatch

D = 16                                                     # vector size: 8 pairs
theta = 10000.0 ** (-2 * np.arange(D // 2) / D)            # radians per word, for pair k
MID, FAST, SLOW = theta[1], theta[0], theta[3]
DEG = np.degrees(MID)
KEY, QRY, GAP, SCORE = mf.BLUE, mf.ORANGE, mf.VIOLET, mf.GREEN
KEY0, QRY0 = mf.SKY, mf.PEACH

CASES = [("Then the cat at last sat", (), "“sat” is 3 words after “cat”", "their turns differ by 3 steps"),
         ("It was late and then the cat at last sat", range(0, 4), "4 words added in front", "both arrows turn 4 more (dark): same score"),
         ("Then the cat in the red hat at last sat", range(3, 7), "4 words added in between", "only “sat” turns 4 more (dark): new score")]

fig = mf.Figure(180, 110); T = fig.top
fig.f.canvas.draw(); R = fig.f.canvas.get_renderer()
def width(s, **k):
    t = T.text(0, 0, s, **k); w = t.get_window_extent(R).width / fig.f.dpi * 25.4; t.remove(); return w

fig.title(3, 6, "a", "Each word’s arrow turns a step for every word before it. The score sees only the angle between the two.")
W, R1, R2, RQ, A = 54, 16.6, 19.6, 23.0, 15.6
for i, (sent, added, head, sub) in enumerate(CASES):
    x0 = 4 + 60 * i; words = sent.split(); c, s = words.index("cat"), words.index("sat")
    fig.text(x0, 14.2, head, 8.5, weight="bold"); fig.text(x0, 18.2, sub, 7.5)
    # the sentence, with the position of each word below it
    x = x0; pos = []
    for j, w in enumerate(words):
        b = "bold" if j in (c, s) else "normal"; ww = width(w, fontsize=7.5, weight=b); pos.append((x, ww))
        if j in (c, s):
            T.add_patch(FancyBboxPatch((x - .1, 23.6), ww + .2, 3.7, boxstyle="round,pad=.35", fc=KEY0 if j == c else QRY0, ec="none", zorder=0))
        fig.text(x, 26.6, w, 7.5, KEY if j == c else QRY if j == s else mf.INK, b, halo=False)
        fig.text(x + ww / 2, 30.9, str(j), 6.8, KEY if j == c else QRY if j == s else mf.SOFT, b, ha="center", halo=False); x += ww + 1.25
    if added:
        a, b = pos[added[0]][0], sum(pos[added[-1]]); T.plot([a, a, b, b], [23.2, 22.3, 22.3, 23.2], color=mf.INK, lw=.9)
    # the dial: position 0 points left, turning is clockwise, one sector for one word
    cx, cy = x0 + 27, 58.5
    pt = lambda r, n: (cx - r * np.cos(n * MID), cy - r * np.sin(n * MID))
    for n, r, light, dark in ((c, R2, KEY0, KEY), (s, RQ, QRY0, QRY)):
        for j in range(n):
            T.add_patch(Wedge((cx, cy), r, 180 + j * DEG, 180 + (j + 1) * DEG, width=R2 - R1, fc=dark if j in added else light, ec="white", lw=.9, zorder=1))
    T.add_patch(Wedge((cx, cy), A - 1.2, 180 + c * DEG, 180 + s * DEG, fc=mf.LILAC, ec="none", zorder=1))
    T.plot([cx - RQ - 1.2, cx], [cy, cy], color=mf.INK, lw=.8, ls=(0, (2, 1.6)), zorder=2)
    for n, col in ((c, KEY), (s, QRY)):
        T.annotate("", pt(A + .7, n), (cx, cy), arrowprops=dict(arrowstyle="-|>,head_width=.24,head_length=.5", lw=2, color=col, shrinkA=0, shrinkB=0), zorder=4)
    T.plot([cx], [cy], "o", ms=4, color=mf.INK, zorder=5)
    g = pt(10.3, (c + s) / 2); fig.text(g[0], g[1], f"{s - c}\nsteps" if s - c < 5 else f"{s - c} steps", 7.5, GAP, "bold", ha="center", va="center", halo=False)
    for n, r, col in ((c, (R1 + R2) / 2, KEY), (s, (R2 + RQ) / 2 + .1, QRY)):   # how far each arrow has turned, at the end of its track
        if n == 9: fig.text(cx + 21.6, cy - 2.4, "9 steps", 7.5, col, "bold", ha="center", halo=False); continue
        e = n + np.degrees(5.6 / r) / DEG; q = pt(r, e)
        fig.text(q[0], q[1], f"{n} steps", 7.5, col, "bold", ha="center", va="center", halo=False, rotation=90 - e * DEG, rotation_mode="anchor")
    # the score of this pair
    v = np.cos((s - c) * MID); bx, by, h = cx, 65.2, 3.2; u = 17
    T.add_patch(Rectangle((bx - u, by), 2 * u, h, fc=mf.QUIET, ec="none")); T.add_patch(Rectangle((bx, by), v * u, h, fc=SCORE, ec="none"))
    T.plot([bx, bx], [by - .7, by + h + .7], color=mf.INK, lw=.9)
    fig.text(bx - u - 1.5, by + 2.6, "score", 7.5, SCORE, ha="right"); fig.text(bx + u + 1.5, by + 2.7, f"{v:+.2f}".replace("-", "−"), 8.5, SCORE, "bold")
    for t, k in (("−1", -1), ("0", 0), ("1", 1)): fig.text(bx + k * u, by + 6.4, t, 6.8, mf.SOFT, ha="center")
    print(sent, c, s, (s - c) * DEG, v)
fig.text(4, 62.2, "both start here", 7, mf.SOFT); fig.text(124, 62.2, "starting apart would only add a fixed angle", 7, mf.SOFT)
fig.text(35, 44.8, "arrow: a pair of", 7, mf.SOFT); fig.text(35, 47.8, "numbers from the", 7, mf.SOFT)
fig.text(35, 51, "query of “sat”", 7.5, QRY, "bold"); fig.text(35, 54.4, "key of “cat”", 7.5, KEY, "bold")
fig.text(35, 58.6, "1 step = 18° for this pair", 7, mf.SOFT); fig.text(35, 61.9, "score = cosine of angle", 7, SCORE)

fig.title(3, 79, "b", "One turning speed confuses some gaps, so a vector holds many arrows, each with its own speed.")
gaps = np.linspace(0, 60, 1500); G = (2, 3, 47)
for x0, th, name, words in ((4, FAST, "Fast pair, 57° a word:", "tells gap 2 from 3, confuses 3 with 47"), (94, SLOW, "Slow pair, 1.8° a word:", "confuses gap 2 with 3, tells 3 from 47")):
    fig.text(x0, 84.4, name, 7.5, weight="bold"); fig.text(x0 + width(name, fontsize=7.5, weight="bold") + 1.2, 84.4, words, 7.5)
    same = (3, 47) if th == FAST else (2, 3)
    ax = fig.plot(x0 + 9, 86.8, 73, 10.6); ax.plot(gaps, np.cos(gaps * th), color=SCORE, lw=1.2, clip_on=False)
    ax.plot(same, np.cos(np.array(same) * th), color=GAP, lw=.8, ls=(0, (2, 1.6)), zorder=5); ax.axhline(0, color=mf.CONTEXT, lw=.6, zorder=0)
    print(name, [round(float(np.cos(g * th)), 3) for g in G])
    for g in G: ax.plot([g], [np.cos(g * th)], "o", ms=5, color=GAP, mec="white", mew=.6, zorder=6, clip_on=False)
    ax.set(xlim=(-2, 60), ylim=(-1.05, 1.05), xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[-1, 0, 1], yticklabels=["−1", "0", "1"])
    ax.tick_params(labelsize=6.8, pad=1.5); ax.spines["bottom"].set_position(("outward", 10.5))
    ax.set_ylabel("score", color=mf.TEXT[SCORE], fontsize=7.5, labelpad=0)
    P = lambda g: (x0 + 9 + 73 * (g + 2) / 62, 86.8 + 10.6 * (1.05 - np.cos(g * th)) / 2.1)
    for g, dx, dy in ((2, -1.1, .9), (3, 0, 3.4), (47, 0, 3.4)) if th == FAST else ((2, -1, 4.2), (3, 1, 4.2), (47, 1.5, -1)):
        px, py = P(g); fig.text(px + dx, py + dy, str(g), 7.5, GAP, "bold", ha="right" if dx < 0 else "left" if dx else "center")
fig.text(90, 108.2, "gap between the two words, in words", 7.5, GAP, ha="center")
fig.save()
