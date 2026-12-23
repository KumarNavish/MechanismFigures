# Figure brief: why a crowd of different clocks falls into step only above a critical coupling
Paper figure 1, at most 180 mm wide and 90 mm high. Audience: machine learning researchers.
Facts (Kuramoto 1975; Strogatz 2000).
- N oscillators, each with its own natural frequency w_i, drawn from a bell-shaped distribution g centred at 0. Each one is pulled towards the others: d(angle_i)/dt = w_i + K r sin(psi - angle_i), where r exp(i psi) is the mean of exp(i angle) over all oscillators. r is 0 if they are spread evenly and 1 if all agree.
- An oscillator locks to the crowd if its own frequency is smaller than the pull K r, else it drifts around for ever. So the crowd can hold only those with |w| < K r, and r itself is made by those that are held.
- For small K the only solution of this loop is r = 0. Above K_c = 2 / (pi g(0)) a second solution appears, and r grows as the square root of K - K_c near it. For a Lorentzian g with width 1: K_c = 2 and r = sqrt(1 - K_c / K).
- For finite N, r stays near 1 / sqrt(N) below K_c.
You may simulate it. State what you simulated.
The reader must understand why nothing happens until K_c, and which oscillators join first.
