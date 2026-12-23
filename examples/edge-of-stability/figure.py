# One turn of the self-stabilization cycle, from the reduced model of Damian, Nichani and Lee (2023).
import sys; import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / "kit"))
import mf, numpy as np
eta, alpha, beta = .1, 2., 1.
x, y = .3, 0.; run = []
for t in range(49): run.append((x, y)); x, y = -(1 + eta * y) * x, y + eta * (alpha - beta / 2 * x * x)
X, Y = np.array(run).T
top = int(np.argmax(np.abs(X)))                           # the largest bounce, where the sharpness passes 2/eta
S = 2 / eta + Y; steep, flat = S[:top + 1].max(), S[top:].min()
print("peak bounce at step", top, "| eta*S:", eta * steep, eta * flat, "| bounces", X[top - 7:top + 7].round(2))
fig = mf.Figure(180, 78); H = steep * 6.35 ** 2 / 2; lim = np.sqrt(2 * H / flat) * 1.03
for px, s, xs, c, head, sub in [(4, steep, X[top - 7:top + 1], mf.RED, "Too steep", "Every bounce is bigger"), (114, flat, X[top:top + 6], mf.BLUE, "Flatter", "Every bounce is smaller")]:
    a = fig.plot(px, 17, 62, 57); a.set(xlim=(-lim, lim), ylim=(-.05 * H, 1.03 * H), xticks=[], yticks=[]); a.spines[:].set_visible(False)
    w = np.sqrt(2 * H / s); g = np.linspace(-w, w, 300); L = lambda u: s * u * u / 2
    a.plot(g, L(g), color=mf.INK, lw=3.2, solid_capstyle="round")
    for p, q in zip(xs[:-1], xs[1:]): a.annotate("", (q, L(q)), (p, L(p)), arrowprops=dict(arrowstyle="-|>,head_width=.2,head_length=.4", color=c, lw=2, shrinkA=0, shrinkB=3))
    a.plot(xs, L(xs), "o", color=c, mec="white", mew=.8, ms=6.5, zorder=5); a.plot(xs[-1], L(xs[-1]), "o", color=c, mec="white", mew=.8, ms=11, zorder=6)
    fig.text(px + 31, 6, head, 11, c, "bold", ha="center"); fig.text(px + 31, 12, sub, 9, ha="center")
fig.link((70, 38), (111, 38), bend=-.12, style="-|>,head_width=.7,head_length=1.1", color=mf.RED, lw=3); fig.link((110, 52), (69, 52), bend=-.12, style="-|>,head_width=.7,head_length=1.1", color=mf.BLUE, lw=3)
fig.text(90, 24, "Big bounces\nflatten the valley", 9, mf.RED, "bold", ha="center"); fig.text(90, 64, "Once calm, training\nsteepens it again", 9, mf.BLUE, "bold", ha="center")
fig.save()
