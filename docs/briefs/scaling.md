# Figure brief: why attention scores are divided by the square root of the dimension
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers.
Facts (Vaswani et al. 2017).
- An attention score is the dot product of a query and a key: a sum of d products, one for each dimension. With independent entries of mean 0 and variance 1, each product has mean 0 and variance 1, so the score has standard deviation sqrt(d).
- The softmax turns the scores of all keys into weights that sum to 1. Weights depend on differences between scores: a difference of g gives a ratio of exp(g). With large d the differences are large, one key takes nearly all the weight, whichever key happens to be ahead.
- The gradient of the weights with respect to the scores is diag(w) - w w^T. It goes to zero when one weight goes to 1, so learning stops.
- Dividing the scores by sqrt(d) gives them standard deviation 1 at every d. The weights stay shared and the gradient stays alive. Dividing by d would shrink the differences to zero for large d: the weights become equal whatever the query says.
The reader must understand why the scores spread with d, why that stops learning, and why sqrt(d) and not d or nothing.
