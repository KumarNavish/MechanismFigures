# Figure brief: why a deep linear network learns one thing after another, in sudden steps
Paper figure 1, at most 180 mm wide and 90 mm high. Audience: machine learning researchers.
Facts (Saxe, McClelland, Ganguli 2014; Gidel et al. 2019; Arora et al. 2019).
- A two-layer linear network, output = W2 W1 x, is trained by gradient descent from small random weights on a linear target whose matrix has singular values s1 > s2 > s3 ... The inputs are white.
- The loss does not fall smoothly. It stays on plateaus and drops in steps. At each step the network learns one more singular direction of the target, the strongest first.
- Reason: the strength a of a direction in the product W2 W1 obeys da/dt = 2 a (s - a). The speed is proportional to what is there already, so a direction that starts near zero grows as exp(2 s t), invisible for a long time, and then suddenly completes. The time until it is learned is about ln(s / a0) / (2 s), with a0 the small initial strength.
- A one-layer linear network, output = W x, obeys da/dt = s - a: all directions are learned at the same speed, from the first moment, without steps. At any moment before the end the two-layer network has low rank, the one-layer network does not.
You may simulate it. State what you simulated.
The reader must understand why the learning comes in steps, and why the strongest direction is first.
