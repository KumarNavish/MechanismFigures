# A theorem that comes true

Six more from optimisation, chosen in the same blind comparison as [the ten best](../confirmed) and best first. In each, the theory says what must happen, and a real run shows that it does.

## A step that is too large throws training into a flatter valley.

![catapult](catapult.jpg)

- **Theory:** Between two predicted learning rates the loss first explodes, then settles where the curvature is low.
- **Experiment:** A real Wide ResNet is most accurate between the two predicted lines.
- **How the picture does it:** One throw explains it; the two predicted lines then frame the best result of a real network.

[Lewkowycz, Bahri, Dyer, Sohl-Dickstein, Gur-Ari, *The large learning rate phase of deep learning: the catapult mechanism*, 2020, Figure 1](https://arxiv.org/pdf/2003.02218#page=2)

## Do not lower the learning rate. Raise the batch size.

![bigger-batch](bigger-batch.jpg)

- **Theory:** Both reduce the noise in the updates by the same amount, so they should train alike.
- **Experiment:** The three loss curves lie on each other, and the larger batch needs far fewer updates.
- **How the picture does it:** Three different causes above, one single curve below. The overlap is the proof.

[Smith, Kindermans, Ying, Le, *Don't Decay the Learning Rate, Increase the Batch Size*, 2017, Figures 1 and 2](https://arxiv.org/pdf/1711.00489#page=4) Shown here: the two figures of the page, one above the other.

## Tune the small model, and the large one is tuned too.

![tune-small](tune-small.jpg)

- **Theory:** With the right scaling for width, the best learning rate no longer depends on the size.
- **Experiment:** Left, the best rate moves with each size. Right, it stays where it is.
- **How the picture does it:** The same axes twice. Only the place of the lowest point changes, and two arrows name it.

[Yang, Hu, Babuschkin, Sidor, Liu et al., *Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer*, 2022, Figure 1](https://arxiv.org/pdf/2203.03466#page=1)

## A deep network fails at the depth where its layers forget the input.

![rank-collapse](rank-collapse.jpg)

- **Theory:** Without batch norm, the last layer sinks towards rank one as depth grows. With it, the rank provably stays high.
- **Experiment:** Accuracy falls to chance at the same depth. With batch norm it does not.
- **How the picture does it:** Cause on the left, consequence on the right, over the same axis: the eye carries the depth across.

[Daneshmand, Kohler, Bach, Hofmann, Lucchi, *Batch Normalization Provably Avoids Rank Collapse for Randomly Initialised Deep Networks*, 2020, Figure 1](https://arxiv.org/pdf/2003.01652#page=3)

## Training climbs to the edge of stability and stays there.

![stability-line](stability-line.jpg)

- **Theory:** Gradient descent is stable only up to a sharpness of 2 / step size: the dashed lines.
- **Experiment:** Cut the step size at the dotted line, and the network climbs to the new limit.
- **How the picture does it:** The limit is drawn before the data reaches it. Then one knob is turned, and the data follows.

[Cohen, Kaur, Li, Kolter, Talwalkar, *Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability*, 2021, Figure 6](https://arxiv.org/pdf/2103.00065#page=6)

## The noise in the gradients tells how large a useful batch can be.

![batch-limit](batch-limit.jpg)

- **Theory:** Averaging helps only until the noise is gone, so the noise predicts the largest useful batch.
- **Experiment:** From digits to Dota, over about six powers of ten, most tasks lie near the line.
- **How the picture does it:** One line for the prediction, one dot for each real task, each called by its name.

[McCandlish, Kaplan, Amodei, OpenAI Dota Team, *An Empirical Model of Large-Batch Training*, 2018, Figure 4](https://arxiv.org/pdf/1812.06162#page=10)
