---
name: mechanism-figures
description: Create or revise figures, diagrams, schematics, illustrations and result plots. Use the published atlas to choose a construction, render it and inspect it. Mechanisms use spatial relationships where informative. Quantitative comparisons stay flat.
license: MIT for code and text. Third-party reference figures keep the licences recorded in THIRD_PARTY.md.
compatibility: The agent must be able to view images. The 3D stage needs Node 22 or later and an installed Chrome or Chromium. Reference lookup needs Python 3.9 or later. No network, model service or GPU is necessary.
metadata:
  author: Navish Kumar
  version: "1.0.1"
---

# MechanismFigures

## Choose what the reader must see

Start with one claim grounded in the project's equations, code or data. When the evidence shows only a trend, title the observed relation and label a proposed causal explanation as a hypothesis. Propose a 3D construction first and name the spatial relation or variable depth would encode. A cutaway can expose an internal operation, an exploded view can reveal contacts and a fixed-camera sequence can show an object changing. A sequence or graph without spatial meaning stays flat. Exact result plots and length comparisons stay flat. For a mixed figure link the mechanism and quantitative panels through the same object or condition.

**Before drawing, open at least two published atlas images.** With Python 3.9+ run the installed [atlas search](scripts/refs.py) by absolute path from the working project, for example `python3 "$skill_dir/scripts/refs.py" unroll field`, with `skill_dir` set to the directory containing this SKILL.md. The search prints absolute image paths and matching case files. Compare how each reference directs the eye, locates labels, and conveys depth or quantitative position. Study the construction and use your own project material. If the skill assets or an image viewer are unavailable, report the missing prerequisite before drawing.

## Result plots

Use the project's plotting tools and source data. Preserve values, uncertainty, missingness, units and the comparison scale. Check the plotted series against the underlying table or arrays. Use a claim title supported by the displayed data, one decode line, direct labels and a consistent colour per meaning. Use pale cool context colours without grey. See the [clarity guide](references/story.md) for dense panels or a multi-panel narrative. Render and open the plot at delivery size, correct the first misleading comparison or unreadable label, then inspect the final export.

## Mechanisms and schematics

1. **Choose the construction.** State what the operation does to one persistent object and what would change if that operation were removed. Trace one worked instance. Identify each element as measured, simulated, equation-derived or schematic. Use the source geometry and label any schematic part or scale exaggeration. Read the relevant guidance on [evidence and visual truth](references/truth.md) if a panel mixes these statuses.
2. **Select the view.** Compare two genuinely different constructions. Choose the one that makes the consequence easiest to predict with labels covered. The [move guide](references/moves.md) pairs visual problems with constructions, atlas examples and failure modes. For instance, `unroll` links a curved surface to its map, while `counterfactual` keeps the view fixed to compare an intervention. Use an orthographic view by default. Use perspective only for a camera or eye view and identify it. For compared states, keep the camera, frame, scale, object identity and colours fixed. Reserve 3D vector arrows for physical quantities and use distinct overlay arrows for narrative transitions.
3. **Build and inspect each pass.** Read the [craft guide](references/craft.md) before blockout. First set the camera and shape using the pale context colour, without labels. Open the render and revise until the operation reads from geometry. Next add the operation, persistent object and depth cues. Give each colour one meaning across panels, use the pale cool context palette without grey, and set `unlit: true` wherever colour carries a value. Inspect this pass before adding editable vector labels. The [story guide](references/story.md) covers multi-beat sequences.
4. **Use the renderer suited to the data.** For 3D work, the bundled [stage guide](references/stage.md) describes the API and the fallback for hosts without Node or Chrome. The [template](kit/template.mjs) is a working starting point. With Node 22+ and installed Chrome or Chromium, `node "$skill_dir/scripts/render.mjs" figure.mjs --out out` produces the raster, labelled SVG, detail tiles, grayscale diagnostic and audit. The renderer and atlas work offline.
5. **Inspect and repair.** Open the PNG after every pass. After labels and again after the last repair, open every detail tile and the grayscale diagnostic. Check truth first, then prediction with labels covered, visual entry point, depth, object identity and type at print size (at least 6.5 pt). Check alignment and collisions last. The [critique guide](references/critique.md) connects common defects to repairs. A clean renderer report covers only its automated checks. If two repairs still leave the mechanism unclear, retain the draft and try the other construction.

Deliver the requested figure and a reproducible source. For the stage, provide the labelled SVG, PNG and scene module. For a data figure, provide the requested export and the plotting source. Caption the claim, evidence status and any exaggeration. Identify the atlas examples used and any unverified aspect of the deliverable.
