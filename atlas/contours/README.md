# An update on a map

Twelve figures that draw what an update does on the level lines of a loss or a density. The lines are the ground and stay pale. The path is the actor. Where it ends is the point.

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
