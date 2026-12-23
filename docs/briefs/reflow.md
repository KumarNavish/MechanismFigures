# Figure brief: why straightening a flow makes one-step generation possible
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers who know diffusion models a little.
Facts (Liu, Gong, Liu 2022, rectified flow).
- A noise sample x0 and a data sample x1 are paired at random. The point x_t = (1-t) x0 + t x1 moves along the straight line between them with velocity x1 - x0.
- A network learns v(x, t): the average of x1 - x0 over all lines that pass through x at time t. Where lines cross, the average differs from each single line.
- Generation solves dx/dt = v(x, t) from noise. Solutions of an ODE cannot cross. So the paths of the learned flow turn away where the straight lines crossed: they are curved. The distribution at each t is the same as that of the lines, so noise still becomes data.
- One big Euler step follows the velocity at the start. On a curved path it misses the data (at t = 0 the average velocity points to the mean of the data). Many small steps are needed.
- Reflow: simulate the learned flow, and pair each x0 with the x1 where its own path ended. These pairs do not cross in one dimension, or cross far less. Train again on straight lines between the new pairs. Now the average at each point is one line, the paths are nearly straight and one step lands on the data.
The reader must understand why the first flow is curved, why one step fails, and why new pairs repair it.
