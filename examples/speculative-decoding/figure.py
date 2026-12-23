import sys; sys.dont_write_bytecode = True; import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch
# ---- the worked case, in tenths of probability
WORDS = ["mat", "sofa", "floor", "roof"]
P = np.array([5, 3, 1, 1]); CASES = [("Good draft", np.array([4, 2, 3, 1])), ("Poor draft", np.array([1, 1, 4, 4]))]
G = 4; tokens = lambda a: sum(a**k for k in range(G + 1))          # = (1 - a^(g+1)) / (1 - a)
for n, q in CASES:
    a = np.minimum(P, q).sum() / 10; r = np.maximum(P - q, 0)
    assert np.allclose(np.minimum(P, q) / 10 + (1 - a) * r / r.sum(), P / 10); print(n, a, round(tokens(a), 3))
OR, BL, RD = mf.ORANGE, mf.BLUE, mf.RED
fig = mf.Figure(180, 110); C = fig.canvas
def box(x, y, w, h, fc, **k): C.add_patch(Rectangle((x, y), w, h, **{"fc": fc, "ec": "white", "lw": .8, **k}))
def chip(x, y, s, col, out=False):
    C.add_patch(FancyBboxPatch((x + .5, y - 1.9), 9, 3.8, boxstyle="round,pad=0,rounding_size=.9", fc="white" if out else col, ec=col, lw=1))
    fig.text(x + 5, y, s, 7, RD if out else (mf.INK if col == OR else "white"), "bold", ha="center", va="center", halo=False)
    if out: C.plot([x + 1.5, x + 8.5], [y, y], color=RD, lw=1)

# ---- a: same clock left and right
fig.title(3, 6, "a", "A large pass over many tokens takes as long as over one, so let it check four guesses at once")
PASS, D, Y, DY = 21, .1, 20, 5.2
rows = [Y + DY * i for i in range(4)]
fig.text(8, 14, "Large model alone", weight="bold"); fig.text(35, 14, "3 passes, 3 tokens")
fig.text(88.5, 14, "Small model drafts, large model checks", weight="bold"); fig.text(141.5, 14, "1 pass, 3 tokens")
X = 8
for i, w in enumerate(["on", "the", "mat"]):
    box(X + i * PASS, rows[i] - 2.3, PASS, 4.6, BL); fig.text(X + (i + .5) * PASS, rows[i], "large pass", 7, "white", ha="center", va="center", halo=False)
    chip(X + (i + 1) * PASS + .6, rows[i], w, BL)
fig.text(8, rows[3] + 1, "“The cat sat …”", color=mf.SOFT, va="center")
X2 = 99; T = X2 + 4 * D * PASS
for i, w in enumerate(["on", "the", "floor", "and"]):
    chip(88, rows[i], w, OR); box(X2 + i * D * PASS, rows[i] - 2.3, D * PASS, 4.6, OR, lw=.4)
    if i < 3: C.plot([X2 + (i + 1) * D * PASS, T], [rows[i]] * 2, color=OR, lw=.8)
box(T, rows[0] - 2.3, PASS, 3 * DY + 4.6, BL); fig.text(T + PASS / 2, (rows[0] + rows[3]) / 2, "one large pass\nchecks all four", 7, "white", ha="center", va="center", halo=False)
O = T + PASS + 1.5
chip(O, rows[0], "on", OR); fig.text(O + 11, rows[0], "kept", va="center")
chip(O, rows[1], "the", OR); fig.text(O + 11, rows[1], "kept", va="center")
chip(O, rows[2], "floor", RD, True); fig.link((O + 10.3, rows[2]), (O + 14, rows[2])); chip(O + 14.3, rows[2], "mat", BL); fig.text(O + 25, rows[2], "redrawn", va="center", color=BL)
chip(O, rows[3], "and", RD, True); fig.text(O + 11, rows[3], "dropped: follows “floor”", va="center", color=RD)
ya = rows[3] + 4.6
for x0, n in ((X, 3), (X2, 1.4)):
    fig.link((x0, ya), (x0 + n * PASS + (4 if n == 3 else 0), ya), color=mf.SOFT, lw=.7)
fig.text(X + 3 * PASS + 5, ya, "time", color=mf.SOFT, va="center"); fig.text(X2 - 1.5, ya, "time", color=mf.SOFT, va="center", ha="right"); fig.text(O + .5, ya + .3, "All four kept: it adds a fifth", va="center")

# ---- b: blocks
YB = 48
fig.text(3, YB + 6.6, "“… sat on the”", color=mf.SOFT)
fig.title(3, YB, "b", "Why redrawing “floor” is exact: the cut is always as big as the gaps")
CX, W, H = [27, 66, 105], 7.3, 3.6
for x, s in zip(CX, ["Ten draws by the draft", "Cut what is over the line", "Redraw only into the gaps"]): fig.text(x - 1, YB + 6.6, s, weight="bold")
for r, (name, q) in enumerate(CASES):
    base = YB + 28.8 + 25.7 * r; keep = np.minimum(P, q); n = 10 - keep.sum()
    fig.text(3, base - 13, name, 8.5, weight="bold"); fig.text(3, base - 9, f"{10 - n} of 10 kept")
    for c, x in enumerate(CX):
        for i in range(4):
            for k in range(max(P[i], q[i])):
                at = (x + i * W, base - (k + 1) * H, W, H)
                if k < keep[i] or (c == 0 and k < q[i]): box(*at, OR)
                elif k < q[i] and c == 1: box(*at, mf.ROSE, ec="white"); C.plot([at[0] + 2.4, at[0] + W - 2.4], [at[1] + .8, at[1] + H - .8], color=RD, lw=1.1); C.plot([at[0] + 2.4, at[0] + W - 2.4], [at[1] + H - .8, at[1] + .8], color=RD, lw=1.1)
                elif k < P[i] and c == 1: box(at[0] + .5, at[1] + .5, W - 1, H - 1, "white", ec=BL, lw=.8, ls=(0, (2, 1.5)))
                elif k < P[i] and c == 2: box(*at, BL)
            fig.text(x + (i + .5) * W, base + 3.2, WORDS[i], 7, ha="center")
        xs = np.repeat(x + W * np.arange(5), 2)[1:-1]; C.plot(xs, base - H * np.repeat(P, 2), color="#123f8f", lw=2.2, solid_joinstyle="miter", zorder=6)
        C.plot([x, x + 4 * W], [base, base], color=mf.SOFT, lw=.7)
    fig.text(CX[1] + 1.15 * W, base - 4.35 * H, f"{n} gaps", color=BL, weight="bold")
    fig.text(CX[1] + (3.5 if r else 2.5) * W, base - (4.3 if r else 3.25) * H, f"{n} cut", color=RD, weight="bold", ha="center")
    if r == 0: fig.text(CX[1] + 3.15 * W, base - 2.25 * H, "chance to\nkeep: 1/3", 7)
    fig.text(CX[2] + 1.2 * W, base - 3.6 * H, f"{n} redrawn", color=BL, weight="bold")
    fig.text(CX[2] + 2.15 * W, base - 1.6 * H, "= large model", weight="bold", size=7)
fig.text(CX[0] + 1.2 * W, YB + 28.8 - 4.15 * H, "line: ten draws by\nthe large model", 7, "#123f8f")

# ---- c
fig.title(143, YB, "c", "Worse draft: still\nexact, only slower")
ax = fig.plot(149, YB + 17.5, 27, 34); a = np.linspace(0, 1, 200); ax.plot(a, tokens(a), color=mf.INK, lw=1.6)
for (n, q), dx in zip(CASES, (-.06, .15)):
    s = np.minimum(P, q).sum() / 10; ax.plot(s, tokens(s), "o", color=mf.INK, ms=6, mec="white", zorder=5)
    ax.text(s + dx, tokens(s) + (.25 if dx < 0 else -.45), f"{n}\n{tokens(s):.2f}", ha="right" if dx < 0 else "left", fontsize=7, weight="bold", linespacing=1.2)
ax.axhline(1, color=BL, lw=1, ls=(0, (3, 2))); ax.text(1, .62, "large model alone", color=mf.TEXT[BL], fontsize=6.5, ha="right", va="center")
ax.set(xlim=(0, 1.02), ylim=(0, 5.2), xticks=[0, .4, .8, 1], yticks=[0, 1, 2, 3, 4, 5], xlabel="share of guesses kept"); ax.set_xticklabels(["0", "0.4", "0.8", "1"])
fig.text(145, YB + 14.5, "tokens per large pass", 7)
fig.save()
