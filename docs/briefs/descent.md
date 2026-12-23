# Figure brief: why the test error peaks when a model has just enough parameters to fit the data
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers.
Facts (Belkin et al. 2019; Hastie et al. 2019; Nakkiran et al. 2019).
- Fit n noisy training points with p features by least squares; when several solutions fit, take the one with the smallest norm (gradient descent from zero finds it).
- p much smaller than n: the fit cannot follow the noise. p equal to n: exactly one solution passes through all points, noise included, and it must take whatever weights that needs: some directions of the data are barely covered, noise in them is divided by a very small singular value, the weights and the function between the points become huge. p much larger than n: many solutions fit all points; the smallest-norm one spreads the job over many features, so the weights are small again and the function between the points is calm.
- So the test error falls, rises to a peak at p = n, and falls again, although the training error is zero from p = n onwards. The size of the weights has the same peak.
- The peak is made by noise: without label noise or with a little ridge penalty it almost disappears.
You may simulate it (for example random Fourier or cosine features in one dimension). State what you simulated.
The reader must understand why exactly at p = n, and why more parameters after that help.
