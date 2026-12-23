# Figure brief: why two keys collide so soon
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: programmers who give each item a random ID and believe that a large space is safe.
Facts (n items, each gets one of N random IDs).
- Theory: a collision needs a pair. n items make n(n-1)/2 pairs, and each pair collides with probability 1/N. The chance of at least one collision is about 1 - exp(-n(n-1)/(2N)).
- Therefore the first collision is expected at about 1.25 times the square root of N items, not at a fixed share of N.
- Common belief: the danger begins when a good part of the space is full.
- Example: with N = 1,000,000 IDs, the chance reaches one half at about 1,180 items, when 0.12% of the space is used.
You may run it. State what you ran.
The reader must understand why it happens so soon, and see the theory come true in the run.
