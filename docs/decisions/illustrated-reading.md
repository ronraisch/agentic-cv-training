# How to review an illustrated article

Start with a decision the reader can get wrong. Before drafting, trace what the previous
lesson actually teaches, pick a misconception and work through a counterexample. Choose
one input small enough to carry from the first picture through the code and back to the
engineering decision. Give numbers units, shapes and a coordinate convention. State
which numbers are invented for teaching and which came from measurement.

## Four moves worth borrowing

* [Alammar](https://jalammar.github.io/illustrated-transformer/) opens a block and keeps
  the two token columns aligned. Show a single destination first. When the matrix
  appears, point to the row the reader has already computed.
* [Baladram](https://towardsdatascience.com/adaboost-classifier-explained-a-visual-guide-with-code-examples-fc0f25326d7b/)
  spends extra time on the first stump. Start round two with exactly the state left
  by round one. Explain which example now changes the decision.
* [Trautweiler](https://towardsdatascience.com/classical-computer-vision-and-perspective-transformation-for-sudoku-extraction/)
  numbers the corners on the photograph. A skewed grid exposes the ordering mistake.
  Let the reader see a failure before explaining the angle construction.
* [Warfield](https://towardsdatascience.com/yolo-intuitively-and-exhaustively-explained-83143925c7a9/)
  separates responsibility, class and box errors. For a new objective mark the samples
  that contribute, compute each penalty, then reconstruct the sum.

This review sampled the rendered articles. Registration blocked full visual inspection
of the AdaBoost and YOLO examples. Their notes draw on accessible text and the brief. A separately indexed AdaBoost illustration also showed how row highlights connect five mistakes to the weighted error.

## What survives a fast scroll?

For a stricter check, give a fresh reviewer only the headings and graphics. See the [blind review and retest](scroll-review.md) for the four questions and a teach-back for every reading.

Hide body paragraphs. Ask another reader to name the problem, trace the input,
reconstruct the calculation and point to a failure. Rewrite labels where they hesitate.
Add a static default for every experiment. Change a single input, predict the direction
of change, then compare the result against an independent calculation. Check narrow and
wide screens, keyboard use, reduced motion, local files without a network, and math in
both editions. Record actual evidence separately from editorial opinion.

## Blind review protocol

Give three fresh reviewers the same version, section boundaries and learning goal. Withhold the acceptance cutoffs, reference identities, expected ranges, earlier scores, and each other’s reports. Mix a strong benchmark with text-heavy and off-topic candidates. Each reviewer first records what the headings and pictures alone teach. Then they read the whole assigned section and test its controls. Evaluate the upstream article separately from any course exercise. Never attach a course-page score to a source link.

### Reviewer instructions

Assess the supplied source alone, within its assigned boundaries. Ignore branding, age, downstream course material and author reputation. Inspect actual images and use relevant controls. Record a heading-and-graphics-only teach-back before reading paragraphs. Missing evidence must be reported. Separate teaching quality from topic fit. Judge the source for what it teaches well, then report independently whether it teaches the requested objective at the right level.
Give integer points in the following order. Award full marks when the stated objective is met. A single shortcoming should cost points where it belongs. For instance, weak imagery is a visual deduction. The headings can still map a useful sequence of decisions. Do not penalize one limitation in several unrelated categories.

1. Intuition /20. 19–20 for contrasting concrete outcomes that explain design decisions. 16–18 for motivated hands-on instruction that connects choices with consequences. At most 12 for procedures with little explanation of why.
2. Visual teaching /20. 19–20 for comparable successive states or a simulator exposing cause and effect. 16–18 for diagrams that explain the core mechanism but skip some steps. 10–15 for partial conceptual illustrations. 5–9 for screenshots or structured input/output comparisons showing a result without explaining the mechanism. 0–4 for plain prose, commands, unrelated pictures or UI directions alone.
3. Narrative /15. Full for an evolving example that makes each next step necessary. 12–14 for a connected progression from first working result through variations. At most 9 for disconnected lists.
4. Rigor /15. Full for technically sound, checkable explanations within scope. 13–14 for minor omissions that leave the example reproducible. Lower for misleading claims or missing required steps.
5. Fast scroll /10. 10 if headings and graphics reconstruct the causal sequence. 8–9 if most decisions are visible. 6–7 if descriptive headings map the practical steps but the reader must read code or prose for the mechanism. 0–5 if difficult to navigate by headings.
6. Worked examples /10. 9–10 for executable inputs through observable outcomes and variations, 6–8 for a single worked case, at most 5 for instructions with no visible result.
7. Application /5. Full when the reader can use the steps on a new input or reproduce a working result.
8. Limits /5. Full for explicit failures or grounded limitations, 3–4 for specific caveats, 0–2 if mostly absent.

### Transfer pilot

Use these replacements only for experiments with `prepare --transfer`. See the [review improvement workflow](../../.agents/skills/improve-reading-review/SKILL.md).

3. Narrative /15. If setup and API listings repeatedly interrupt the reasoning and readers must piece the decision together across code blocks, cap at 10. Cite the interruption separately from any transfer problem. Full for an evolving example that makes each next step necessary. 12–14 for a connected progression from first working result through variations. At most 9 for disconnected lists.
7. Application /5. Name a new input and explain how a trainee would make the decision in a different project. Give 5 for a portable rule with checkable consequences, 3–4 if adaptation requires filling a small gap, 1–2 if the reader must reverse engineer framework calls or replace an unexplained specialist stack, 0 if only copying the recipe is possible. Cite the dependency and what it obscures. Age, code volume and niche tools alone carry no penalty. Ignore online links and offline packaging during scoring.

### Research pilot

Test transfer to an unfamiliar research decision. Ignore API names and benchmark labels for a moment. State the mechanism, predict what changes when an assumption breaks, and identify what observation would distinguish two explanations. Cite what the source actually teaches for each step. Keep your own inferences separate. For a research goal, set fit false if a newcomer could only run the recipe, reproduce an effect or report a metric without using the result to diagnose the stated problem. Keep a good reference eligible for a reference goal. Do not deduct again for topic mismatch or for using a named library.

### Evidence pilot

Before assigning points, trace one concrete input through a choice to an observed result. Name the figure or table that supports it and one missing step. Match each component to the closest stated anchor before summing. Score what the article teaches independently of the requested topic. A mismatch changes fit only. Give a reason tied to the assigned decision for the fit verdict. Ignore how earlier articles scored.

### Selection after all reviews arrive

Require medians of at least 16 intuition, 16 visual, 12 rigor, 8 skim and an overall median of 88. Independently require direct relevance to the assigned learning goal and an offline path. Do not adjust scores to obtain a pass or rejection.

Use the median of the three totals, not the sum of component medians. Receptive fields and the architecture lesson still require 90. Require at least two reviewers to confirm topic fit. A correct explanation of an adjacent task cannot fill a gap. Record independent evidence, even on a failed candidate. Reviewers must never see validation targets. A failed calibration calls for a new blind panel and a documented change in the general instructions. Preserve the earlier result. Never add points to force agreement.

For the blind pass give reviewers only the text between the two subheadings above. Apply the gates afterwards. [Source review records](../../readings/source-reviews.json) identify the reviewed section and the score of each reviewer. Earlier reviews remain historical unless a new panel has inspected the same source.
