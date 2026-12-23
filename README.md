<h1 align="center">MechanismFigures</h1>

<p align="center"><b>Give an agent this link, and it draws figures that show how something works.</b></p>

<p align="center"><img src="examples/double-descent/figure.png" width="900" alt="Twelve noisy points fitted with 6, 12 and 1200 features; the fit goes wild at 12. Below, the reason in the space of the weights: two nearly parallel lines cross far from zero, and a third dimension opens a nearer solution."></p>
<p align="center"><sub>Made by an agent in 6 minutes from a one-page brief and this repository. <a href="examples/double-descent">Source and caption</a>.</sub></p>

## Use it

Give your agent the link and the material:

> Use https://github.com/KumarNavish/MechanismFigures to show how [this method] works. Read the paper and the code first.

Or install it once as a skill:

```bash
npx skills add KumarNavish/MechanismFigures -g -a claude-code
```

It needs a C++20 compiler, and Python with matplotlib, numpy and pillow. Other hosts: [docs/INSTALL.md](docs/INSTALL.md).

## What the agent gets

- **[One page of method](SKILL.md).** Design before looking at examples, draft two different figures, choose as a hostile reviewer, finish.
- **[A C++ ray tracer and a layout tool](kit/API.md).** One header and one Python file. Surfaces, solids, cuts, glass, arrows, exact colours, vector labels, plots beside the scene, and a check of the layout. A draft takes seconds.
- **[Seven worked examples](examples)** with their source.
- **[42 published figures](https://kumarnavish.github.io/MechanismFigures/assets/gallery.html)** that make an operation visible, three contact sheets of the best for a quick look, and [an index](references/atlas.md).

<p align="center"><img src="examples/sheet.jpg" width="900" alt="The seven worked examples."></p>

## Does it help?

Agents drew the same briefs with and without the repository, and new readers compared the figures without knowing which was which. With this version the figure was easier to understand in 3 of 4 topics, was the one to publish in 2 of 4, and took 4 to 6 minutes in place of 10 to 21. The figures without the repository looked more striking in all 4. [All rounds, also the lost ones](docs/TESTS.md).

A person must still check the science.

MIT for code and text. The published figures keep their own licences: [THIRD_PARTY.md](THIRD_PARTY.md). [Maintain](docs/MAINTAINING.md) · [Changes](CHANGELOG.md)
