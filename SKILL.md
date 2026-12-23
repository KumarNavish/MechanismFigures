---
name: mechanism-figures
description: Make a figure that shows HOW something works - a paper's figure 1, a method, model, algorithm, proof idea, device or process - as a ray-traced 3D picture with vector labels, or repair one that looks like boxes and arrows. Also for result plots that sit beside a mechanism.
license: MIT for code and text. Published reference figures keep their own licences, see THIRD_PARTY.md.
compatibility: A C++20 compiler (g++ or clang++) and Python 3.9+ with matplotlib, numpy and pillow. The agent must be able to open images.
metadata:
  author: Navish Kumar
  version: "2.0.0"
---

# Mechanism figures

A reader who sees the picture with every word covered can say what the system does next, and what changes when one part is changed.

The kit in this repository (a C++ ray tracer and a layout tool) makes drawing cheap: a full draft takes a minute. If there is no `kit/` folder beside this file, get it first: `git clone --depth 1 --filter=blob:none --sparse https://github.com/KumarNavish/MechanismFigures && cd MechanismFigures && git sparse-checkout set kit examples atlas`.

**Spend the time you save on the idea and on a second version.** Agents that stopped at their first good-looking figure lost to agents without this repository.

**1. Design first, before you open any other file here.** Work from the equations, the code or the data.

- Write the mechanism in one sentence: *this happens because that acts on this thing.*
- Write the questions of a sharp reader: how does it show, why does it happen, why this value or shape and no other, what would happen without it. Each needs its answer **in the picture**. An answer that stands only in the caption is missing.
- Design **two complete figures** that differ in the object they draw, not in style. For each panel write: its claim, the thing the reader sees, what position, height, size and colour mean, and what is computed. Good objects can be counted, measured or watched as they move, and need no legend.

**2. Draft both.** Read [kit/API.md](kit/API.md). [examples/sheet.jpg](examples/sheet.jpg) shows what it can do; `examples/double-descent` and `examples/checkpointing` are complete paper figures with their source. The published figures in `atlas/` ([inside](atlas/inside.jpg), [change](atlas/change.jpg), [space](atlas/space.jpg)) show how others make an operation visible. Take techniques from them, not the design. Compute everything from the real equations or data, with parameters that make one full cycle fit and the steps visible.

**3. Choose as a hostile reviewer.** Open both drafts. For each: what do I understand in ten seconds? What is tangled, hidden, or drawn twice? Which panel must be decoded? What in the picture seems to argue against the claim? Keep the better figure, and take the best panel of the other one. If a panel fails, replace its construction. Moving labels does not repair it.

**4. Finish.** Render it in full, open `figure-review.png`, and repair the largest weakness first, until a reviewer would have only small complaints.

## What wins

- The thing itself, first and large: the real curves, images, tokens or points, going right and going wrong, each state apart from the others so that it can be read. Then the cause. Then the test: one thing changed, or taken away, with the same camera and scale.
- All cases that must be compared in one picture, on the same objects.
- One picture that people remember, on about half of the page. Not a grid of equal panels.
- Numbers on the objects they belong to, so that the reader can check the claim. A trend over the whole range as a small flat plot.
- Large clean shapes and strong colour with a meaning. Many thin lines, stacked sheets and rows that hide each other look rich and explain nothing.

## Always

- 3D where depth carries something, orthographic. `mf.py turn` shows a scene from nine directions: take one where no important part hides another. Flat when the reader must compare exact values, angles or straightness, and for all result plots: keep every value, unit and interval exactly as in the source.
- One colour has one meaning everywhere. No grey.
- Titles are claims. A label names a visible thing in one to four words. Text is vector, at least 6.5 pt at print size.
- Never draw a result that the project does not have. If you exaggerate, write the factor on the figure. The caption says what is measured, simulated, derived or schematic.

Deliver `figure.pdf`, `figure.png`, the source files and a caption. If you could not open the images, say that nobody has looked at the figure.
