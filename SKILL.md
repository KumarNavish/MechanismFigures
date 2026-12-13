---
name: mechanism-figures
description: Create or revise scientific figures, mechanism illustrations, diagrams and result plots.
license: MIT for code and text. Third-party reference figures keep their licences recorded in THIRD_PARTY.md.
compatibility: Image inspection required for visual verification. Atlas lookup needs Python 3.9+; the optional bundled stage needs Node 22+ and Chrome or Chromium.
metadata:
  author: Navish Kumar
  version: "1.0.2"
---

# MechanismFigures

**Make the science visible.** Ground one central claim in the equations, code or data. Show the object, operation, consequence and, where useful, counterfactual. A reader should be able to predict what happens with the labels covered. Prefer an ingenious construction over boxes, arrows or decorative complexity.

Before designing, open at least two relevant published atlas images; search with `python3 "$skill_dir/scripts/refs.py" <keywords>` (use the absolute installed skill path). Learn how their geometry and composition explain the science, not just how they look. Use [moves](references/moves.md) for inspiration; [craft](references/craft.md), [truth](references/truth.md), [story](references/story.md) and [critique](references/critique.md) when relevant.

## Mechanisms

Think in 3D first. Compare genuinely different constructions; choose depth only when it reveals meaningful structure, dynamics or relationships. Default to original **C++ computational graphics**: derive geometry from the mechanism, exploit high-fidelity rendering, cutaways, fields, transformations, lighting and spatial composition where they sharpen intuition. Choose or implement the simplest suitable local renderer; no prescribed engine. The existing [offline 3D stage](references/stage.md) is a capable alternative when C++ is unavailable or another tool better serves the figure. Do not create infrastructure merely to satisfy a language preference.

Keep scientific geometry truthful: distinguish measured, simulated, equation-derived and schematic elements; label exaggerations and hypotheses. Use orthographic views and matched camera, scale and identity for comparisons. Use pale cool context, no grey, consistent semantic colours and unshaded data colours. Depth cues must not change encoded values. Prefer restrained, readable vector labels (at least 6.5 pt at print size).

## Result plots

Keep exact quantitative comparisons flat. Use validated project plotting tools and source data; preserve values, units, uncertainty, missingness and scales. Link mixed mechanism/result panels through shared objects or conditions. Use a supported claim title, one decode line and direct labels.

## Deliver

Compile or execute, render, open and critically inspect the actual figure. Repair the largest scientific or visual weakness; change the construction if it obscures the mechanism. Check print-size legibility, detail, grayscale distinctions and the data against its source as applicable. Deliver publication-ready exports (vector text where practical), reproducible source and build/run instructions, a caption with evidence status, references used and any unverified limits. Report missing prerequisites; do not silently substitute fabricated evidence or claim visual verification without seeing the render. Explicit user instructions take precedence over these design defaults.
