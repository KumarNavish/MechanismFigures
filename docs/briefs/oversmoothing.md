# Figure brief: why a graph network gets better with a few layers and useless with many
Paper figure 1, at most 180 mm wide and 90 mm high. Audience: machine learning researchers.
Facts (Li et al. 2018; Oono and Suzuki 2020; Keriven 2022; Wu et al. 2023).
- Each layer of a graph convolution replaces the feature of a node by the mean over the node and its neighbours.
- Friends are mostly of the same class. So the first means remove the noise of single nodes: the spread inside a class falls by about 1 / (number of neighbours) in variance at the first layer.
- But some edges cross to the other class. With a share q of crossing edges, the distance between the two class means shrinks by the factor 1 - 2q at every layer, for ever.
- The noise inside a class falls fast at first and then no longer much, while the means go on moving together. So the separation (distance of the means over the spread) rises, has a peak after a few layers and then falls, and in the end all nodes have the same value.
- With fewer crossing edges the peak comes later. With no crossing edge there is no decline.
You may simulate it, for example on a random graph with two groups. State what you simulated.
The reader must understand why the same operation first helps and then destroys.
