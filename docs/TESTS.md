# Tests of the repository

One agent draws a [brief](briefs) with the repository, another draws it without. Same model, same tools, at most 8 full renders. Two of the nine briefs are not published here. Readers see both figures and captions under neutral names, in changing order, and say which one is easier to understand, looks more like the first figure of a top paper, and should be published. The numbers count topics that the repository won by majority. 23 December 2026, Claude Opus 5.6.

| Round | Repository | Topics | Readers | Easier to understand | Better looking | Publish | Minutes with / without |
|---|---|---|---|---|---|---|---|
| 1 | first draft of 2.0 | 6 | 2 | 1 of 6 | 3 of 6, 2 split | 2 of 6, 1 split | 4 to 7 / 10 to 18 |
| 2 | every "why" answered in the picture | 3 new | 3 | 2 of 3 | 0 of 3 | 1 of 3 | 5 to 16 / 19 to 21 |
| 3 | one large picture, more colour | same 3 | 3 | 1 of 3 | 0 of 3 | 1 of 3 | 5 to 8 / same figures |
| 4 | design first, two drafts, hostile reviewer: **version 2.0.0** | 4 that were lost before | 3 | 3 of 4 | 0 of 4 | 2 of 4 | 4 to 6 / same figures |

Version 1.0.2 took 13 to 22 minutes on three of the topics. Against the first draft of 2.0, two readers preferred the new figure in 1 topic and were split in 2.

**These rounds asked the wrong question.** The readers knew the brief and said which figure they preferred. That rewards figures that look sophisticated. The owner of this repository looked at two winners of round 4 and called them abstract art: surfaces and planes in invented spaces that the reader must learn first.

## Round 5: only the picture

One new reader for each figure sees the image without caption or brief, explains what happens and why, lists what had to be guessed, and rates the effort from 1 (instant) to 10 (a puzzle). 23 December 2026, Claude Opus 5.6.

| Topic | Figure | Effort | Worst obstacle that the reader named |
|---|---|---|---|
| `scaling` | 2.0.0 | 6 | the domes: nothing says what a position on the surface means |
| | 2.1.0 | 4 | the last column: when is 1 added (relabelled after this reading) |
| `descent` | 2.0.0 | 6 | the planes that hide the line and the points |
| | 2.1.0 | 3 | a band without a label (labelled after this reading) |
| `rope` | without the repository | 5 | the 3D view with overlapping curves and sheets |
| | with 2.1.0 | 4 | the words "query", "key" and "pair" |
| `spec` | without the repository | 5 | a slanted slab with time, place and verdict in one shape |
| | with 2.1.0 | 4 | from one rejected word to stacks of ten draws |
| `collapse` | without the repository | 5 | threads, curves and fans that overlap |
| | with 2.1.0 | 4 | arrows, rods and dots that overlap |

All readers explained the mechanism correctly, so the test separates figures by effort only. The two redrawn figures for `scaling` and `descent` were made by the session that wrote the method, not by a test agent. The agents for `rope`, `spec` and `collapse` had only the repository and the brief; `rope`, `spec` and `collapse` were also used in earlier rounds, and the figures without the repository are the ones from those rounds. One reader for each figure, the same model as the agents: a direction, not a proof. The topics of the worked examples and cannot be used for a test again.

## Round 6: one idea

The owner found the figures of 2.1.0 better, but still cluttered. The method of 2.2.0 allows one idea, three states and about 35 words. Two new readers saw figures from both sides, mixed, without caption or brief. 23 December 2026, Claude Opus 5.6.

| Topic | Without the repository | With 2.2.0 |
|---|---|---|
| `eos` | 7, cluttered | 2, not cluttered |
| `reflow` | 7, cluttered | 3, not cluttered |
| `collapse` | 8, cluttered | 3, mostly clean |

Each figure was drawn in 60 to 110 seconds. The briefs ask for a full paper figure; the figures with the repository show one idea of the brief and leave the rest to the caption, so they are easier partly because they say less. The figures without the repository are the ones of the earlier rounds, whose agents were not asked to be simple. One reader for each figure.

`eos` was drawn a second time with the same text: a good figure, but a record over time that was harder to take in. One sentence was added (draw what a teacher would draw on a whiteboard, not a record over time), and a third agent then drew nearly the same picture as the first. A brief about a pin tumbler lock tested a thing with depth: the agent chose 3D, a cutaway in three states, in under 5 minutes. No reader has rated these last figures.

## Round 7: the landmarks

Three new topics: [`vote`](briefs/vote.md), [`topk`](briefs/topk.md), [`proxy`](briefs/proxy.md). One agent drew each with 2.2.0, one with the sixteen landmarks and a sentence that points to them. Two new readers for each figure, picture only. 23 December 2026, Claude Opus 5.6.

| Topic | 2.2.0: effort, how striking | Landmarks, first text | Landmarks, final text: 2.3.0 |
|---|---|---|---|
| `vote` | 2 and 2, 7 and 8 | 3 and 3, 6 and 7 | 2 and 2, 6 and 7 |
| `topk` | 5 and 5, 5 and 6 | 5 and 5, 6 and 6 | 4 and 4, 5 and 5 |
| `proxy` | 3 and 3, 8 and 8 | 3 and 3, 8 and 8 | 3 and 3, 8 and 8 |

To look at the landmarks did not help by itself. Two sentences were added: use a thing that everybody knows, as the best landmarks do, and name each thing where the eye starts. With them the figures became concrete (*Capital of Australia? Sydney*; *The cat sat on the ...*). One topic became easier, two stayed equal, none became more striking. One figure for each cell: too few to prove a gain. The final text was written after the readers' remarks on the same three topics.

## Round 8: twenty landmarks

Two new topics: [`softlabels`](briefs/softlabels.md), [`luckypick`](briefs/luckypick.md). One agent drew each with 2.3.0, one with 2.4.0. Two new readers saw all four, picture only, in opposite order. 23 December 2026, Claude Opus 5.6.

| Topic | 2.3.0: effort, how striking | 2.4.0: effort, how striking |
|---|---|---|
| `softlabels` | 3 and 2, 8 and 9 | 3 and 3, 7 and 8 |
| `luckypick` | 4 and 4, 5 and 4 | 3 and 3, 7 and 6 |

One topic became better, one slightly worse, where the 2.4.0 figure used one colour for two parts that join. One figure for each cell: too few to prove a gain. The bar for a new landmark: the readers of the second search ([CURATION.md](CURATION.md)) gave the hardest one, `electrons`, a clarity of 6.

## Round 9: twelve theorems that come true

One new topic, a theorem: [`momentum`](briefs/momentum.md). One agent drew it with 2.4.0, one with 2.5.0. Two new readers saw both, picture only, in opposite order. 23 December 2026, Claude Opus 5.6.

| Topic | | 2.4.0 | 2.5.0 |
|---|---|---|---|
| `momentum` | effort | 4 and 3 | 3 and 4 |
| | how striking | 6 and 6 | 7 and 7 |
| | the prediction is seen to come true | 6 and 6 | 6 and 5 |

No clear gain. Both readers said the same of both figures: nothing marks the prediction as a prediction, made before the result. Therefore step 2 now asks to name it as one. That last wording is not tested.

## Round 10: a prediction, confirmed

One new topic, a theory with a run that can confirm it: [`collisions`](briefs/collisions.md). Four agents drew it with 2.5.0, four with 2.6.0. Three new readers for each figure, picture only, in different orders: 12 readings on each side. 23 December 2026, Claude Opus 5.6.

| Mean of 12 readings | 2.5.0 | 2.6.0 |
|---|---|---|
| effort, 1 is best | 3.4 | 3.5 |
| the prediction is seen to come true, of 10 | 7.9 | 8.7 |
| how striking, of 10 | 7.8 | 7.6 |

The confirmation is seen a little better. Three of four new figures drew the wrong theory too, as the ten best teach: a flat line for the space used, under the curve that the runs follow. Of the old four, one did. Ease did not change. One new figure (effort 6, 6, 5) drew pairs as an area without saying why. One topic, so this is a sign and not a proof.

## Round 11: from theory to a real outcome

One new topic, [`twochoices`](briefs/twochoices.md): why looking at two queues is enough. Two agents drew it with 2.6.0, two with the new ten figures. Three new readers for each figure, picture only. 23 December 2026, Claude Opus 5.6.

| | 2.6.0 | 2.7.0 |
|---|---|---|
| effort, 1 is best | 3, 3, 3 and 4, 5, 4 | 2, 2, 2 and 3, 3, 3 |
| a real outcome is seen, of 10 | 8, 8, 8 and 8, 8, 8 | 7, 7, 7 and 7, 7, 7 |

All twelve readers understood the idea. The new figures are easier: one picture for each state, no second plot. But their readers could not tell whether the numbers were measured or calculated. So the method now asks to mark this in the picture; that last change was not tested. One topic and two figures on each side, so this is a sign and not a proof.

## Round 12: updates on a map

Two new topics, one figure for each side: why momentum helps and then circles ([`momentum-loop`](briefs/momentum-loop.md)), and why a few stored examples hide forgetting (after Verwimp et al. 2021, not kept as a brief). Two new readers, picture only. 23 December 2026, Claude Opus 5.6.

| | 2.8.0 | 2.9.0 |
|---|---|---|
| effort, momentum | 5, 3 | 4, 4 |
| effort, stored examples | 3, 3 | 4, 5 |
| rather the main figure | 3 of 4 | 1 of 4 |
| shows the cause more clearly | 2 of 4 | 2 of 4 |

No gain was seen. Both sides drew momentum as paths on pale level lines, also without the new figures. On the second topic neither side drew a map, both drew the data and the line, and the old side had the clearer data. So the contour figures are there because the owner wants this standard, and the step that opens them is one short paragraph for ideas about updates only. One figure for each side is too few to say more.

## Round 13: a run, its cause and its prediction

The owner had judged many figures of this repository. The questions were tried on ten of them first: five that the owner liked and five that the owner did not. Two blind readers gave the liked ones 7.3 of 10 as the main figure of a paper and the others 6.0; the liked one was higher in about 20 of 25 pairs. The question "is the cause visible" did not separate them. So the agreement is good, not perfect.

Then three new topics: [`averaging`](briefs/averaging.md), [`forgetting`](briefs/forgetting.md), [`stages`](briefs/stages.md). One agent drew each with 2.10.0, one with the draft of 3.0.0, from the same brief. Three new readers for each figure, picture only, in different orders: nine readings on each side. 23 December 2026, Claude Opus 5.6.

| Mean of 9 readings | 2.10.0 | 3.0.0 draft |
|---|---|---|
| main figure of a strong paper, of 10 | 5.2 | 8.2 |
| a prediction is tested, and could have failed, of 10 | 3.4 | 8.2 |
| the cause is visible, of 10 | 8.0 | 8.2 |
| effort, 1 is best | 2.1 | 4.2 |

The new figures were stronger and harder to read: three panels, marks without a name, widths and shades with a meaning. The method was repaired for this: two panels, each thing named where it first appears, theory marked as theory, at most three things on a surface.

## Round 14: the repaired method, on three other topics

[`sync`](briefs/sync.md), [`clipping`](briefs/clipping.md), [`balance`](briefs/balance.md), with the same questions, fixed beforehand, and new readers. Nine readings on each side.

| Mean of 9 readings | 2.10.0 | 3.0.0 |
|---|---|---|
| main figure of a strong paper, of 10 | 5.0 | 8.3 |
| a prediction is tested, and could have failed, of 10 | 3.7 | 8.4 |
| the cause is visible, of 10 | 7.1 | 8.2 |
| effort, 1 is best | 2.8 | 3.9 |

In both rounds together, each of the 18 readings of a new figure as a main figure (8 or more) is above each of the 18 readings of an old one (6 or less). [All twelve figures side by side](rounds-13-14.jpg).

Limits. The readers are models, and the questions reward a tested prediction, which is what the owner asked for. One drawing for each side and topic. The new figures still take more effort than the old ones, which explain less. After round 14 one line was added (about five labels in a panel, no two cases on top of each other); that wording is not tested.

## Rounds 15 and 16: does the picture stay in the mind?

New questions: could you draw it from memory in a week (NAPKIN), and, for new readers who saw it without any word, will it stay in your mind (MARK). One drawing a side and topic, two readers for each drawing and kind of question, all scores 0 to 10. Readers often opened their three images together, so their answers are not independent.

| Mean of 6 readings | 3.0.0 | draft of 4.0.0 |
|---|---|---|
| Round 15 (delay, imitation, superposition): NAPKIN | 8.0 | 8.0 |
| MARK, without words | 7.3 | 7.5 |
| main figure of a strong paper | 8.5 | 7.2 |
| Round 16 (imitation, superposition, oversmoothing), after a repair: NAPKIN | 8.0 | 8.7 |
| MARK, without words | 6.7 | 8.2 |
| main figure of a strong paper | 8.2 | 7.0 |

The 3.0.0 drawings of imitation and superposition are the same in both rounds, read again by new readers. Round 15 lost through clutter, so the method asks for one event, once. In round 16 the drawings used stand-ins (stepping stones, cups on a tray), which readers called a teaching sheet. The method now asks for the real object. **That last change is untested:** round 17 stopped after one of three drawings.

A first wordless reading in round 15 was thrown away, because the pictures had been cut wrongly and still showed words. The worked examples, one reader each: NAPKIN 9.1 for the seven new or kept ones against 6.8 for the five removed, effort 2.3 against 4.0, but 7.4 against 7.8 as a main figure.

## What was learned

- One idea is worth more than any other rule here. It moved the effort from about 4 to about 3, and from cluttered to clean.

- A figure that explains and does not test reads like an infographic. The same idea with a real run, the hidden quantity beside it and a line that the run could have missed reads like a paper (rounds 13 and 14).
- Six new worked examples with their simulations moved the results more than any number of published figures did in rounds 8 to 12.
- Ask a reader to explain, not to choose. Preference between two figures rewards rich pictures.
- One small real case, carried through every step, beats a general picture. The reader checks it by eye.
- One thing touched, and what follows from it, shows the cause: a point raised, a word added in front.
- An invented space (weights, losses, a simplex) must be learned before the mechanism. In 5 of 5 older figures the worst obstacle was a 3D drawing of this kind, or overlap in one.
- A fast tool makes an agent stop early. An explanation in the caption does not count.
- A mark that is named late, or only once at the end, was the worst obstacle in most figures of round 7.
- Examples pull every figure towards them.
- When two parts join into one thing, each keeps its own colour, so that the reader sees where each came from (round 8).
- A figure that wins against others can still be hard. Test ease by itself, with a limit fixed beforehand (round 11).
