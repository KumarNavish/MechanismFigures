# Figure brief: why a layer with few neurons can hold far more features than neurons, and when it fails
Paper figure 1, at most 180 mm wide and 90 mm high. Audience: machine learning researchers.
Facts (Elhage et al. 2022; compressed sensing; Johnson and Lindenstrauss 1984).
- A layer with d neurons has only d directions at right angles. If features are given directions that are only nearly at right angles, many more fit: for a largest overlap c, the number of directions grows exponentially in d * c * c.
- Random unit directions in d dimensions have overlaps of about 1 / sqrt(d). In 3 dimensions two random directions are often close, in 1000 dimensions almost never.
- To read a feature, project the activity onto its direction. Every other active feature adds its overlap as noise. With k active features of size 1 the noise has a standard deviation of about sqrt(k / d), however many features N are stored. So what counts is how many are active at once, not how many are stored.
- With a threshold at one half, reading goes wrong when sqrt(k / d) is no longer small against one half; the number of stored features N enters only through sqrt(2 log N).
- If all features are active at the same time, the layer can hold no more than d of them.
You may simulate it. State what you simulated.
The reader must understand why the price is paid by features that are active together, and not by those that are only stored.
