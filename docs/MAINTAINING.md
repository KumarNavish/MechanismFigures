# Maintain

| Concern | Edit | Generated from it |
|---|---|---|
| The method | `SKILL.md`, one page | none |
| The kit | `kit/run.hpp`, `kit/mf.hpp`, `kit/mf.py`, and `kit/API.md` for each change that an agent can see | none |
| Worked examples | `examples/*/figure.py`, `sim.cpp`, `scene.cpp` | `figure.png` (the PDF is not kept); then `examples/sheet.jpg` with `tools/sheets.py`, which holds the line for each example. Numbers in `caption.txt` are counted again after each change of a simulation |
| Published figures | `assets/references.json`, `assets/calibration/` | `references/`, `assets/gallery.html`, `THIRD_PARTY.md` with `tools/build.py`; `atlas/` with `tools/sheets.py` |
| Landmark figures | `atlas/landmarks/landmarks.json` and one JPEG each | `atlas/landmarks/README.md`, `THIRD_PARTY.md` with `tools/build.py`; `atlas/landmarks.jpg` with `tools/sheets.py` |
| Theorem figures | `atlas/optimisation/optimisation.json` and one JPEG each | the same two tools; `atlas/optimisation.jpg` |
| Contour figures | `atlas/contours/contours.json` and one JPEG each | the same two tools; `atlas/contours.jpg` |
| Install routes | `tools/agent_hosts.json`, `tools/install.py`, `tools/global_install.py` | none |

```bash
python3 tools/build.py
python3 -m unittest discover -s tests
```

The tests compile one scene and lay out one figure. A test that passes does not prove that a figure is good: open the examples after each change of the kit.

## Change the method

Test a change of `SKILL.md` as in [TESTS.md](TESTS.md): two agents, one brief, and new readers who see only the picture and explain it. Use a new brief. Fix the questions beforehand, and try them first on figures that the owner has already judged: a question that does not agree with the owner measures something else. Advice that sounds right often makes figures worse.

## Add a reference

1. Find a published figure that shows an operation and its consequence, not only a structure.
2. Verify the licence on the article page. Use `bundled` only for a Creative Commons Attribution licence.
3. Put the image in `assets/calibration/`. Do not redraw it. A crop is permitted, and the treatment note must say so.
4. Open the image and write the entry in `assets/references.json`. Record the SHA-256, and who selected it in `approval`.
5. Run the build and the tests. Look at the new card in `assets/gallery.html`.

## Release

Change `VERSION` and the version in `SKILL.md`. Add an entry to `CHANGELOG.md`. Run the checks, commit, tag and push. GitHub Pages serves `assets/gallery.html` from `main`.
