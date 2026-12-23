# Figure brief: why the average of the steps of noisy gradient descent is far better than any single step
Paper figure 1, at most 180 mm wide and 90 mm high. Audience: machine learning researchers.
Facts (Polyak and Juditsky 1992; Bach and Moulines 2013; Mandt et al. 2017).
- Stochastic gradient descent with a constant step size on a quadratic loss does not converge: it reaches the neighbourhood of the minimum and then wanders around it for ever. The size of that neighbourhood is set by the step size and the noise, not by the number of steps. In each direction the stationary variance is close to step size times noise variance / (2 times curvature), for small steps.
- The wandering has a finite memory: about 1 / (step size times curvature) steps. After that the iterate has forgotten where it was, and the errors at distant times point in unrelated directions.
- The average of all iterates therefore cancels the wandering. Its squared error falls as 1 / number of steps, for a constant step size: after the memory has passed, noise variance / (curvature squared times number of steps) in each direction, independent of the step size.
- The start is forgotten more slowly by the average than by the last iterate, so early on the average is worse.
You may simulate it. State what you simulated.
The reader must understand why the last iterate stays as bad as it is, and why the average does not.
