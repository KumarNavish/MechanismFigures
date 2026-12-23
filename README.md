<h1 align="center">MechanismFigures</h1>

<p align="center"><b>Give an agent this link, and it draws figures that show how something works.</b></p>

<p align="center"><img src="examples/pin-lock/figure.png" width="900" alt="Three cutaway locks. With the right key all five joints between the pins lie on one line and the plug has turned. With one cut too deep or too shallow, one red pin crosses the line and blocks it."></p>
<p align="center"><img src="examples/double-descent/figure.png" width="900" alt="The same eight points fitted with 4, 8 and 800 parameters. With 8, the only curve that reaches all points swings wildly. With 800, many curves do and the calmest is taken."></p>
<p align="center"><sub>One idea, one picture. <a href="examples">All eight examples with source and captions</a>.</sub></p>

## The standard

Twenty figures from papers that made a very hard idea simple. The agent looks at them first, and compares its own figure with them last. [See each one large, with its paper](atlas/landmarks).

<p align="center"><a href="atlas/landmarks"><img src="atlas/landmarks.jpg" width="900" alt="Twenty published figures, each with its idea in one sentence and how the picture shows it."></a></p>

## Use it

Give your agent the link and the material:

> Use https://github.com/KumarNavish/MechanismFigures to show how [this method] works. Read the paper and the code first.

Or install it once as a skill:

```bash
npx skills add KumarNavish/MechanismFigures -g -a claude-code
```

It needs a C++20 compiler, and Python with matplotlib, numpy and pillow. Other hosts: [docs/INSTALL.md](docs/INSTALL.md).

## What the agent gets

- **[One page of method](SKILL.md).** Say the one idea in a sentence, find the shape that shows it, draw it large, take away all that can go, ask a stranger.
- **[Twenty landmark figures](atlas/landmarks)** as the standard to reach.
- **[Twelve theorems that come true](atlas/optimisation)**, from optimisation: what the theory says, and the real run or image that shows it.
- **[Twenty-four updates on a map](atlas/contours)**: what a step of training does, drawn on the level lines of the loss.
- **[A C++ ray tracer and a layout tool](kit/API.md).** One header and one Python file. Surfaces, solids, cuts, glass, arrows, exact colours, vector labels, plots beside the scene, and a check of the layout. A draft takes seconds.
- **[Eight worked examples](examples)** with their short source.
- **[42 published figures](https://kumarnavish.github.io/MechanismFigures/assets/gallery.html)** that make an operation visible, three contact sheets of the best for a quick look, and [an index](references/atlas.md).

<p align="center"><img src="examples/sheet.jpg" width="900" alt="The eight worked examples."></p>

## Does it help?

New readers saw only the picture, without caption, and rated the effort to follow it from 1 (instant) to 10 (a puzzle).

| Topic | Agent without the repository | Agent with it |
|---|---|---|
| Edge of stability | 7 | 2 |
| Rectified flow | 7 | 3 |
| Neural collapse | 8 | 3 |

Drawing took 1 to 2 minutes, against 10 to 21. One AI reader for each figure. Sixteen landmarks were added later; on three other topics they changed the effort little (5 to 4 on one, equal on two). With the present twenty, one of two topics became better and one slightly worse. [All rounds, also the lost ones](docs/TESTS.md).

A person must still check the science.

MIT for code and text. The published figures keep their own licences: [THIRD_PARTY.md](THIRD_PARTY.md). [Maintain](docs/MAINTAINING.md) · [Changes](CHANGELOG.md)
