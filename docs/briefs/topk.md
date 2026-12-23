# Figure brief: why a student that learns from the teacher's top few words becomes too sure
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers.
Facts (Anshumann et al. 2025, sparse logit sampling).
- In distillation a student language model learns the teacher's probability for every next word. Storing all of them (about 100,000 per position) is too expensive, so one stores the k largest and rescales them to sum to 1.
- The words left out have small probabilities each, but together a large part, for example 40 %. After rescaling, the student is taught that they never occur, and that the top words are more probable than the teacher believes: 0.30 becomes 0.50 if the kept words held 0.60. The student is overconfident, on every example in the same direction, so more data does not repair it.
- Alternative at the same cost: draw k words at random from the teacher's distribution, and give each draw the weight 1/k. One example is a crude picture of the distribution, but the average over many examples is exactly the teacher's distribution, tail included.
You may simulate it. State what you simulated.
The reader must understand why the cheap exact-looking choice is wrong for ever, and why the noisy choice is right on average.
