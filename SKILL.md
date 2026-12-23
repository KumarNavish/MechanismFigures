---
name: mechanism-figures
description: Make a figure that shows WHY something happens and that the prediction holds - a paper's figure 1, a theorem beside the run that obeys it, an optimiser on its loss surface, a method, algorithm, device or process - or repair one that is cluttered, decorative or a plain plot. Also for result plots.
license: MIT for code and text. Published reference figures keep their own licences, see THIRD_PARTY.md.
compatibility: A C++20 compiler (g++ or clang++) and Python 3.9+ with matplotlib, numpy and pillow. The agent must be able to open images.
metadata:
  author: Navish Kumar
  version: "4.0.0"
---

# Mechanism figures

**Show the real object, a loss, a space of states, an output, so that the reader's body recognises what happens to it. Beside it, the measurement that proves it.**

If there is no `kit/` folder beside this file, get it first: `git clone --depth 1 --filter=blob:none --sparse https://github.com/KumarNavish/MechanismFigures && cd MechanismFigures && git sparse-checkout set kit examples atlas`.

**See the standard first.** Open [examples/sheet.jpg](examples/sheet.jpg), then [atlas/landmarks.jpg](atlas/landmarks.jpg), hard ideas made simple, and [atlas/optimisation.jpg](atlas/optimisation.jpg), theorems that come true. For updates: [atlas/contours.jpg](atlas/contours.jpg).

**1. Say it in two sentences.** *It happens because ...*: at most 20 words, no symbols, as to a friend. *So if ..., then ...*: a prediction that could have failed.

**2. Find the felt image.** This step decides. Finish the sentence "it is what happens when you ..." ten times with things that hands, feet and eyes know: a stride, a shadow, a crowd at a door, a rope that is too short. Then find the view in which your real object *is* that thing: the loss is a pipe that is too narrow for the step, the states are a road with banked walls, the output has needles.

| The body knows | It is | Example |
|---|---|---|
| a stride that is too long for a valley climbs out of it | step size times curvature above 2 | `half-pipe` |
| what is shaken ends in the wide hole | noise prefers flat minima | `marbles` |
| a needle hurts only where it pricks | wrong labels learned, almost no harm | `needles` |
| a corner touches first | the smallest solution is sparse | `corner` |
| a larger floor catches more of a shadow | more parameters take in more noise | `shadow` |
| a step straight ahead leaves the circle | two players drive each other away | `spiral` |
| you can walk round the hill | two networks, connected at low loss | `way-round` |
| one wrong cut and the key does not turn | a device, cut open | `pin-lock` |

Never draw the known thing as a stand-in. Cups, stones, trays or people make a teaching sheet that nobody believes. Write for the best three which part is which quantity, and keep the image only if:

- **each part is a quantity of the problem,** and the deciding ones carry their name from the paper. A part without a quantity goes. A quantity that decides and has no part: another image.
- **it answers the next question.** Turn the knob in your mind: the image gives the right answer by itself.
- **the reason is a thing in the picture** that you can touch with a finger: the rim, the tip, the corner.
- **ten words carry it**: "too narrow for the stride, so it climbs out".

**3. Make it happen.** Compute the image: run the smallest real system with [kit/run.hpp](kit/run.hpp) in seconds, or use the project's results, and take each position, width and height from it. Then run the test: many cases, larger or more real than the image, in which the prediction could fail and is not built in.

**4. Draw it.** Read [kit/API.md](kit/API.md) and the short source of the example nearest to yours.

- **One event, once, large.** One slip, not five; three peaks, not forty.
- **The image takes two thirds of the width:** the same object in two or three states, same camera, one thing changed. In space if it lives in space, else flat. Matt, thin lines.
- **Each state has its verdict, not its name**, in at most eight words: "too narrow: it climbs out".
- **The proof is one panel at the right**, 40 to 45 mm wide: the prediction as a dashed line, named, computed, not fitted, and every run as a dot in the colours of the image. One quantity for each axis.
- At most 35 words in all. No headlines, legends, cards, boxed formulas; no symbol that the picture does not explain. White ground, no grey, the strongest colour for the event.

First put two or three images on one sheet with `mf.ideas(...)`. Take the one that you still see with closed eyes.

**5. Take away.** At print size, hide each element in your mind. If reason and prediction survive, delete it.

**6. Take the words away.** The lower left of `figure-review.png` shows the figure without words. A new agent that sees only this, and is not told the topic, must say what happens, why, and what comes next, and put a finger on the reason. No agents: do it yourself. If it fails, change the picture. Add no text.

## Always true

- Every point comes from a run, the data or an equation, and the caption says which. Never a result that the project does not have. A small model that only illustrates is named so.
- Runs that miss the prediction are shown, with the reason.
- The caption counts what was left out, and says where the image stops being true.
- Plots of the project's results stay flat and keep every value, unit and interval of the source.

Deliver `figure.pdf`, `figure.png`, the source and a caption of three to five sentences that starts with the idea. If you could not open the images, say that nobody has looked at the figure.
