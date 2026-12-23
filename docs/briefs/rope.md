# Figure brief: why rotary position embedding sees only relative position
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers who use transformers but have never understood this.
Facts (Su et al. 2021, RoPE).
- A query or key vector of dimension d is split into d/2 two-dimensional pairs. Pair k at token position m is rotated by the angle m*theta_k, theta_k = 10000^(-2k/d).
- Attention score is the dot product q_m . k_n. In each pair both vectors are rotated, by m*theta_k and n*theta_k; a dot product depends only on the angle between them, so the pair contributes |q||k| cos(phi_k + (m-n) theta_k).
- Shifting both tokens by the same amount rotates both vectors together and leaves the score unchanged.
- Fast pairs (small k) turn many times over a sentence and resolve nearby offsets; slow pairs barely turn and separate far offsets.
The reader must understand why absolute position cancels and what the many frequencies are for.
