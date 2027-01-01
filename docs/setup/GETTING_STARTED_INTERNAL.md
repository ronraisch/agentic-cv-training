# Guided setup in the internal network

<!-- trainee-navigation -->
[← Previous — HTTP, services and application boundaries](../reading/development-interfaces.md) · [Next → — Development in a research monorepo](../lessons/01-development.md)
<!-- /trainee-navigation -->

## Stage 0: set up your workspace

Follow the [workspace checklist](../../labs/research/00-installations.md). Ask for the approved
VS Code distribution, your namespace, the team's **devbox** OpenShift template, the supported
remote connection method and the approved installer for your choice of OMP or Claude Code. The team records the actual template,
versions and commands in its copy of the [environment map](../../templates/internal-environment.example.md).
Check that the VS Code terminal opens in your pod and your coding agent launches there. Keep credentials and
internal addresses in the approved team systems.

## Stage 1: prepare for Development

1. [Clone the project in your devbox](#gitlab-and-vs-code).
2. [Set up Python and uv](#python-and-uv-through-artifactory), then
   [select the interpreter and try the debugger](#vs-code-interpreter-and-debugger).
3. [Connect your coding agent to the latest self-hosted model](#coding-agent-and-model) and check the connection.
4. [Draw pandas with Python](../../labs/research/01-python-manual.md) and review your code
   with your mentor. Then [practice the Matt Pocock skills](#matt-pocock-skills).
5. Use the remaining checks below when you reach the corresponding Development work. Record the
   action, expected and actual output, and the owner of any blocked check.

## GitLab and VS Code

Open the assigned GitLab project. In VS Code, choose **Clone Repository**, use the approved
internal clone URL and open the cloned folder in your devbox. Check that VS Code shows the
expected branch and matches the project you opened in GitLab. Your mentor can help with access.
Use the [Linux guide](../../readings/research-shell.html) to find your files and the
[GitLab walkthrough](../../readings/research-git.html) to see how to share a change.

<a name="omp-and-the-local-llm"></a>

## Coding agent and model

Use the coding agent you chose in Stage 0. Connect it to the team’s
**latest self-hosted model**. Ask the service owner for the current served model ID and record the actual ID you
checked. The word “latest” describes the choice of model and may not be a valid ID.

| Your choice | Ask your mentor for |
|---|---|
| OMP | The approved provider profile, internal endpoint and authentication setup for the installed version. |
| Claude Code | The approved internal connection profile and a compatible endpoint or gateway with tool support for the installed version. |

Use the internal [environment map](../../templates/internal-environment.example.md) for
installation and configuration details. Keep credentials in the team's secret store.
If your client cannot reach the approved model or call tools, record the blocker and its
owner. Ask for help before continuing. Keep team data on the approved route.

### Check the connection in your devbox

1. Check the terminal path and the client version. Both should match your assigned pod and
   workspace.
2. Start a fresh session. Verify the endpoint and served model ID against the configured
   route and request metadata or service logs. A generated answer cannot confirm the route.
3. Ask the agent to read [the sample rows](../../data/fixtures/samples.csv) and report
   the first sample ID. Ask it to run `pwd`. Compare both results with your terminal
   and inspect the tool trace.
4. Reconnect VS Code, start another session and repeat the checks. Save sanitized evidence
   with the client, version and actual model ID. Repeat these checks if you switch clients
   or the served model changes.

After the manual Python review, [check skill activation](../reference/SKILLS_STAGE1.md)
in the same client. Use its supported skill location and verify the loaded file and revision.

## Python and uv through Artifactory

```bash
python --version
uv --version
```

ResearchLab needs Python 3.11+. Use the approved internal Python/uv, index, CA and internal lock.
The public lock can embed public artifact URLs: adding an index flag alone does not prove an
installation stays internal. The mentor validates a clean internal environment before the cohort.
Do not re-lock arbitrarily or download a public installer from the closed network.

After the approved internal configuration is ready:

```bash
uv sync --extra dev --extra mcp --locked
uv run --no-sync python -c 'import sys, numpy, pandas; print(sys.executable); print(numpy.__version__, pandas.__version__)'
```

Expect successful sync, the project interpreter and approved versions. 401/403 suggests repository
access; TLS suggests trust configuration; a missing package requires checking version/platform/index.
Do not bypass TLS or silently change versions. A public-host request means configuration needs
review. `--offline` prevents fetching uncached packages even from internal Artifactory; use it only
when testing an already-prepared cache. It is not synonymous with a closed internal network.

## VS Code interpreter and debugger

Use Python: Select Interpreter to select the project environment. Set a breakpoint in the teaching
pipeline and run the mentor's debug configuration. Expect the same sys.executable as the terminal
and a breakpoint showing a meaningful array shape. If terminal imports work but editor imports fail,
check the interpreter/remote side before installing anything. Extensions come from approved resources.

## Jupyter kernel and restart

Open Jupyter or a VS Code notebook and choose the project kernel. Jupyter/ipykernel are provided by
the approved environment, not assumed to be installed by ResearchLab's current extras.

```python
import sys
import numpy as np
print(sys.executable)
x = np.array([[3.0, 4.0]])
print(x.shape, np.linalg.norm(x, axis=1).tolist())
```

Expect the correct interpreter, `(1, 2)` and `[5.0]`. Save, restart the kernel and run all cells.
Success requires identical meaning after restart, not merely a browser page that opens.
Wrong imports usually mean the wrong kernel; failed save requires checking path/permissions.
Do not copy a token-bearing notebook URL into the MR.

## Matt Pocock skills

Complete [the Matt Pocock skills lab](../reference/SKILLS_STAGE1.md). Install the approved pinned Matt Pocock bundle with support files; skim catalog descriptions and
practice the selected engineering/productivity workflows. Verify actual loading and a
negative trigger, not only file presence. Run one bounded teaching workflow in the approved environment.
Record a blocked activation honestly. Review skills in an existing mentor window after the
manual Python review. The first meeting may be the Python review itself.

## Known code smoke

```bash
uv run --no-sync researchlab
uv run --no-sync pytest
uv run --no-sync python tools/check_mcp.py
```

For the starter, expect a fixture JSON report, application smoke/tooling tests and MCP discovery/calls
plus rejection of an invalid limit. An intentional invalid-input error in that check is expected.
A green smoke suite verifies its named path, not all behavior or internal integrations.
Record the actual revision and compare with mentor-provided outputs if the baseline changes.
For the prepared Remote Sensing system also demonstrate UI/API/save/reload on its known fixture.
If that system has not been prepared, mark the corresponding gate blocked.

## Docker and Artifactory

```bash
docker version
```

Expect a working Client and Server, or the approved equivalent. Client-only output plus a daemon
error is not success. The mentor supplies an internal teaching image/digest and safe run recipe
that prints `ONBOARDING_OK` and exits zero. Pull and run it; optionally build/push/pull to a dedicated
teaching namespace if required. Do not pull a public hello-world/base image internally.

Success means the image ran with the expected digest/output. Unauthorized suggests registry access;
manifest unknown suggests path/tag; timeout suggests routing/DNS; TLS needs approved trust;
socket/daemon errors need mentor help. Do not grant broad system privileges as a routine workaround.

## OpenShift teaching workload

Use the internal console or CLI with the mentor. Example read-only checks:

```bash
oc whoami
oc project
oc get pods
oc get svc
oc get routes
```

Expect your identity, the teaching namespace, a Ready workload and known service/route. Inspect
image digest/logs and use the supplied health path, then run the known prediction fixture.
Success requires a request from outside the pod with expected output and loaded artifact ID.
Running or health 200 alone does not establish correct inference.

ImagePullBackOff points toward image/path/pull access; CrashLoopBackOff needs logs; no service
endpoints needs selector/readiness checks; route failures need host/TLS/port checks. The mentor
explains and helps. You need not administer a cluster or memorize status names.

## NFS or PVC persistence

Save a teaching annotation/probe at the approved path and reopen it. With mentor guidance restart
only the teaching workload and read it again. Expect the same record/checksum on persistent storage,
not a temporary container filesystem. This tests persistence, not backup/disaster recovery.
Check mounts, UID/permissions and write path together if it fails. Never restart production for a lab.

## Confluence

Open the approved internal URL, sign in and find the team entry page and a linked working document.
Expect the actual content, not a login redirect or access-denied page. Close and find it again;
identify where service information and owners live. Viewing is enough unless editing is a real
role requirement. DNS/timeouts, SSO loops and page/space permissions are resolved with the mentor.
Internal context stays internal; required learning can be summarized/copied into the internal
course copy when appropriate. Do not export restricted Confluence content to public GitHub.

## GitLab in brief

Choose a learning issue (ticket), create a branch, commit a small change and push internally.
Open a merge request (MR, called a pull request or PR on GitHub), link the issue, choose the
target branch and inspect the changes. Follow the pipeline for the same commit and open one safe job
log. Identify the command, result, first relevant error and artifact if present. UI labels vary by
installed version. Retry only a safe teaching job agreed with the mentor, never a production deploy.

Success means you can locate a review and explain the job result. Skipped is not passed; pending
may be runner/queue availability. If this project has no pipeline, use a prepared teaching example.
This initial walkthrough is brief. Later, the [first SAM2 service assignment](../../labs/research/01b-sam2-service.md#3-add-the-first-gitlab-pipeline-by-hand)
requires writing and running a minimal build/push/deploy pipeline by hand. ChatGPT explanations
and examples are allowed; the trainee assembles, runs and explains the configuration personally.
The mentor supplies an existing runner, approved build mechanism and teaching deployment access;
runner administration and an advanced YAML/CI course are not required.

## Development readiness checklist

- Shape Rendering exercise completed and reviewed.
- Chosen coding agent, latest self-hosted model route, workspace tools and reconnect verified.
- Internal clone/revision and correct VS Code interpreter/debugger.
- Approved dependency environment and restartable Jupyter kernel.
- Matt Pocock catalog skimmed, selected skills practiced and installation/activation evidence checked.
- Known code/MCP and Remote Sensing fixture, with actual output and evidence scope.
- Internal image runs; teaching route returns the expected artifact/output.
- Persistence survives a teaching restart.
- Confluence page can be found and opened; MR/job log can be located.

Complete blocked items with the mentor. A documented access failure is not a research-knowledge
failure, and it is not a pass of an unrun integration check.

<!-- trainee-navigation -->
[← Previous — HTTP, services and application boundaries](../reading/development-interfaces.md) · [Next → — Development in a research monorepo](../lessons/01-development.md)
<!-- /trainee-navigation -->
