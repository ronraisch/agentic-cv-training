# Course CI

Run the same documentation checks as GitHub from the repository root with Python 3.11 or later.

```bash
python3 tools/check_course_links.py
python3 tools/check_reading.py
python3 tools/render_reading_markdown.py --check
python3 tools/check_course_requirements.py
```

[The course requirements manifest](course-requirements.toml) records the required assignments,
syllabi and mentor conversations. Each step points to the page or section that explains what
to do. The routes name the section where a trainee should find those links in order. The
prerequisites protect the manual Python sign-off before OMP model setup and skills practice,
the manual SAM2 deployment before the first GitLab pipeline, and RabbitMQ/SAM3 before handover.
Each prerequisite is linked from the instructions where the trainee needs it.

Keep step IDs when moving pages. Update incoming links, the manifest and, where applicable, the
[reading renderer](../tools/render_reading_markdown.py). The manifest accepts Markdown heading
fragments and named anchors in headings. Use named anchors for sections whose titles should be
free to change. Run the renderer after a move to update Previous and Next links. The checks
read Markdown structure and links. Review any change in the meaning of the instructions in the PR.

On a pull request, the `docs` job summary shows changes in observed order, prerequisites, and
sign-offs. To preview that summary locally, check out the comparison revision with
`git worktree add --detach /tmp/course-ci-base origin/main` and run
`python3 tools/check_course_requirements.py --baseline /tmp/course-ci-base`.

[CODEOWNERS](CODEOWNERS) identifies the maintainer for the manifest and its validation. To make
their approval a merge requirement, enable **Require review from Code Owners** for `main` in
GitHub branch protection or its branch ruleset.

The `core` job runs the locked [public setup and baseline smoke](../docs/reference/BASELINE.md#run-the-offline-smoke-exercise)
and the [starter preflight](../docs/setup/PREFLIGHT.md#starter-checks) from a clean checkout.
The documentation checks cover public paths for OpenShift, OMP and team assets. Record actual
execution using the [internal handoff preflight](../docs/setup/PREFLIGHT.md#internal-handoff-records)
and keep the sanitized evidence on the approved internal runner.

The [external-link workflow](workflows/course-external-links.yml) reports HTTP results weekly
and can be run manually from the default branch. The report treats an unavailable link as
something to investigate. The pull-request checks work offline.
