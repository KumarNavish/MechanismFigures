# Figure brief: why momentum makes training faster, and why too much of it makes it circle
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers.
Facts (heavy ball, Polyak 1964). Update: v <- b v - s grad f(w), w <- w + v.
- In a long narrow valley a plain gradient step must be small because of the steep walls, so it creeps along the flat floor.
- With momentum, pushes along the floor add up over steps, pushes across it alternate in sign and cancel. The same step size gets much further in the same number of steps.
- With b too close to 1 the path runs past the minimum, comes back and circles for a long time.
Compute it, for example f(x, y) = (x^2 + 20 y^2) / 2, the same start and step size, b = 0, about 0.7 and about 0.97. State what you computed.
The reader must understand why adding up old steps helps and why too much of it hurts.
