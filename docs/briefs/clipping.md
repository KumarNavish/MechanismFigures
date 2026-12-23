# Figure brief: why one rare huge gradient ruins plain SGD but not clipped SGD
Paper figure 1, at most 180 mm wide and 90 mm high. Audience: machine learning researchers.
Facts (Zhang et al. 2020, Why are adaptive methods good for attention models; Gorbunov et al. 2020).
- In some models, as in attention models for language, the gradient noise has heavy tails: most noise is moderate, but the probability of a noise larger than x falls only as x to the power -a, with a between 1 and 2, so the variance is infinite.
- Plain SGD moves by step size times gradient. The largest of T noises grows as T to the power 1/a, faster than the square root of T, so a single step decides the distance from the minimum, and running longer brings larger jumps. The mean squared distance does not exist.
- Clipping scales a gradient that is longer than c down to length c. A rare huge gradient then moves the iterate no further than step size times c. This costs a small bias, because the clipped noise and gradient no longer average to the true gradient; a larger c has less bias and more noise.
- With light tails (Gaussian noise) clipping brings nothing, and the two behave the same.
You may simulate it. State what you simulated.
The reader must understand what one large gradient does to each method, and that the difference comes from the tail and not from the usual noise.
