# Figure brief: why momentum needs the square root of the steps
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers who train with momentum but do not know the theorem.
Facts (gradient descent and heavy-ball momentum on a quadratic, best constants for each).
- The condition number k is the largest curvature divided by the smallest: how long and narrow the valley is.
- Theory: to make the error a fixed factor smaller, gradient descent needs steps in proportion to k. Momentum needs steps in proportion to the square root of k.
- Best constants: gradient descent has step size 2/(L+m) and loses a factor (k-1)/(k+1) per step. Momentum has step size 4/(sqrt L + sqrt m)^2 and momentum ((sqrt k - 1)/(sqrt k + 1))^2, and loses about (sqrt k - 1)/(sqrt k + 1) per step.
- Why: in the narrow direction the step size is limited, so along the flat direction each step of gradient descent is tiny. Momentum adds up these small pushes, and they all point the same way.
You may simulate it. State what you simulated.
The reader must understand the theorem and see it come true in a run.
