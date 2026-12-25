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

Score intuition and visuals out of 20 each, narrative and mathematics out of 15 each,
scrolling and examples out of 10 each, implementation and limitations out of 5 each.
Require a three-reviewer median of 88 overall (90 for receptive fields) and respectively 16, 16, 12 and 8 for intuition, visuals, math and
scrolling. Keep missing evidence unscored. Independently require correctness, fast scroll,
beginner comprehension, visual necessity, motivation, mathematical reconstruction,
transfer, implementation, failure analysis, layout and controls, offline use and curriculum
preservation. Record failed cases and retest after edits.
