---
name: mechanism-figures
description: Make a figure that shows HOW something works - a paper's figure 1, a method, model, algorithm, proof idea, device or process - from one concrete worked case that a stranger can follow, or repair one that looks like boxes and arrows. Also for result plots that sit beside a mechanism.
license: MIT for code and text. Published reference figures keep their own licences, see THIRD_PARTY.md.
compatibility: A C++20 compiler (g++ or clang++) and Python 3.9+ with matplotlib, numpy and pillow. The agent must be able to open images.
metadata:
  author: Navish Kumar
  version: "2.1.0"
---

# Mechanism figures

**A stranger who sees only the picture can say what happens, why, and what changes if one thing changes.** Beautiful shapes that need a caption are abstract art. They fail, however rich they look.

If there is no `kit/` folder beside this file, get it first: `git clone --depth 1 --filter=blob:none --sparse https://github.com/KumarNavish/MechanismFigures && cd MechanismFigures && git sparse-checkout set kit examples atlas`. The kit makes a draft cheap. Spend the time on the idea.

**1. Work one case by hand, before you open any other file here.** Start from the equations, the code or the data.

- Write the mechanism in one sentence: *this happens because that acts on this thing.*
- Take the smallest real case that shows it: 8 points and the curve through them, 5 keys and their scores, 6 words and their next word. Compute it. Choose a typical case, not a lucky one, and say how it was chosen.
- Follow the same things through every step: what goes in, what is done to it, what comes out. Do it for the case that works, the case that fails, and the case that goes too far.
- Then **touch one thing** and compute what follows: move a point, raise a score, remove a part. This shows the cause better than any explanation.

**2. Design the figure as that story.** The rows or columns are the cases, side by side at the same scale. The reader's eye goes from the thing, to the operation, to the consequence. One small plot at the end shows that the case holds in general, with the cases marked on it in their colours.

- Draw the things themselves, as the reader already knows them. Position means something that the reader knew before (time, value, place) or that one axis label gives.
- Do not draw an invented space: a surface over a triangle of weights, planes in the space of the parameters, a landscape, a cloud of an embedding. The reader must learn the space before the mechanism. Use one only if the space itself is the subject.
- Each case gets a heading of a few words that says what happens in it. If the heading cannot be checked in the picture under it, change the picture.
- Use 3D when the things have depth, enclose each other or move in space: a device, a molecule, a volume, a tensor cut into blocks. Consider it first, and drop it if the third axis has no name. Numbers that must be compared stay flat.

**3. Draw it.** Read [kit/API.md](kit/API.md). Five complete figures with source are in `examples/` ([sheet](examples/sheet.jpg)). Take their way of telling, not their design. `kit/scenes/` shows what the ray tracer can draw. For things in space, the published figures in `atlas/` ([inside](atlas/inside.jpg), [change](atlas/change.jpg), [space](atlas/space.jpg)) show how others open, cut and compare them.

**4. Give the picture to a stranger.** A new agent that sees only the image is best: no brief, no caption, no topic. If you cannot start one, answer as a stranger, only from what is visible. Ask:

> What happens, and by what steps? Why this and not the alternatives, and what in the picture shows it? What does every axis, colour and shape stand for, and which did you have to guess? What was the worst obstacle?

Do not ask whether the figure is good. Repair the worst obstacle by changing or removing the construction, not by adding text. Ask a new stranger. Stop when the answers are right and the obstacles are small.

## Always

- One colour has one meaning everywhere. No grey. Large clean shapes, few marks.
- Words are plain and name visible things. No symbol that the picture does not explain. Text is vector, at least 6.5 pt at print size.
- Anything in the picture that seems to argue against the claim is explained in the picture.
- Result plots stay flat and keep every value, unit and interval exactly as in the source.
- Never draw a result that the project does not have. If you exaggerate, write the factor on the figure. The caption says what is measured, simulated, derived or schematic, and how the case was chosen.

Open every render and `figure-review.png`. Deliver `figure.pdf`, `figure.png`, the source files and a caption. If you could not open the images, say that nobody has looked at the figure.
