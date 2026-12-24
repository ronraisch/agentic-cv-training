# What readers could reconstruct at scrolling speed

The first review of commit `190390a` passed 22 of 41 readings. Fresh readers passed all 19 revisions. These were independent AI reviewers, one per reading per round. No human reading speed or comprehension was measured.

Four reviewers with empty conversation histories received separate groups of screenshots. Each screenshot showed only the title, headings and graphics at their initial settings. We excluded captions, paragraphs, separate equations, tables, code, answers and navigation. Reviewers could see labels inside diagrams. They knew the step to look for but received no answer key. We discarded an earlier run on a superseded checkout.

Each reader got one pass. One point each required stating the opening problem, tracing the mechanism in order, predicting a changed input and explaining the assigned graphic. A pass required all four. Two new reviewers received the revised screenshots without previous feedback. After small label and drawing refinements, a third fresh reviewer passed all six affected pages again. The table summarizes their explanations for revised pages and the original explanations for first-pass successes. The scores cover the selected example on each page. They do not certify every section.

| Reading and selected step | First / 4 | Retest / 4 | What the reader reconstructed |
|---|---:|---:|---|
| [Working directories](../reading/development-foundations.md) | 4 | — | The editor and shell append the same filename to different folders. Starting in /tmp explains the missing file. |
| [Box endpoints](../reading/good-code.md) | 4 | — | The endpoint convention determines whether the last row and column count. Excluding both leaves two of six pixels. |
| [Timing decorators](../reading/python-tools.md) | 4 | — | Moving the timer inside the cache makes the repeated A disappear from the timings. The dash marks a hit. |
| [Array normalization](../reading/arrays-data.md) | 3 | 4 | The reader could center each column but could not reconstruct scaling. The new spread column shows why B goes from ±10 to ±1 and a constant column needs a zero check. |
| [Filtering](../reading/cv-filtering.md) | 4 | — | Three overlapping averages share the bright pixel. Lowering it from 9 to 6 lowers all three means from 3 to 2. |
| [Registration](../reading/cv-geometry.md) | 1 | 4 | The warning alone gave no way to test a correspondence. The red path visits window 2 instead of 1 and returns exactly. Tightening the tolerance still accepts the wrong pair. |
| [Optical flow](../reading/cv-matching-motion.md) | 3 | 4 | The intersection lacked its input equations. A and C constrain u to 0.5. Removing B loses the only constraint on vertical motion. |
| [Regression units](../reading/ml-foundations.md) | 4 | — | Ten more square metres at 20 thousand shekels each raise the fitted price from 1.6 to 1.8 million. |
| [Validation leakage](../reading/ml-bias-validation.md) | 4 | — | Holding out all of camera C keeps its background out of training. Mixing clips lets the background cross the split. |
| [Duplicate detections](../reading/ml-metrics.md) | 4 | — | Only one box can claim the truck. Raising the overlap cutoff from .50 to .75 moves credit from the .90 prediction to the .80 prediction. |
| [Neighbour vote](../reading/ml-generative-neighbors.md) | 4 | — | At 6.4 m the nearest truck wins alone. The next two neighbours are cars and flip the three-way vote. |
| [Boosting](../reading/ml-trees-ensembles.md) | 4 | — | Moving the split from .35 to .65 changes the missed example from .6 to .4. The enlarged weight follows the error. |
| [Clustering](../reading/ml-unsupervised.md) | 4 | — | Moving the centres shifts the boundary past crop 3 and changes its assignment even though the crop never moved. |
| [Optimizer step](../reading/dl-training.md) | 3 | 4 | The old trace stopped at the gradient. Subtracting 0.1 × 4 takes the weight from 3 to 2.6 and the half squared loss from 2 to .72. A rate of zero changes neither. |
| [Receptive field](../reading/dl-cnns.md) | 4 | — | Three overlapping windows cover pixels 0 through 6. Removing the last loses two pixels of coverage. |
| [Pooling](../reading/dl-feature-maps.md) | 4 | — | Reversing a row swaps the two local means but leaves the global average at 3.5. Location has disappeared. |
| [Video sampling](../reading/dl-sequences.md) | 1 | 4 | The door illustration explained order alone. The new clock misses the barrier at 2.00 and 2.50 seconds. Shifting by .25 seconds catches it at 2.25. |
| [Transformer masking](../reading/dl-attention.md) | 3 | 4 | The original weights gave no masked comparison. Removing “flooded” raises “river” from .576 to .670. Zeroing after softmax leaves only .860 total weight. |
| [Patch tokens](../reading/dl-vit.md) | 4 | — | Halving patch width quadruples the token count from 196 to 784. The pair count increases sixteenfold. |
| [Linear probe](../reading/dl-classification-head.md) | 1 | 4 | A class-score plot left the training setup unclear. Freezing each encoder and refitting the head gives 6 versus 9 correct on the same ten scenes. That small test cannot guarantee generalization. |
| [DETR slots](../reading/dl-detection-head.md) | 4 | — | Two of four illustrated queries predict no object. For 90 cars, moving from 64 to 128 slots lifts the ideal recall ceiling from 71% to 100%. |
| [Mask queries](../reading/dl-segmentation-head.md) | 3 | 4 | The architecture drawing omitted a numerical prediction. A single vector gives probabilities .88 and .27 on adjacent pixels. A threshold of .9 rejects both. |
| [Query capacity](../reading/dl-intuition.md) | 3 | 4 | The anchor figure did not show the slot limit. Among 140 objects, twenty additional queries cut unavoidable misses from 40 to 20. |
| [Detection assignment](../reading/dl-detection.md) | 3 | 4 | Suppression was clear but training credit was missing. A to car 2 and B to car 1 costs 4 versus a greedy 9. C learns no object. |
| [Representation collapse](../reading/dl-self-supervision.md) | 3 | 4 | The teacher diagram omitted the failure. The plane and its crop can still agree perfectly when the empty runway moves to a distinct vector. Matching the pair alone cannot tell the difference. |
| [GAN training](../reading/dl-generative.md) | 3 | 4 | The feedback had no visible destination. The judge lowers the same fake from .7 to .2. The generator produces a different image scoring .6, which the judge sees next. |
| [Stereo depth](../reading/dl-3d.md) | 4 | — | Dividing by disparity turns a drop from 10 px to 9 px into a rise from 10 m to about 11.1 m. Equal errors in pixels have unequal depth effects. |
| [Visual evidence](../reading/dl-vision-language.md) | 4 | — | Raising the competing empty-scene score cuts the car’s share from about 95% to 50%. Winning among prompts alone cannot establish presence. |
| [Retrieval ranking](../reading/dl-retrieval.md) | 4 | — | Moving the first useful result to second halves reciprocal rank even if four relevant crops appear instead of one. |
| [Deployment latency](../reading/dl-deployment.md) | 4 | — | Halving a 10 ms model saves only 5 ms of a 100 ms request. The batch that takes 59 ms including wait misses the 50 ms budget. |
| [Service retries](../reading/development-interfaces.md) | 3 | 4 | The original image showed coordinates alone. The new timeline shows the crash after commit. Reusing J finds one saved result and allows acknowledgment without a duplicate. |
| [C++ ownership](../reading/development-cpp.md) | 4 | — | The queued read outlives borrowed storage. Transferring ownership to the task keeps the pixels alive until after the read. |
| [Label selection](../reading/ml-advanced-learning.md) | 4 | — | Picking the three closest scores to .5 buys three examples from A. Limiting each source to one buys A1, B1 and C1. |
| [MCMC sampling](../reading/ml-probabilistic-survey.md) | 1 | 4 | Probability bars did not show a chain. A draw of .60 rejects and repeats A. Changing the second draw from .10 to .30 would miss B entirely. |
| [Join cardinality](../lessons/01-development.md) | 3 | 4 | The table was unavailable in this test. The new grid shows two labels paired with P and Q. Adding R produces six pairs instead of four. |
| [Crop coordinates](../lessons/02-classical-cv.md) | 3 | 4 | The corner lacked scale and offset. Undo ten pixels of padding, halve the coordinates and add the origin. Eight input pixels move the result four pixels. |
| [Plate evaluation](../lessons/03-metrics-ml.md) | 3 | 4 | The heading omitted the individual errors. One repaired substitution and four new deletions leave exact matches at 3/4 while edits rise from 1 to 4. |
| [Gradient accumulation](../lessons/04-torch.md) | 3 | 4 | The missing comparison now shows why two identical passes store −16. Clearing between passes leaves −8. |
| [Cloud gating](../lessons/05-clouds.md) | 3 | 4 | The cloud image hid the cost. Masking all tiles costs 600 ms. Skipping ten costs 200 ms extra, while skipping 25 saves 400 ms. |
| [Video timeline](../lessons/06-video.md) | 4 | — | Integer-second samples miss a brief event. Moving the samples by half a second catches the event near 4.5 seconds. |
| [Embedding ranking](../lessons/07-open-models.md) | 4 | — | Keeping the candidates fixed and switching from the full frame to the crop reverses the .8 versus .6 ranking. |
