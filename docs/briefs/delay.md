# Figure brief: why old gradients make training swing, and in the end explode, although the same step size is safe without delay
Paper figure 1, at most 180 mm wide and 90 mm high. Audience: machine learning researchers.
Facts (delay equations: Hayes 1950; asynchronous stochastic gradient descent: Niu et al. 2011, Lian et al. 2015, Arjevani et al. 2020; Mitliagkas et al. 2016).
- In asynchronous training each worker computes a gradient at weights that are old when the gradient arrives. With delay tau the update is x(t+1) = x(t) - s * g(x(t - tau)).
- On a quadratic loss with curvature a, without delay, any step s < 2 / a converges, and s < 1 / a without any swing.
- With delay tau, for small s a: no swing if s a tau < 1 / e (0.37), a swing that dies out if s a tau < pi / 2 (1.57), a swing that grows above that. Exact for whole steps: stable if s a < 2 sin(pi / (2 (2 tau + 1))).
- The reason: the update still pushes in the direction that was right tau steps ago. It goes on pushing after the bottom has been passed.
- So the largest safe step falls as 1 / delay, and the period of the swing at the limit is about 4 tau.
You may simulate it. State what you simulated.
The reader must understand why information that is merely late, not wrong, turns a correction into a push.
