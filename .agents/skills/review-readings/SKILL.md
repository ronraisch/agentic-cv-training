---
name: review-readings
description: Select and score prospective trainee readings with three independent blind reviewers, visual inspection, topic fit and offline verification.
---

# Review a reading

First check the [shared reviewer registry](../../../docs/decisions/reading-reviewers.md). Register new configurations before testing. Only qualification trials may use pending reviewers. Use the approved `terra-qual` configuration (low effort, `--transfer`) for current reading panels. For new qualifications, try local models first, then economical hosted models. Record the actual reviewer ID for every response outside the blind prompt.

Use the same pinned article, section limits and trainee goal for all three reviewers.
Run these commands from the repository root.

1. Generate three independent assignments with `python tools/reading_panel.py prepare /tmp/panel --transfer --source URL --section "Exact section boundaries" --goal "What a trainee should be able to explain"`. Use a fresh folder for each candidate. Give each of three fresh agents only its own prompt and access to the source. Start with empty context. Keep prior scores, the syllabus, other reviewers and this coordinator guide out of their context. If agents are unavailable, distribute the prompts to three independent people.
2. Before scoring candidates, test the panel blind on held-out examples from [the source review records](../../../readings/source-reviews.json). Mix a strong illustrated explanation with a concrete text-heavy tutorial and a topic mismatch. Check that the panel can explain the key visual decision, keeps a text-only walkthrough below the visual gate and rejects the mismatch. Compare rankings across the sample. The lane walkthrough is an optional diagnostic with no required score. If calibration fails, preserve the results, diagnose the general criterion and repeat with fresh reviewers. Never change individual scores to reach a target.
3. Reviewers inspect the rendered source. Each writes a headings-and-visuals teach-back before reading the text. A blocked source remains unscored. Collect the three independent JSON responses as A.json, B.json and C.json in the candidate folder.
4. Run `python tools/reading_panel.py score /tmp/panel`. Add `--advanced` for receptive fields and the architecture lesson. The shared evaluator enforces the [selection rules](../../../docs/decisions/illustrated-reading.md#selection-after-all-reviews-arrive). Keep the original evidence and failures. A passing teaching score still requires suitable redistribution terms, an offline copy, working interactions, verified prerequisites and the offline checks. A course exercise cannot raise the upstream score.
5. Record the exact scope, source and results using the schema in [source-reviews.json](../../../readings/source-reviews.json). For a proposed addition, keep the source and evidence outside the trainee sequence until accepted. Run `python tools/check_source_reviews.py` after integration.
