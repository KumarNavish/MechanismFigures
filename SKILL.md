---
name: mechanism-figures
description: Make a figure that shows HOW something works - a paper's figure 1, a method, model, algorithm, proof idea, device or process - as one simple picture that a stranger understands in seconds, or repair one that is cluttered. Also for result plots that sit beside a mechanism.
license: MIT for code and text. Published reference figures keep their own licences, see THIRD_PARTY.md.
compatibility: A C++20 compiler (g++ or clang++) and Python 3.9+ with matplotlib, numpy and pillow. The agent must be able to open images.
metadata:
  author: Navish Kumar
  version: "2.7.0"
---

# Mechanism figures

**One idea, in one picture, that a stranger understands in ten seconds.** A figure that explains four things explains none.

If there is no `kit/` folder beside this file, get it first: `git clone --depth 1 --filter=blob:none --sparse https://github.com/KumarNavish/MechanismFigures && cd MechanismFigures && git sparse-checkout set kit examples atlas`.

**1. Find the one idea.** Work from the equations, the code or the data. Write the answer to "why does this happen?" as you would say it to a friend, in one sentence of at most 15 words, without a symbol. *Eight parameters, eight points: only one curve fits, so it must go wild.* If the sentence needs "and also", you have two figures. Choose the idea that surprises most and explains most. All the rest goes to the caption. If the user asked for more ideas, draw one figure for each.

**2. Find the picture of that sentence.** First open [atlas/landmarks.jpg](atlas/landmarks.jpg): twenty figures from papers that made a very hard idea simple. Yours must reach this standard. In each, one thing stays the same, one thing changes, and the change is the idea. Four ways to do it: turn one knob until two things become one (`cannon`), put the cause beside its effect (`black-hole`, `waves`), take the suspect away and put it elsewhere (`clever`), carry one object through (`owls`). The best use things that everybody knows: a throw, an owl, a cat, faces. Say for your sentence what stays the same, what changes, and which familiar thing can stand in the picture: *The cat sat on the ...* with its real next words, not word 1 to word 12. Take their thinking, not their style.

Does a theory lead to something real? Open [atlas/confirmed.jpg](atlas/confirmed.jpg): ten understood at once. Show the real outcome without and with the cause, marked as measured or simulated.

Then take the smallest real case and compute it: 8 points, 5 keys, 4 words, 16 layers. Think of five pictures in one line each. For each ask: is the consequence **visible as a shape**, before a word is read? A curve that shoots away, one bar that is left alone, an angle that stays, a pile half as high. Take the one that a good teacher would draw on a whiteboard: the thing at the moment when it happens, with the fewest marks. Not a record of it over time, not a plot of a result.

- Show two or three states side by side, equal in all but the one thing that matters: before and after, without and with, too few, just enough and many.
- Draw the thing itself: points, words, bars, blocks, the device. No invented space, no surface over parameters, no diagram of boxes.
- 3D for a thing that has depth: a device, a molecule, a volume, a field in space. Consider it for each figure. Without a named third axis, stay flat.

**3. Draw it large.** Read [kit/API.md](kit/API.md). Look at [examples/sheet.jpg](examples/sheet.jpg): eight figures of this kind. Their short sources are in `examples/`: `pin-lock` for 3D, `edge-of-stability` and `double-descent` for the rest. The published figures in `atlas/` ([inside](atlas/inside.jpg), [change](atlas/change.jpg), [space](atlas/space.jpg)) help with things in space.

- At most 3 states, 3 colours, 35 words and 2 text sizes. No panel letters, no legend, no second plot, no inset, no formula.
- One strong colour where the eye must go. The rest quiet. No grey.
- Above each state: what it is, in bold, and below that what happens, in at most six words.
- The eye starts at the top left. Name each thing there, at its first appearance: what a column is, what a line is, what a dot is. A name that comes last comes too late.
- An axis, a tick, a number or an arrow stays only if the idea is lost without it.
- Thick lines, large type (8.5 pt or more).

**4. Take away.** Open the figure. Hide each element in your mind, one after another. If the idea survives, delete the element. Then look at what is left: is the shape itself surprising? If it is merely tidy, go back to step 2 and take another picture.

**5. Ask a stranger.** A new agent that sees only the image, without caption or topic, is best. If you cannot start one, answer as a stranger yourself: *What does it show, in one sentence? Why does it happen? What did you have to guess?* The first answer must be your sentence from step 1. If it is not, change the picture. Do not add text. Last, put your figure beside the landmark that is nearest to it. If the landmark is understood faster, or its shape surprises more, go back to step 2.

## Always true

- Computed from the real equation or data, same scale in all states. Never a result that the project does not have. If you exaggerate, write the factor on the figure.
- Simple is not false: if a detail that you removed would change the conclusion, the caption says it.
- Plots of results stay flat and keep every value, unit and interval of the source.
- The caption says what is measured, simulated, derived or schematic, how the case was chosen, and what was left out.

Deliver `figure.pdf`, `figure.png`, the source and a caption. If you could not open the images, say that nobody has looked at the figure.
