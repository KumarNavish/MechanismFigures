# Figure brief: why a student learns more from a teacher's doubts than from the right answers
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: machine learning researchers who know classification, not distillation.
Facts (Hinton, Vinyals and Dean 2015).
- A label says only "2". A trained teacher says for one handwritten 2 that it also looks a little like a 3, and for another 2 that it looks a little like a 7. These small probabilities say which classes are alike.
- In their experiment on handwritten digits, every 3 was removed from the student's training images. With the teacher's probabilities the student still got 98.6 percent of the test 3s right, after the bias of that class was corrected, although it had never seen a 3.
You may use invented probabilities for the single examples if you say so.
The reader must understand how a student can learn about a digit that it never saw.
