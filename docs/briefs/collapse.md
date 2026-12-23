# Figure brief: neural collapse
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers who have not heard of it.
Facts (Papyan, Han, Donoho 2020). A classifier is trained long past the point where its training error is zero.
- At first, last-layer features of each class are a broad cloud. As training goes on, the features of a class shrink to their class mean.
- The class means, seen from the global mean, move until all have equal length and all pairs have the same, largest possible angle: a simplex equiangular tight frame. For C classes the cosine is -1/(C-1): for 4 classes in 3 dimensions, a regular tetrahedron, 109.5 degrees.
- The classifier's weight vector of each class turns until it is parallel to the class mean.
- The decision then equals: choose the nearest class mean.
- Why: cross-entropy is never zero, so after every example is classified correctly the loss still falls by pushing the margins up. With bounded weights and features, the arrangement with the largest equal margins is this one.
The reader must understand what moves where, and why this end state and no other.
