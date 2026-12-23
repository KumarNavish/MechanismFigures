<h1 align="center">MechanismFigures</h1>

<p align="center"><b>Give an agent this link, and it draws figures that show how something works.</b></p>

<p align="center"><img src="examples/double-descent/figure.png" width="900" alt="Eight noisy points fitted with 4, 8 and 800 waves. With 8 waves exactly one curve reaches every point and it goes wild; one point is raised and the whole curve is thrown. With 4 or 800 waves it hardly moves. Below, the test error with its peak at 8."></p>
<p align="center"><sub>Why the test error peaks when a model has as many parameters as data points. <a href="examples/double-descent">Source and caption</a>.</sub></p>

## Use it

Give your agent the link and the material:

> Use https://github.com/KumarNavish/MechanismFigures to show how [this method] works. Read the paper and the code first.

Or install it once as a skill:

```bash
npx skills add KumarNavish/MechanismFigures -g -a claude-code
```

It needs a C++20 compiler, and Python with matplotlib, numpy and pillow. Other hosts: [docs/INSTALL.md](docs/INSTALL.md).

## What the agent gets

- **[One page of method](SKILL.md).** Work one small real case by hand, draw the things themselves, change one thing and show what follows, then give the picture to a stranger who must explain it.
- **[A C++ ray tracer and a layout tool](kit/API.md).** One header and one Python file. Surfaces, solids, cuts, glass, arrows, exact colours, vector labels, plots beside the scene, and a check of the layout. A draft takes seconds.
- **[Five worked examples](examples)** with their source, and [four scenes](kit/scenes) that show what the ray tracer can draw.
- **[42 published figures](https://kumarnavish.github.io/MechanismFigures/assets/gallery.html)** that make an operation visible, three contact sheets of the best for a quick look, and [an index](references/atlas.md).

<p align="center"><img src="examples/sheet.jpg" width="900" alt="The five worked examples."></p>

## Does it help?

Agents drew three topics with and without the repository. New readers saw only the picture, without caption, and had to explain the mechanism. All readers got it right. They rated the effort 4 of 10 with the repository and 5 of 10 without it, in every topic, with one reader for each figure. This is a small difference. Drawing took 2 to 9 minutes; without the repository, earlier runs took 10 to 21. [All rounds, also the lost ones](docs/TESTS.md).

A person must still check the science.

MIT for code and text. The published figures keep their own licences: [THIRD_PARTY.md](THIRD_PARTY.md). [Maintain](docs/MAINTAINING.md) · [Changes](CHANGELOG.md)
