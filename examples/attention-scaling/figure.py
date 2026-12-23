import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
K, D = 5, 64
soft = lambda s: np.exp(s - s.max()) / np.exp(s - s.max()).sum()
def draw(seed):
    r = np.random.default_rng(seed); return np.vstack([np.zeros(K), np.cumsum(r.standard_normal(D)[:, None] * r.standard_normal((D, K)), 0)])
# A typical query: spread and lead near the median of 4000, and no two dots on top of each other.
S = [draw(i) for i in range(4000)]; e = np.array([np.sort(s[-1])[::-1] for s in S]); q = np.c_[e.std(1), e[:, 0] - e[:, 1], S and [s[4].std() for s in S]]; m = np.median(q, 0)
bad = np.abs(np.log(q / m)).sum(1) + 9 * (np.diff(e, axis=1).max(1) > -2.2) + 9 * (np.abs(e[:, 0]) > 20); W = S[int(np.argmin(bad))]; s = W[-1]; order = np.argsort(-s); first, second = order[:2]
print(int(np.argmin(bad)), s.round(1), m, soft(s), soft(s / 8), soft(s / 64))
COL = [mf.SKY] * K; COL[first], COL[second] = mf.BLUE, mf.ORANGE; EDGE = ["#7fa9de"] * K; EDGE[first], EDGE[second] = mf.BLUE, mf.ORANGE

fig = mf.Figure(180, 110)
fig.title(3, 6, "a", "A score is a sum of d random\nproducts, so scores drift apart")
ax = fig.plot(12, 21, 38, 77); d = np.arange(D + 1); L = 21
ax.fill_between(d, -np.sqrt(d), np.sqrt(d), color=mf.QUIET, lw=0)
for k in order[::-1]: ax.plot(d, W[:, k], color=EDGE[k], lw=1.6 if k in (first, second) else 1); ax.plot([D], [s[k]], "o", color=COL[k], mec=EDGE[k], ms=6, clip_on=False, zorder=5)
ax.set(xlim=(0, D), ylim=(-L, L), xticks=[0, 4, 16, 64], xlabel="dimensions added, d", ylabel="score of each of 5 keys"); ax.yaxis.labelpad = 0
ax.text(26, -14, "shaded: typical\nsize, √d", color=mf.SOFT, fontsize=7.5)

fig.title(62, 6, "b", "Softmax gives almost nothing to a key\nmore than about 5 behind the leader")
X, WX, NX = 82, 128, 156; LO = -18
fig.text(X, 20, "softmax input, as gap to leader", color=mf.SOFT); fig.text(WX, 20, "weight", color=mf.SOFT); fig.text(NX, 20, "orange input + 1", color=mf.TEXT[mf.ORANGE])
ROWS = [("as it is", 1, mf.RED, "One key takes everything. Raising another does almost nothing."), ("÷ √64", 8, mf.GREEN, "The best key leads, and raising another shifts the weights."), ("÷ 64", 64, mf.VIOLET, "Easy to shift, but blind: all keys count alike, whatever their scores.")]
for i, (name, div, col, words) in enumerate(ROWS):
    y = 24 + 28 * i; z = s / div; g = z - z.max(); w = soft(z); z2 = z.copy(); z2[second] += 1; w2 = soft(z2)
    fig.text(62, y + 13, name, 10, col, "bold"); fig.text(62, y + 4, words, 7.8, weight="bold")
    a = fig.plot(X, y + 7, 40, 10); a.axvspan(-5, 0, color=mf.MINT, lw=0); a.plot([LO, 0], [0, 0], color=mf.SOFT, lw=.7)
    for k in order[::-1]: a.plot([g[k]], [0], "o", color=COL[k], mec="white" if k in (first, second) else EDGE[k], mew=.7, ms=6.5, clip_on=False, zorder=5 if k == first else 4)
    a.set(xlim=(LO, 0), ylim=(-1, 1), yticks=[], xticks=[-15, -10, -5, 0]); a.spines[["left", "bottom"]].set_visible(False); a.tick_params(length=0, pad=1)
    for x0, ww in ((WX, w), (NX, w2)):
        b = fig.plot(x0, y + 7, 22, 12); b.bar(range(K), ww[order], .78, color=[COL[k] for k in order]); b.set(ylim=(0, 1.02), xlim=(-.6, K - .4), xticks=[], yticks=[]); b.spines["left"].set_visible(False)
        b.text(1, max(ww[second], w[second]) + .05, f"{ww[second]:.2f}", ha="center", fontsize=7, color=mf.TEXT[mf.ORANGE])
        if x0 == NX: b.bar([1], [w[second]], .78, fill=False, ec=mf.INK, lw=.8, ls=(0, (2, 1.5)))
fig.save()
