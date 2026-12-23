# Figure brief: why a learner that copies an expert well still fails on long tasks, and why asking the expert about the learner's own states repairs it
Paper figure 1, at most 180 mm wide and 90 mm high. Audience: machine learning researchers.
Facts (Ross and Bagnell 2010; Ross, Gordon and Bagnell 2011).
- Behaviour cloning trains a policy on states that the expert visited. It copies the expert there, except for a small error with probability eps at each step.
- The expert never leaves the good states, so the data say nothing about what to do elsewhere. After one mistake the learner is in a state that it has never seen, and has no reason to come back: it can go wrong at each later step.
- The expected number of wrong steps in a task of length T therefore grows as eps * T * T / 2, as long as eps * T is small, in place of eps * T.
- DAgger lets the learner act, asks the expert what it would have done in the states that the learner reached, and trains on these too. The learner then knows how to come back, after k steps on average. The number of wrong steps grows as eps * T * k, linear in T.
- If the learner can come back by itself, for example because the system is stable, cloning also grows linearly.
You may simulate it. State what you simulated.
The reader must understand why a small error rate is no small error, and what exactly the expert's extra answers change.
