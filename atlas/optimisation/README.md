# A theorem that comes true

Twelve figures from optimisation papers. In each, the theory says what must happen, and a real run or a real image shows that it does. Best first, by two readers who saw only the pictures.

## A simple program recovers everything, until it suddenly recovers nothing.

![edge-of-recovery](edge-of-recovery.jpg)

- **Theory:** The boundary between the two is one number computed from geometry: the yellow curve.
- **Practice:** Random problems switch from success (white) to failure (black) on that curve.
- **How the picture does it:** The predicted curve is laid over the raw outcomes. Two different problems, one theory.

[Amelunxen, Lotz, McCoy, Tropp, *Living on the edge: Phase transitions in convex programs with random data*, 2013, Figure 2.4](https://arxiv.org/pdf/1303.6672#page=9)

## A deep network fails at the depth where its layers forget the input.

![rank-collapse](rank-collapse.jpg)

- **Theory:** Without batch norm, the last layer sinks towards rank one as depth grows. With it, the rank provably stays high.
- **Practice:** Accuracy falls to chance at the same depth. With batch norm it does not.
- **How the picture does it:** Cause on the left, consequence on the right, over the same axis: the eye carries the depth across.

[Daneshmand, Kohler, Bach, Hofmann, Lucchi, *Batch Normalization Provably Avoids Rank Collapse for Randomly Initialised Deep Networks*, 2020, Figure 1](https://arxiv.org/pdf/2003.01652#page=3)

## A step that is too large throws training into a flatter valley.

![catapult](catapult.jpg)

- **Theory:** Between two predicted learning rates the loss first explodes, then settles where the curvature is low.
- **Practice:** A real Wide ResNet is most accurate between the two predicted lines.
- **How the picture does it:** One throw explains it; the two predicted lines then frame the best result of a real network.

[Lewkowycz, Bahri, Dyer, Sohl-Dickstein, Gur-Ari, *The large learning rate phase of deep learning: the catapult mechanism*, 2020, Figure 1](https://arxiv.org/pdf/2003.02218#page=2)

## The noise in the gradients tells how large a useful batch can be.

![batch-limit](batch-limit.jpg)

- **Theory:** Averaging helps only until the noise is gone, so the noise predicts the largest useful batch.
- **Practice:** From digits to Dota, over about six powers of ten, most tasks lie near the line.
- **How the picture does it:** One line for the prediction, one dot for each real task, each called by its name.

[McCandlish, Kaplan, Amodei, OpenAI Dota Team, *An Empirical Model of Large-Batch Training*, 2018, Figure 4](https://arxiv.org/pdf/1812.06162#page=10)

## Tune the small model, and the large one is tuned too.

![tune-small](tune-small.jpg)

- **Theory:** With the right scaling for width, the best learning rate no longer depends on the size.
- **Practice:** Left, the best rate moves with each size. Right, it stays where it is.
- **How the picture does it:** The same axes twice. Only the place of the lowest point changes, and two arrows name it.

[Yang, Hu, Babuschkin, Sidor, Liu et al., *Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer*, 2022, Figure 1](https://arxiv.org/pdf/2203.03466#page=1)

## Adam beats gradient descent because of the rare classes.

![rare-classes](rare-classes.jpg)

- **Theory:** Gradient descent learns a class at a speed set by how often it occurs. Sign descent, the core of Adam, does not.
- **Practice:** Add many rare classes to MNIST: gradient descent leaves them behind (yellow), Adam learns them.
- **How the picture does it:** No gap; make the suspected cause and the gap appears; split it by class and the culprit stands out.

[Kunstner, Yadav, Milligan, Schmidt, Bietti, *Heavy-Tailed Class Imbalance and Why Adam Outperforms Gradient Descent on Language Models*, 2024, Figure 2](https://arxiv.org/pdf/2402.19449#page=3)

## Do not lower the learning rate. Raise the batch size.

![bigger-batch](bigger-batch.jpg)

- **Theory:** Both reduce the noise in the updates by the same amount, so they should train alike.
- **Practice:** The three loss curves lie on each other, and the larger batch needs far fewer updates.
- **How the picture does it:** Three different causes above, one single curve below. The overlap is the proof.

[Smith, Kindermans, Ying, Le, *Don't Decay the Learning Rate, Increase the Batch Size*, 2017, Figures 1 and 2](https://arxiv.org/pdf/1711.00489#page=4) Shown here: the two figures of the page, one above the other.

## One convex program takes the people out of the airport.

![background](background.jpg)

- **Theory:** A matrix that is low rank plus sparse can be split into its two parts exactly, under mild conditions.
- **Practice:** Video frames split into the hall and the people who walk. The man who never moves stays in the hall.
- **How the picture does it:** The two terms of the equation become two pictures that everybody can name.

[Candès, Li, Ma, Wright, *Robust Principal Component Analysis?*, 2009, Figure 2, a to c](https://arxiv.org/pdf/0912.3599#page=25) Shown here: columns d and e, another method, are left out.

## A few lines of a scan are enough for the whole picture.

![head-scan](head-scan.jpg)

- **Theory:** If the image has few edges, the image with the least total variation is the true one.
- **Practice:** a: the head. b: the 22 lines that are measured. c: the usual method. d: the new one, exact.
- **How the picture does it:** Same data, two methods, next to the truth. The failure shows how little was measured.

[Candès, Romberg, Tao, *Robust Uncertainty Principles: Exact Signal Reconstruction from Highly Incomplete Frequency Information*, 2004, Figure 1](https://arxiv.org/pdf/math/0409186#page=3)

## When training turns in circles, step back and you arrive.

![step-back](step-back.jpg)

- **Theory:** In a two-player game gradient steps spiral outwards. A step back along the chord leads to the centre.
- **Practice:** In a real GAN each step back (orange) makes the images better at once.
- **How the picture does it:** The small game explains what each tooth of the real curve is.

[Chavdarova, Pagliardini, Stich, Fleuret, Jaggi, *Taming GANs with Lookahead-Minmax*, 2020, Figures 1 and 2](https://arxiv.org/pdf/2006.14567#page=2) Shown here: the captions are left out.

## Training climbs to the edge of stability and stays there.

![stability-line](stability-line.jpg)

- **Theory:** Gradient descent is stable only up to a sharpness of 2 / step size: the dashed lines.
- **Practice:** Cut the step size at the dotted line, and the network climbs to the new limit.
- **How the picture does it:** The limit is drawn before the data reaches it. Then one knob is turned, and the data follows.

[Cohen, Kaur, Li, Kolter, Talwalkar, *Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability*, 2021, Figure 6](https://arxiv.org/pdf/2103.00065#page=6)

## Raise the learning rate, and training goes from rest to chaos.

![route-to-chaos](route-to-chaos.jpg)

- **Theory:** Beyond the predicted line the weights must swing between two values.
- **Practice:** A linear network swings between two values, then four, then chaos, as in physics.
- **How the picture does it:** One knob along the axis. Each fork is a change of behaviour that can be counted.

[Ghosh, Kwon, Wang, Ravishankar, Qu, *Learning Dynamics of Deep Linear Networks Beyond the Edge of Stability*, 2025, Figure 1](https://arxiv.org/pdf/2502.20531#page=3)
