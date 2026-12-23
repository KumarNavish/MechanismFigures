# Figure brief: why picking the best of many answers by a learned score ends in worse answers
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers.
Facts (Gao, Schulman, Hilton 2022, reward model overoptimisation; the optimiser's curse, Smith and Winkler 2006).
- A model writes n answers. A learned score, equal to the true quality plus an error, picks the one with the highest score.
- With few answers the winner is really better than average. With very many, the winner is above all an answer whose error is large: its score is far above its true quality. If errors have a heavier tail than quality, the true quality of the winner rises, reaches a peak and falls back to the average, while its score keeps rising.
- Nothing is wrong with the score on ordinary answers; there it agrees well with true quality. The selection looks for the places where it is wrong.
You may simulate it (for example quality normal, error with a heavier tail). State what you simulated.
The reader must understand why more choice makes the chosen answer worse, although the score is good on average.
