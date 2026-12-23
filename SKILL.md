---
name: mechanism-figures
description: Make a figure that shows WHY something happens and that the prediction holds - a paper's figure 1, a theorem beside the run that obeys it, an optimiser on its loss surface, a method, algorithm, device or process - or repair one that is cluttered, decorative or a plain plot. Also for result plots.
license: MIT for code and text. Published reference figures keep their own licences, see THIRD_PARTY.md.
compatibility: A C++20 compiler (g++ or clang++) and Python 3.9+ with matplotlib, numpy and pillow. The agent must be able to open images.
metadata:
  author: Navish Kumar
  version: "3.0.0"
---

# Mechanism figures

**Show the thing happening in a real run, the hidden cause beside it, and the prediction that it had to obey.** A reader sees why, and believes it.

If there is no `kit/` folder beside this file, get it first: `git clone --depth 1 --filter=blob:none --sparse https://github.com/KumarNavish/MechanismFigures && cd MechanismFigures && git sparse-checkout set kit examples atlas`.

**See the standard first.** Open [examples/sheet.jpg](examples/sheet.jpg) and [atlas/optimisation.jpg](atlas/optimisation.jpg), twelve theorems that come true. For updates also [atlas/contours.jpg](atlas/contours.jpg); for hard ideas made simple [atlas/landmarks.jpg](atlas/landmarks.jpg).

**1. Say it in two sentences.** *It happens because ...*: at most 20 words, no symbols, as to a friend. *So if ..., then ...*: a prediction that could have failed. One figure, one such pair.

**2. Make it happen.** Run the smallest real system in which it happens, thousands of times: [kit/run.hpp](kit/run.hpp) does that in seconds. Or use the project's results. Record above all the quantity that nobody plots and that decides the outcome: the effective step, the sharpness, the overlap. Then turn the one knob from where nothing happens to where it does.

**3. Look for the picture.** Put four to six pictures of the same run on one sheet with `mf.ideas(...)` and open it. A raw curve over time is rarely the one. Change the axes until the law becomes a shape: a border that no run crosses, a bar that just fits, two lines that mirror each other, a dot that leaves the crowd, a hill with a way round it.

| The idea | Show | Example |
|---|---|---|
| where a process can go or stay | its map, the forbidden part tinted, a few strong paths, then every run against the same border | `where-it-rests` |
| how two settings decide together | one run for each pixel, theory as lines over it, the problem as an object that must fit between them | `momentum-plateau` |
| why something is sudden | the outcome above its hidden cause on one axis, one line through both at the moment | `adam-spike` `signal-escapes` |
| what is split, kept or lost | the geometry in space, then the measured law in the same colours | `mirror` |
| how solutions or routes lie | the measured surface in space, the routes on it, then their heights | `way-round` |
| how a device works | cut it open: working, and stuck for one reason | `pin-lock` |

The best picture for your idea may be none of these. Think of what a good teacher would draw with chalk: two states, equal in all but the one thing that matters. Then let the run draw it. Choose the picture whose shape surprises, and in which you can point at the reason with a finger.

**First ask what a third dimension could carry.** A height that was measured, a direction, a part inside another: then build it in space, one body or surface with at most three things on it. Nothing? Then flat. Depth never decorates or repeats a flat panel.

**4. Draw it.** Read [kit/API.md](kit/API.md) and the short source of the example nearest to yours.

- One row, two panels. Left the cause, in one case. Right the consequence, in all cases, with the prediction as a dashed line that the runs could have missed. A third panel only as a second state of the left one.
- Each panel is read in one glance: one sentence, about five labels, no two cases on top of each other. The case from the left is marked on the right. A colour means the same thing everywhere, the strongest is for the event.
- Name each thing where it first appears: start and end, a dot, the theory. A width, size or shade that needs explaining goes.
- Paper look: boxed axes, serif type, white ground, no grey. No headlines, legends, cards, icons, boxed formulas. The explanation goes to the caption.
- If the effect is small, find the setting, or the quantity, in which it is large.

**5. Take away.** At print size, hide each element in your mind. If the reason and the prediction survive, delete it. Is the reason visible, or only the result? If only the result, go back to step 2.

**6. Ask a stranger.** A new agent that sees only the image is best; else ask yourself: *What happens? Why? Which prediction was tested, and could it have failed? What did you have to guess? How hard was it, from 1 to 10?* The first three answers must be your two sentences, the last at most 3. If not, take away or change the picture. Add no text.

## Always true

- Every point comes from a run, the data or an equation, and the caption says which. Never a result that the project does not have.
- The theory line is computed, not fitted. If runs miss it, show that and say why.
- The caption counts what was left out, and names a removed detail that would change the conclusion.
- Plots of the project's results stay flat and keep every value, unit and interval of the source.

Deliver `figure.pdf`, `figure.png`, the source and a caption of three to five sentences that starts with the idea. If you could not open the images, say that nobody has looked at the figure.
