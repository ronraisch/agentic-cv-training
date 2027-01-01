# Reading reviewer registry

Check this shared register before assigning a review. A slot such as A identifies a response within one panel. It cannot tell you which reviewer produced it.

## Approved reviewers

**Use `terra-qual` for reading reviews.** Nir approved this configuration on 1 January 2027 for screening, comparing alternatives and scoring sources in independent blind panels. The approval applies across workstations. Use three fresh sessions and the [selection rules](illustrated-reading.md#selection-after-all-reviews-arrive) for a decision. Human editors still choose the syllabus.

On 16 shared cases, repeat Spearman was 0.971. The two runs correlated 0.864 and 0.891 with the first Sol comparison and 0.882 and 0.903 with the second. All four runs agreed on topic fit. We excluded the incomplete PyTorch index capture and kept controls separate. Individual threshold decisions varied, so retain panel medians and review disagreements. The lane example is a diagnostic only. See the [control history](#1-january-2027-control-replication).

## Registered configurations

| ID | Provider and model | Configuration | Evidence and scope |
|---|---|---|---|
| luna-evidence | Codex gpt-6-luna | Low effort, evidence prompt, keyed text and figure sheets | Failed qualification. Evidence collection only. |
| luna-qual | Codex gpt-6-luna | Low effort, transfer rubric, extracted text and figure sheets, keyed responses | Failed qualification. Evidence collection only. |
| luna-pilot | Codex gpt-6-luna | Low effort, article text and figure sheets | Registered for exploratory comparison only |
| terra-qual | Codex gpt-6.1-terra | Low effort, transfer rubric, same keyed extracts as luna-qual | Approved for reading reviews. Use the transfer rubric with low effort and matching text and figure inputs. |
| terra-pilot | Codex gpt-6.1-terra | Default agent settings, source text and selected figures | Single trial, exploratory only |
| sol-pilot | Codex gpt-6.2-sol | Default agent settings, source text and selected figures | Single comparison, provisional comparator |
| glimmer-mlx-15 | Local mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit | Revision 1ede117ae1ba2dc0b9fa8bc840bf5bd809d6b607, MLX VLM 0.8.6, greedy decoding, article text and figure sheets | Registered for qualification only |

## Register and qualify

Prefer a capable local model first. Then try economical hosted models from Codex or Claude, escalating difficult cases to a stronger reviewer or a human. Respect data access rules. Never send private inputs to an unapproved service.

1. Before the first trial add an ID, provider, exact model revision where available, quantization, runtime, decoding settings, input preparation and intended scope. Record unknowns explicitly. Before revealing results, freeze the rubric revision, independent reference, acceptance criteria and test set. A reviewer cannot certify itself.
2. Use the [blind workflow](../../.agents/skills/review-readings/SKILL.md) on calibration controls and a separate diverse sample including strong, weak, near-cutoff and off-topic cases. Use identical evidence for the candidate and reference. Repeat the candidate in fresh contexts with shuffled order and no prior scores. A changed prompt is a different condition, never a repeat.
3. As a starting policy use at least eight paired cases and two runs. Require Spearman rank correlation of at least 0.90 between repeats and 0.85 against the reference in each run, using average ranks for ties. Report signed bias, topic-fit disagreements and threshold reversals. Inspect every consequential disagreement with a human. Missing controls, constant ranks, unresolved reversals or failed calibration block approval. These are proposed operating thresholds, not historical results.
4. Promote only after recording the run evidence, reference ID, reviewer configuration, rubric, approval date, scope and human sign-off here. Approval travels with the tested configuration across machines. On another host check the pinned model and run a known visual example. Requalify after material changes to model, prompt, runtime behavior or visual inputs. Pause approval on drift and repeat a blind sample after each corpus-wide run.

## Comparing setups without changing the shared prompt

Use the same [rubric](illustrated-reading.md), source revision, goal and evidence bundle on both setups. Record model revision, reasoning effort, runtime and how the figures were presented. Compare the hashes before interpreting a score difference. A missing figure or missing section is an input failure. Correct it before rerunning.

For a disputed control, preserve its original target and result. Have both setups review the same complete evidence blind. Compare individual components and verify specific claims against the article with a human. Test any proposed global change on fresh examples across both setups before adoption. No single article has a required reviewer score. Keep controls separate from the ranking sample and investigate large shifts against the source.

## Audit trail

For every new response, save a coordinator-only mapping alongside the raw JSON. Record run ID, article revision, section, goal, prompt digest, panel slot, registry ID, actual settings, input hashes, date and response path. Retain failed attempts and blocked inputs. Never expose this mapping to blind reviewers. For human reviewers use agreed identifiers. Keep old unknown identities unknown.

### 1 January 2027 control replication

Three fresh `terra-qual` sessions used the transfer rubric at low effort with the same seven hashed text and image inputs. The lane walkthrough scored 89, 92 and 90. The median was 90, compared with 93 in the earlier trial and 96 in both Sol runs. The previous workflow required 98 on this article. The [historical records](../../readings/source-reviews.json) show 99 from each of A, B and C without the reviewer identities. Nir retired that article-specific threshold when approving Terra. The FastAPI tutorial had a visual median of 7. All three rejected the mismatched goal. The panel identified the processing sequence but raised concerns about missing-line handling. The historical scores are unchanged. The [new comparisons](reading-candidates.md#fourth-export) remain unscored.
