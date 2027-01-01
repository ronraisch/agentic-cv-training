# Curriculum and scheduling

[Training index](../TRAINING_INDEX.md) · [Start here](../training/START_HERE.md)

Use this page to schedule the work, see what a trainee should bring to a meeting, and plan time for feedback.

## Trainee time budget

Use the [exercise index](../training/EXERCISE_INDEX.md#assignments-in-order) for the complete assignment order and its [time budget](../training/EXERCISE_INDEX.md#time-budget) for scheduling. Count study, viewing, corrections and active work once each. Schedule around readiness and record unattended compute separately.

### What needs its own time slot?

The [cloud project](../../labs/research/04-clouds.md) has seven hours for the proposal and one for revisions. For the first trainee, provisionally allow another **4–8 active hours** to run a prepared baseline, evaluate it and present the results. That would bring the working estimate to **330–380 active hours**. Revisit it after the first run. Track unattended training separately.

The 74 hours set aside for video, queued labeling and handover include corrections. Protect the sampling comparison, independent label audit, restart test and peer replay before adding another architecture survey.

## Mentor availability

Schedule the [two mentor conversations for each part](READING_AND_SESSIONS.md#two-conversations-for-each-part) around trainee readiness. Reserve four hours separately for mentor preparation. Use the [lab readiness prompts](READING_AND_SESSIONS.md#first-pass-readiness-by-lab) and [mentor conversation topics in each syllabus](../TRAINING_INDEX.md).

Eight 45-minute conversations and the two [handover windows](../../labs/research/06-handover.md) take 7 hours 20 minutes together. Decide where the skills demonstration and project reviews fit. Reserve extra attendance if they need more than the remaining 40 minutes.

Help the trainee get access to their [Stage 0 workspace](../../labs/research/00-installations.md). Start mentor questions and code review with [Stage 1 · Development](../syllabi/development.md).

## Development questions for researchers

- You have a local commit. Can your teammate check it out from GitLab yet? Only after you push it. A merge request lets them review it before merging.
- The GPU shows high memory use but low utilization. Is training progressing? Check the step counter over time. Weights can occupy memory while a worker waits.
- What does the [FastAPI example](../../readings/research-api.html) do with a threshold of 1.4? Input validation rejects it before the counting function runs.

Keep Git and Linux at the level of the [development syllabus](../syllabi/development.md). Skip Git internals and shell scripting questions.

## Completion and fallback

Record concept understanding and practical verification separately. If access is blocked, record
the missing prerequisite and its owner. Use the 16-hour contingency for access and remediation.
If it runs out, agree on a smaller dataset or a prepared component with the mentor while keeping
the core learning goals.
