<h1 align="center">MechanismFigures</h1>

<p align="center"><b>Give an agent this link, and it draws figures that show how something works.</b></p>

<p align="center"><img src="examples/where-it-rests/figure.png" width="900" alt="Two maps of a loss with the path of one run. The part that is sharper than two over the step size is tinted red, and it grows with the step size: the run with the larger step leaves it and rests below the border. Right: 3,280 runs that came to rest, none of them above the border that the theory gives."></p>
<p align="center"><img src="examples/way-round/figure.png" width="900" alt="The measured loss of a network as a hill between two trained networks. The straight way in red climbs over it, the green way goes round it in the valley. Right: the loss along both ways for eight pairs of networks."></p>
<p align="center"><sub>A real run, the hidden cause, and the prediction that it had to obey. <a href="examples">All seven examples with source and captions</a>.</sub></p>

## The standard

Twelve theorems that come true in a real run, from published papers. The agent looks at them before it draws. [See each one large, with its paper](atlas/optimisation).

<p align="center"><a href="atlas/optimisation"><img src="atlas/optimisation.jpg" width="900" alt="Twelve published figures from optimisation, each with what the theory says and the run that shows it."></a></p>

## Use it

Give your agent the link and the material:

> Use https://github.com/KumarNavish/MechanismFigures to show how [this method] works. Read the paper and the code first.

Or install it once as a skill:

```bash
npx skills add KumarNavish/MechanismFigures -g -a claude-code
```

It needs a C++20 compiler, and Python with matplotlib, numpy and pillow. Other hosts: [docs/INSTALL.md](docs/INSTALL.md).

## What the agent gets

- **[One page of method](SKILL.md).** Say why it happens and what must follow. Make it happen in the smallest real system. Record the quantity that nobody plots. Sketch several pictures of the same run and take the one in which the law is a shape. Take away what can go. Ask a stranger.
- **[Seven worked examples](examples)** with their simulations and short source.
- **[A kit](kit/API.md)** of four files. `run.hpp` runs a small system thousands of times in seconds. `mf.py` draws paper panels: maps, forbidden parts, theory lines, one run for each pixel. `mf.hpp` is a C++ ray tracer for what is truly in space, measured surfaces too. The layout is checked at each render.
- **[Twelve theorems that come true](atlas/optimisation)**: what the theory says, and the real run or image that shows it.
- **[Twenty-four updates on a map](atlas/contours)**: what a step of training does, drawn on the level lines of the loss.
- **[Twenty landmark figures](atlas/landmarks)** from all sciences that made a very hard idea simple.
- **[42 published figures](https://kumarnavish.github.io/MechanismFigures/assets/gallery.html)** that make an operation visible, three contact sheets of the best for a quick look, and [an index](references/atlas.md).

<p align="center"><img src="examples/sheet.jpg" width="900" alt="The seven worked examples."></p>

## Does it help?

Six new topics from optimisation and dynamics. One agent drew each with the version before, one with this one. New readers saw only the picture, 18 readings on each side.

| Mean of 18 readings | Before (2.10.0) | Now |
|---|---|---|
| main figure of a strong paper, of 10 | 5.1 | 8.3 |
| a prediction is tested, and could have failed, of 10 | 3.6 | 8.3 |
| the cause is visible, of 10 | 7.6 | 8.2 |
| effort to read, 1 is best | 2.4 | 4.1 |

On the first question, no reading of a new figure was below any reading of an old one. The price is a little more effort. The readers are models, and there is one drawing for each side and topic. [All twelve figures side by side](docs/rounds-13-14.jpg) and [all rounds, also the lost ones](docs/TESTS.md).

A person must still check the science.

MIT for code and text. The published figures keep their own licences: [THIRD_PARTY.md](THIRD_PARTY.md). [Maintain](docs/MAINTAINING.md) · [Changes](CHANGELOG.md)
