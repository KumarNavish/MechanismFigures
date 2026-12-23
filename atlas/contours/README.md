# An update on a map

Twenty-four figures that draw what an update does on the level lines of a loss or a density, or as paths in a space whose regions have a meaning. Best first. The lines are the ground and stay pale. The path is the actor. Where it ends is the point.

## Four networks in four valleys may be one network with its neurons in another order.

![renamed-neurons](renamed-neurons.jpg)

- **What you see:** Left: rename the neurons of B, C and D, and they should land in the valley of A. Right: if that is so, renamed copies of one network must behave like networks trained apart. They do, in more than 3,000 runs.
- **How the picture does it:** The guess is three white arrows. The test is one diagonal: what the guess predicts against what was measured.
- **What it is:** a drawing of the conjecture, and its test on real networks.

[Entezari, Sedghi, Saukh, Neyshabur, *The Role of Permutation Invariance in Linear Mode Connectivity of Neural Networks*, 2021, Figure 1](https://arxiv.org/pdf/2110.06296v2#page=2)

## Momentum wins because it survives a larger step, not because it rolls faster.

![river](river.jpg)

- **What you see:** Same start, same step. Without momentum (blue) the run swings across the valley and goes nowhere. With it (red) the swings die out and it follows the river. The largest safe step grows as the formula says (c).
- **How the picture does it:** One map shows the cause, one curve with dots tests it. Both use the same two colours.
- **What it is:** computed on a small example.

[Lu, Bian, Wen, Wu et al., *Towards Understanding Momentum Acceleration in River-Valley Loss Landscape*, 2026, Figure 2](https://arxiv.org/pdf/2609.30957v1#page=8)

## One valley of equally good solutions holds many different functions.

![same-loss](same-loss.jpg)

- **What you see:** Walk along the bright valley. The fit to the data points hardly changes. Between and beyond them the curve changes shape at every stop.
- **How the picture does it:** Each point on the map is shown again as the function that it stands for. The map alone would hide the difference.
- **What it is:** computed on a small network.

[Wilson, Izmailov, *Bayesian Deep Learning and a Probabilistic Perspective of Generalization*, 2020, Figure 11](https://arxiv.org/pdf/2002.08791v4#page=22)

## Two trained networks look separated, until you leave the straight line.

![low-road](low-road.jpg)

- **What you see:** The straight line climbs over a hill. The curved road through the dark valley costs nothing, as the flat orange line shows.
- **How the picture does it:** The same two roads twice: on the map, and as a height along the way.
- **What it is:** measured on a real network.

[Draxler, Veschgini, Salmhofer, Hamprecht, *Essentially No Barriers in Neural Network Energy Landscape*, 2018, Figure 1](https://arxiv.org/pdf/1803.00885v5#page=1)

## With few examples the model stores points. With many it finds the shape they come from.

![ring](ring.jpg)

- **What you see:** The data lie on a circle. With 2 examples there are two holes, with 9 some false ones between them, with 1,000 one closed ring, as in the exact solution at the right.
- **How the picture does it:** One map, one number that grows. The truth is a thin circle in every picture, so each error is visible.
- **What it is:** computed on a small example.

[Pham, Raya, Negri, Zaki et al., *Memorization to Generalization: Emergence of Diffusion Models from Associative Memory*, 2025, Figure 2](https://arxiv.org/pdf/2505.21777v3#page=7)

## Training can settle on a circle that is no solution at all.

![false-orbit](false-orbit.jpg)

- **What you see:** The solution is the dot in the middle. Every run (red) ends on the white loop. In the right picture a second small loop shields the solution and pushes runs away.
- **How the picture does it:** Theory is one white line, the noisy runs are thin red ones, and they pile up on it.
- **What it is:** computed on two small games.

[Hsieh, Mertikopoulos, Cevher, *The limits of min-max optimization algorithms: convergence to spurious non-critical sets*, 2020, Figure 2](https://arxiv.org/pdf/2006.09065v2#page=12)

## The cheapest way across is a detour around the most difficult point.

![detour](detour.jpg)

- **What you see:** To flip a magnet, the straight road leads past the critical point, where everything reacts slowly. The cheapest road (outer line) goes far around it. The inner two are held to less heat and still go around.
- **How the picture does it:** Three roads, one obstacle, and at each place a small picture of the material. The reason for the detour can be seen.
- **What it is:** computed on the Ising model.

[Rotskoff, Crooks, *Dynamic Riemannian Geometry of the Ising Model*, 2015, Figure 1](https://arxiv.org/pdf/1510.06734v1#page=1)

## Cooperation or competition alone decides whether a group agrees or splits.

![agree-or-split](agree-or-split.jpg)

- **What you see:** Each corner is an option, each thin line one agent. Below a threshold all stay undecided. Above it, agents that cooperate go to one corner together, and agents that compete spread over all three.
- **How the picture does it:** Two by two: one row for each kind of group, one column for each side of the threshold.
- **What it is:** computed on a small model.

[Franci, Golubitsky, Bizyaeva, Leonard, *A model-independent theory of consensus and dissensus decision making*, 2019, Figure 4](https://arxiv.org/pdf/1909.05765v2#page=16)

## First noise, then a decision, then a copy.

![three-regimes](three-regimes.jpg)

- **What you see:** Read upwards. In the grey zone all paths are one bundle. At the first line they split by class. At the last line each is pulled to one training image.
- **How the picture does it:** Two maps are the ends, the paths fill the time between them, and two lines cut it where the theory says.
- **What it is:** computed on a small example, with images from a real model.

[Biroli, Bonnaire, de Bortoli, Mézard, *Dynamical Regimes of Diffusion Models*, 2024, Figure 1](https://arxiv.org/pdf/2402.18491v1#page=3)

## One rule stretches every small error into a storm. A small change to it makes errors shrink.

![spiral](spiral.jpg)

- **What you see:** A square of starting points, drawn again after each stretch of time in another colour. Left: from the small square outwards into a spiral. Right: from the large red square inwards.
- **How the picture does it:** It follows a whole patch and not a single path, so growing or shrinking is an area.
- **What it is:** computed on a two-player game.

[Cheung, Piliouras, *Chaos, Extremism and Optimism: Volume Analysis of Learning in Games*, 2020, Figure 1](https://arxiv.org/pdf/2005.13996v1#page=1)

## With a large step, training can leave the flat valleys and end in the sharp ones.

![sharper](sharper.jpg)

- **What you see:** 2,000 runs start all over the square. After two steps they have left the middle. At the end all sit in the two narrow minima, although many began in the flat ones.
- **How the picture does it:** The level lines stay fixed, the crowd moves. Three moments are enough.
- **What it is:** computed on a small example.

[Ziyin, Li, Simon, Ueda, *SGD with a Constant Large Learning Rate Can Converge to Local Maxima*, 2021, Figure 7](https://arxiv.org/pdf/2107.11774v4#page=14)

## Stop when the path begins to turn back.

![u-turn](u-turn.jpg)

- **What you see:** From the black dot the path bounces along the narrow valley. At the end the direction of travel (pink) points back against the road covered (blue). That is the signal.
- **How the picture does it:** The whole rule is the angle between two arrows.
- **What it is:** computed on a small example.

[Hoffman, Gelman, *The No-U-Turn Sampler: Adaptively Setting Path Lengths in Hamiltonian Monte Carlo*, 2011, Figure 2](https://arxiv.org/pdf/1111.4246v1#page=6)

## When a step is too large, the overshoot itself brings training back.

![four-stages](four-stages.jpg)

- **What you see:** The valley narrows until the step is too large for it (1), the path starts to swing (2), the swings push it down to where the valley is wider (3), and it is calm again (4).
- **How the picture does it:** One valley, drawn four times. The level lines never change, only the path moves on, one event in each picture.
- **What it is:** computed on a small example.

[Damian, Nichani, Lee, *Self-Stabilization: The Implicit Bias of Gradient Descent at the Edge of Stability*, 2022, Figure 2](https://arxiv.org/pdf/2209.15594v2#page=6)

## Noise shakes training out of the narrow valley and leaves it in the wide one.

![ravine](ravine.jpg)

- **What you see:** Same start, same step. Without noise (dashed) it runs straight into the narrow valley and stays. With noise it jumps to the round bowl and stays there.
- **How the picture does it:** Two paths over one map. The predicted size of the shaking is drawn as an ellipse, and the path fills it.
- **What it is:** computed on a small example.

[Nemenman, *Why can SGD prefer flatter minima? A pedagogical toy model*, 2026, Figure 2](https://arxiv.org/pdf/2612.27731v1#page=5)

## Two paths stop at the same training loss, and one is better on new data.

![two-landings](two-landings.jpg)

- **What you see:** A small step creeps in from below. A large step first swings across, then lands on the flank of the same red ring.
- **How the picture does it:** The third map is the test loss with only the two end points on it. The surprise needs no number: one point is nearer to the centre.
- **What it is:** computed on a small example.

[Nakkiran, *Learning Rate Annealing Can Provably Help Generalization, Even for Convex Problems*, 2020, Figure 1](https://arxiv.org/pdf/2005.07360v1#page=1)

## To stay on the ring you need the right push sideways.

![satellite](satellite.jpg)

- **What you see:** Good samples lie on the red ring. The gradient alone falls to the centre. Too little push crashes, too much flies away.
- **How the picture does it:** A hard idea of sampling becomes a satellite. Everybody knows how that must end.
- **What it is:** drawing.

[Betancourt, *A Conceptual Introduction to Hamiltonian Monte Carlo*, 2017, Figures 13 and 16](https://arxiv.org/pdf/1701.02434v2#page=20) Shown here: two figures side by side.

## A shortcut in the correction bends the path the wrong way.

![bent-paths](bent-paths.jpg)

- **What you see:** Four starts, one goal. Plain steps curve, the right correction goes straight to the star, the popular shortcut makes large detours.
- **How the picture does it:** Same map, same four starts, one change per picture. The shape of the paths is the verdict.
- **What it is:** computed on a small data set.

[Kunstner, Balles, Hennig, *Limitations of the Empirical Fisher Approximation for Natural Gradient Descent*, 2019, Figure 1](https://arxiv.org/pdf/1905.12558v3#page=2)

## The smooth theory misses the real path, and one small term repairs it.

![corrected-path](corrected-path.jpg)

- **What you see:** Black dots are the real steps. The usual smooth curve (blue) leaves them. With the correction (red) it runs through every dot.
- **How the picture does it:** Theory is a line and the run is dots, on one map. The wrong theory is there too, so the gain can be seen.
- **What it is:** computed on a small example.

[Kunin, Sagastuy-Brena, Ganguli, Yamins, Tanaka, *Neural Mechanics: Symmetry and Broken Conservation Laws in Deep Learning Dynamics*, 2020, Figure 4](https://arxiv.org/pdf/2012.04728v2#page=7)

## Run ahead, then go half the way back, and you stand on the hilltop.

![half-way-back](half-way-back.jpg)

- **What you see:** The fast steps (blue) curve around the top. The point half way on the straight line back (purple) lies nearer to it.
- **How the picture does it:** A real network, cut through three points of its own path. A curve and its chord say it all.
- **What it is:** measured on a real network.

[Zhang, Lucas, Hinton, Ba, *Lookahead Optimizer: k steps forward, 1 step back*, 2019, Figure 1, left](https://arxiv.org/pdf/1907.08610v2#page=2) Shown here: the algorithm beside it is left out.

## Training stops at the rim of the good region. The average lies in the middle.

![centre](centre.jpg)

- **What you see:** Left: three runs on the rim, their average in the centre. Then the same two solutions on the test error and on the training loss: the best place has moved.
- **How the picture does it:** The centre is seen before it is read. Placing the same points on two maps shows why training alone cannot find it.
- **What it is:** measured on a real network.

[Izmailov, Podoprikhin, Garipov, Vetrov, Wilson, *Averaging Weights Leads to Wider Optima and Better Generalization*, 2018, Figure 1](https://arxiv.org/pdf/1803.05407v3#page=2)

## The stored examples say that all is well. The full data says that it is not.

![memory-map](memory-map.jpg)

- **What you see:** The black path learns a second task. On the map of the stored examples (second and fourth) it stays where the loss of the first task is low. On the map of all test data it ends at the steep edge.
- **How the picture does it:** The path is the same. Only the red level lines change, from what the method sees to what is true.
- **What it is:** measured on real networks.

[Verwimp, De Lange, Tuytelaars, *Rehearsal revealed: The limits and merits of revisiting samples in continual learning*, 2021, Figure 2](https://arxiv.org/pdf/2104.07446v1#page=5)

## Two networks cannot be averaged until one is moved into the valley of the other.

![two-basins](two-basins.jpg)

- **What you see:** The straight line between A and B crosses a ridge. Reorder the neurons of B, which changes nothing in what it computes, and the line stays in one valley.
- **How the picture does it:** One jump, one cross, one tick.
- **What it is:** drawing.

[Ainsworth, Hayase, Srinivasa, *Git Re-Basin: Merging Models modulo Permutation Symmetries*, 2022, Figure 1](https://arxiv.org/pdf/2209.04836v6#page=3)

## A student that only climbs to the teacher's peak ends as a single point.

![two-clouds](two-clouds.jpg)

- **What you see:** Blue is the teacher, red the student. With one rule it shrinks to a point, with the next it covers one cloud, with the last it covers both.
- **How the picture does it:** The level lines are the goal, the dots are the student. Each picture adds one part of the method and shows what it repairs.
- **What it is:** computed on a small example.

[Yin, Gharbi, Zhang, Shechtman, Durand, Freeman, Park, *One-step Diffusion with Distribution Matching Distillation*, 2023, Figure 3](https://arxiv.org/pdf/2311.18828v4#page=4)

## In a large network you can find any landscape you wish to see.

![bat](bat.jpg)

- **What you see:** A bat, a skull, a cow, Saturn: each is a real two-dimensional cut through the loss of a small trained network.
- **How the picture does it:** It proves its point by being absurd. Remember it before you trust one cut: say how the plane was chosen.
- **What it is:** measured on real networks.

[Skorokhodov, Burtsev, *Loss Patterns of Neural Networks*, 2019, Figure 1](https://arxiv.org/pdf/1910.03867v3#page=1)
