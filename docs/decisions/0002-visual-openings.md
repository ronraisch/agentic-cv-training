# Start a chapter with a decision the reader can make

In the [Transformer chapter](../reading/dl-attention.md), the reader has to choose a French verb. The two candidate nouns sit next to the sentence, and the reader can check the answer before learning the matrix notation. Changing the nouns from singular to plural gives the reader a second chance to use the idea.

## What guided the design

- [Schraw and Dennison, The Effect of Reader Purpose on Interest and Recall (1994)](https://doi.org/10.1080/10862969409547834) found that readers rated details relevant to their assigned perspective more interesting and recalled them better. Their experiments used a story. Here we try the idea with a real decision, such as choosing which camera alerts to review.
- [Richter, Scheiter and Eitel, Signaling text-picture relations in multimedia learning (2016)](https://doi.org/10.1016/j.edurev.2015.12.003) found a modest comprehension and transfer advantage for cues connecting words with pictures. Label the quantities beside the marks. Give readers a second cue such as shape, position or text when colour matters.
- [St Hilaire, Chan and Ahn, Guessing as a learning intervention (2024)](https://doi.org/10.3758/s13423-023-02353-8) found the benefit of advance questions concentrated on the material asked about. Ask about the central idea, explain the answer and keep later exercises that check other parts of the topic.

## How to tell if it works here

Ask a new trainee to explain what the opening picture asks them to notice. After the lesson, give them a changed example without the picture. For the [CNN chapter](../reading/dl-cnns.md), change the first stride to two. Record whether the trainee can explain the new spacing. Ask separately whether the opening made them want to continue. Enjoyment and transfer are different outcomes. These designs have not yet been evaluated with trainees.

## Carry the example through the hard part

The first picture makes a promise. In the [attention chapter](../reading/dl-attention.md), the next picture changes the noun that controls the verb. A separate numerical example lets the reader multiply one query by three keys, try the calculation in Python and then recognize the same operation in the matrix formula. Label illustrative numbers as such. A sketch of a language dependency is not a measurement from a trained model.

Four articles informed the revision.

- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) builds from individual vectors to matrices. Delay a compact equation until the reader has met its parts.
- [AdaBoost Classifier Explained](https://towardsdatascience.com/adaboost-classifier-explained-a-visual-guide-with-code-examples-fc0f25326d7b/) keeps examples recognizable across rounds. In [our version](../reading/ml-trees-ensembles.md), find the same truck before and after reweighting and check the illustrated weights in code.
- [Sudoku extraction](https://towardsdatascience.com/classical-computer-vision-and-perspective-transformation-for-sudoku-extraction/) makes intermediate images inspectable. For [plate rectification](../lessons/02-classical-cv.md), check what survived cropping before blaming the line detector. We consulted a repost of this walkthrough.
- [YOLO intuitively and exhaustively explained](https://towardsdatascience.com/yolo-intuitively-and-exhaustively-explained-83143925c7a9/) introduces the task before the machinery. Only its introduction and indexed excerpts were available for this review. In [our detection example](../reading/dl-detection.md), readers first locate missing trucks and then decode one cell.

Keep the teaching assets local. Check the numbers by running the example, render the diagram at reading size and have a reader predict what changes when one input changes. Keep the explanation in the visible body. Reserve expandable sections for navigation and answer checks.

## Can an expert follow the chapter at scrolling speed?

Open a local chapter and select **Skim**. This hides the prose, captions, code,
equations, navigation and answers. Select **Read in full** or press Escape to
restore the article. Selecting an unlinked diagram or heading restores the
surrounding explanation. In Markdown, scan just headings and figures.

Ask a colleague who already knows the topic to scroll once at their normal
scanning speed. Before they start, choose a specific step to find. Award one
point for each of the following without allowing a second pass through the prose.

- Can they state the problem shown at the opening?
- Can they describe the mechanism in the right order?
- Can they predict what changes in a worked example when one input changes?
- Can they locate the chosen step and explain the graphic there?

Aim for **4 out of 4**. Record the first heading or figure that caused a wrong
answer and revise it. For the Transformer, try asking where the model decides
who gets a vote. Can the reader distinguish masking a score from zeroing a
weight? Can they explain why the same attention map gave 3.6 and 1.5?

The reading checker measures a separate prerequisite. Every main section needs
a visible illustration or a compact comparison with labelled rows and columns.
A figure count cannot tell us whether a reader understood the explanation.
