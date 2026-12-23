# Figure brief: why weight decay sets the speed of a network with normalisation layers, not its size
Paper figure 1, at most 180 mm wide and 90 mm high. Audience: machine learning researchers.
Facts (van Laarhoven 2017; Li and Arora 2020; Wan et al. 2021).
- With normalisation layers the loss does not change if a layer's weights w are multiplied by a positive number. So the gradient is orthogonal to w, and its length is proportional to 1 / |w|.
- An SGD step orthogonal to w always makes w longer. Weight decay makes it shorter by the factor (1 - step size times decay). What the network computes depends only on the direction of w, so what matters is the angle by which one step turns w.
- Growth and decay balance: whatever the start, |w| moves to a fixed value, and the angle for each step moves to sqrt(2 times step size times decay), which depends neither on the start nor on the size of the gradients, nor on the layer.
- Without weight decay |w| grows for ever and the angle falls towards zero: learning slows down by itself.
- A layer that starts 10 times too large turns 100 times too slowly at first, and needs about 1 / (step size times decay) steps to get back.
You may simulate it. State what you simulated.
The reader must understand why the angle ends at the same value for every start.
