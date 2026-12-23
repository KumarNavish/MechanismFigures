# Figure brief: why adding more voters stops helping
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers who let several language models vote.
Facts (Condorcet 1785; Ladha 1992; effective number of votes, Kish 1965).
- Voters that are each right with probability 0.7 and err independently: the majority of 9 is right with probability 0.90, of 101 almost always.
- Language models share training data, so they tend to be wrong on the same questions. If two voters' errors have correlation r, n voters are worth only n / (1 + (n-1) r) independent ones. With r = 0.4, 9 voters are worth 2.1, and no number of voters is worth more than 1/r = 2.5.
- On a hard question almost all are wrong together, and the majority is wrong with confidence. On an easy question almost all are right, and the vote was not needed.
You may simulate it. State what you simulated.
The reader must understand why more voters do not help when they share their mistakes, although each voter is as good as before.
