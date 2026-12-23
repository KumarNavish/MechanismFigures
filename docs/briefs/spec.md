# Figure brief: why speculative decoding is faster and still exact
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers.
Facts (Leviathan, Kalman, Matias 2023).
- A large model writes one token per pass. A pass over many tokens in parallel takes about as long as a pass over one.
- A small model drafts g tokens quickly, one after another. The large model checks all g in one pass.
- At each position, the draft drew token x from q(x). The large model has p(x). x is accepted with probability min(1, p(x)/q(x)). At the first rejection, the token is redrawn from the normalised excess max(0, p - q), and all later drafts are discarded. If all are accepted, the pass gives one extra token.
- So the output has exactly distribution p: accepted mass min(p, q) plus the redrawn excess p - q where p > q. The acceptance rate is the overlap, sum of min(p, q).
- With acceptance rate a per token, one large pass yields (1 - a^(g+1)) / (1 - a) tokens on average. Example: a = 0.8, g = 4: 3.36 tokens.
The reader must understand why the result is exactly the large model's distribution although a worse model proposed the tokens, and where the speed comes from.
