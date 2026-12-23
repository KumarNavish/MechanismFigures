# Figure brief: why the second task destroys the first one most when the two are half alike
Paper figure 1, at most 180 mm wide and 90 mm high. Audience: machine learning researchers.
Facts (Evron et al., COLT 2022, How catastrophic can catastrophic forgetting be in linear regression?).
- A linear model is trained to zero error on task A, then to zero error on task B, by gradient descent from where it was. One set of weights solves both tasks exactly.
- Training on a task moves the weights straight to the nearest point that solves this task: an orthogonal projection onto its solutions.
- Forgetting is the error on task A after training on B. With one input direction for each task and an angle between the two directions, forgetting is proportional to cos² times sin² of the angle: zero if the inputs are orthogonal (B does not touch what A needs), zero if they are the same (B asks for nothing new), largest at 45 degrees.
- If the two tasks are repeated in turn, forgetting falls with every repetition, by a factor cos⁴ of the angle for each round, so slowly if the tasks are nearly the same.
You may simulate it, also with many inputs for each task and in higher dimension. State what you simulated.
The reader must understand why neither very similar nor very different tasks hurt, and why those in between do.
