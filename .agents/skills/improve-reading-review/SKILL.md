---
name: improve-reading-review
description: Diagnose misranked training articles, test rubric revisions against blind controls and held-out readings, and find stronger replacements.
---

First check the [shared reviewer registry](../../../docs/decisions/reading-reviewers.md). Register new configurations before testing. Only qualification trials may use pending reviewers. Use the approved `terra-qual` configuration (low effort, `--transfer`) for current reading panels. For new qualifications, try local models first, then economical hosted models. Record the actual reviewer ID for every response outside the blind prompt.

Start with the guided three-reading conversation below.

Run from the repository root. Use [review-readings](../review-readings/SKILL.md) for source decisions. Keep the prompt in the [editorial guide](../../../docs/decisions/illustrated-reading.md). Generate assignments with [reading_panel.py](../../../tools/reading_panel.py) for every revision.

1. Write down the trainee decision, surprising result and human explanation. Compare the original and local render side by side. File broken figures, links and offline dependencies as conversion work. Only an upstream teaching problem justifies changing the rubric or replacing a source.
2. Freeze the baseline. Save the revision, rendered inputs, section boundaries, goals, generated prompts, reviewer settings and raw responses per run. Group [calibration records](../../../readings/source-reviews.json) by source and goal. Keep repeated assessments together. Reserve unseen positives, weak explanations, useful technical tutorials and mismatches for confirmation. Have a human rank them before revealing scores. Keep the motivating example in development only.
3. Change one general criterion at a time. State what would disprove the change and set a run budget. Repeat with fresh independent panels, identical inputs and randomized order. Hide prior results, targets and other reviews. Follow the calibration and evidence requirements in [review-readings](../review-readings/SKILL.md). Keep incomplete runs separate. Never use a single exploratory review as a selection decision.
4. Validate each panel with the shared scorer. Compare paired median rankings against the human order using average ranks for ties. Report sample size, exclusions, signed shifts, gate changes and consequential reversals. A constant shift can preserve ordering while changing eligibility. Inspect disagreement evidence. If controls fail or held-out ordering worsens, retain the baseline, log the failure and isolate the next hypothesis. Retire exposed holdouts. Stop when controls and predeclared criteria pass or the budget runs out.
5. For each confirmed gap, search by the decision and a concrete failure case. Pin alternatives, check rights and compare them blind against the incumbent on the same goal. Use the verified rubric and normal three-reviewer process. If none qualify, record the gap in [MISSING](../../../readings/MISSING.md). After conversion, verify offline images, examples and navigation in both editions and run repository checks. Preserve prior evidence.

## Check a reviewer before using its scores

For a batch require one keyed response per article, echoing the source. Match both the ID and cited example to the input before scoring. Never repair an omitted review by shifting rows. Use the [qualification criteria](../../../docs/decisions/reading-reviewers.md#register-and-qualify) and [comparison tool](../../../tools/compare_reading_runs.py) for the two independent runs, fixed reference and separate controls. Treat a failed reviewer as an evidence assistant only. Luna can find examples for a person to check. Do not let it eliminate candidates or determine the reading order.

## Audit the reference and test shortlists

Before comparing scores, run [the extract check](../../../tools/check_review_extract.py) on each local article and its text export with `--captured-images` set to the number of original image elements represented, not the number of sheets. Inspect each flag, especially multi-article pages, SVG diagrams and controls. Record the exact goal and scope separately from the original publication score. If a packet is incomplete, quarantine it across all runs, preserve the first results and repeat on corrected inputs. Repeat the reference reviewer blind and inspect consequential disagreements against source examples before assigning a ground truth.

For a low-cost shortlist trial, give Luna one decision and a candidate pool. Ask for three ranked sources with direct evidence and a separate list of apparent mismatches. Preserve the entire pool. Have Sol independently review all candidates in validation pools, including proposed exclusions. Compare top-three overlap, whether the strongest source survives and which useful background readings are lost. Keep uncertain and borderline choices visible. Until several topics have human-confirmed results, apply no automatic veto.

## Guide a human through three readings

Before changing the prompt, offer exactly three clickable local readings with their originals and one concrete learning goal each. Choose different topics and formats. Pick one disputed or near-cutoff score, one unusually high score and one case where a strong technical example might be mistaken for a recipe. Use component spread, previous reversals and missing visual evidence to prioritize uncertainty. Rotate previously seen items out. Keep scores and hypotheses hidden until the user answers.

Ask the reader to skim the figures first, then read the article. Can they state the problem, explain what the pictures teach and apply the decision to a fresh example? Ask for a relative ranking, keep or replace, and one reason per article. Wait for their answers. Reveal the scores and ask which are justified. Record disagreement and distinguish conversion problems from teaching problems. These examples now belong to development.

Repeat the blind review and prompt experiment above. Once a revision qualifies, freeze it and re-review every assigned reading in the [current index](../../../readings/README.md) with registered, approved reviewers. Track every entry including blocked pages, exceptions and unchanged results. Compare old and new decisions and investigate reversals before publishing. Keep the previous edition until verification succeeds. Search for alternatives for requested topics and newly confirmed gaps, test them against incumbents and repeat the three-reading conversation on fresh examples.
