# MechanismFigures

**To make a figure, read [SKILL.md](SKILL.md) and follow it.** It is one page, and it tells you when to open the other files. Its seven worked examples in [examples/](examples) are the standard for a new figure.

If you have only the link, this gets what you need (about 10 MB, not the 50 MB of full-size reference images):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/KumarNavish/MechanismFigures && cd MechanismFigures && git sparse-checkout set kit examples atlas
```

Needs a C++20 compiler, and Python with matplotlib, numpy and pillow.

---

**To install or update the skill for this user:** [docs/INSTALL.md](docs/INSTALL.md). **To change this repository:** [docs/MAINTAINING.md](docs/MAINTAINING.md). Rules that hold for every change:

- Atlas images are published figures or crops of them. No generated image goes into the atlas.
- Retired references do not come back. Their IDs are in `assets/references.json`.
- The user retained twelve references on 2026-10-08. Do not remove them or change their image bytes without the user's instruction.
- The twenty figures in `atlas/landmarks/` were asked for by the owner on 2026-12-23, who said not to select by licence and to search widely, beyond the famous ones. A new one must be easier to understand than the hardest that is there, by the test in `docs/TESTS.md`, round 8.
- The twelve figures in `atlas/optimisation/` are the owner's choice: two other sets were tried, and on 2026-12-23 the owner called this one the best and asked to keep it. Do not replace, reorder or thin it out without the owner's word.
- The twenty-four figures in `atlas/contours/` were asked for by the owner on 2026-12-23: updates on contour plots, insightful, creative and instructive. The first twelve in `contours.json` are the second, wider search and make the sheet `atlas/contours.jpg`. The owner marked some of the other twelve as good. Do not take any of those out before you know which.
- Any other new reference needs a verified licence, a source URL, a treatment note and a look at the real image. Record who selected it in `approval`.
- The installer does not call a model, change account settings or write outside its declared paths.
