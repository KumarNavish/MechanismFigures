# Figure brief: why gradient descent stays at the edge of stability
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers who have not seen this result.
Facts (Damian, Nichani, Lee 2023, "Self-stabilization"). Gradient descent with step size eta. S is the sharpness: the largest eigenvalue of the Hessian, along direction u.
- Along u the loss is locally a parabola with curvature S. A step multiplies the displacement x along u by (1 - eta*S). For S < 2/eta the displacement shrinks; for S > 2/eta it flips sign and grows.
- Along the other direction y, the ordinary gradient pushes the iterate toward larger S (progressive sharpening, rate alpha).
- The cubic term of the loss: when x is large, the gradient has an extra component that pushes y back toward smaller S, by an amount proportional to x^2. So the growing oscillation itself lowers the sharpness, below 2/eta, and the oscillation dies.
- The cycle repeats. Sharpness therefore hovers at 2/eta instead of growing without bound.
- Reduced model: x_{t+1} = -(1 + eta*y_t) x_t ; y_{t+1} = y_t + eta*(alpha - (beta/2) x_t^2), with y = S - 2/eta. Loss near the minimum: L(x,y) = (1/2)(2/eta + y) x^2 - alpha*y (up to constants, beta = 1).
The reader must understand why it does not diverge and why it does not settle.
