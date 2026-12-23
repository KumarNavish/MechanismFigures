# Figure brief: why the best of many models is worse than its score
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers who choose the best run on a validation set.
Facts (the winner's curse; order statistics of a binomial).
- Take 200 models that are all equally good: each is right on 70 percent of all questions. Score them on the same 100 validation questions.
- By luck alone the scores spread with a standard deviation of 4.6 points, and the best of the 200 scores about 82.
- Score that winner on 100 new questions: about 70 again. Nothing about the model has changed.
You may simulate it. State what you simulated.
The reader must understand why choosing the top score makes that score too high, although no single score is biased.
