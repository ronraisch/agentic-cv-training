<!-- reading-navigation -->
[← Previous · Plugging AI Models into Endpoints](fastapi-ml.html) · [Contents](README.md) · [Next · AI Coding Dictionary →](ai-coding-dictionary.md)
> Recommended first · [Read the illustrated walkthrough](ci-deployment.html)
<!-- /reading-navigation -->

# GitLab CI/CD for a FastAPI vision service

> [First pipeline](https://docs.gitlab.com/ci/quick_start/) · [Pipeline architecture](https://docs.gitlab.com/ci/pipelines/pipeline_architectures/) · [Cell Segmentation Platform](https://github.com/SepehrMortazavi/cell_segmentation_platfoarm/blob/8ebcad5c0d2b2c847e40178c84d1a4fb1e2a4d9b/README.md) · [Pipeline YAML](https://github.com/SepehrMortazavi/cell_segmentation_platfoarm/blob/8ebcad5c0d2b2c847e40178c84d1a4fb1e2a4d9b/.gitlab-ci.yml)
>
> The first two readings are by GitLab and contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The project and configuration are by Sepehr Mortazavi, [MIT license](licenses/cell-segmentation.txt). This offline edition combines selected sections, adjusts formatting and links, and renders the original diagrams locally.
>
> **Reading note** — The first tutorial uses echo commands. The project runs pytest against a FastAPI service with a stubbed model. Both builds depend on those tests. The final verification job runs even after failure, and its diagnostic probes tolerate errors. A green job alone does not establish service health. The runner, registry and cluster are specific to the author’s lab.


# Tutorial: Create and run your first GitLab CI/CD pipeline

This tutorial shows you how to configure and run your first CI/CD pipeline in GitLab.

If you are already familiar with [basic CI/CD concepts](https://docs.gitlab.com/ci/), you can learn about common keywords in [Tutorial: Create a complex pipeline](https://docs.gitlab.com/ci/quick_start/tutorial/).

## Prerequisites

Before you start, make sure you have:

- A project in GitLab that you would like to use CI/CD for.
- The Maintainer or Owner role for the project.

If you don’t have a project, you can create a public project for free on <https://gitlab.com>.

## Steps

To create and run your first pipeline:

1.  [Ensure you have runners available](#ensure-you-have-runners-available) to run your jobs.

    If you’re using GitLab.com, you can skip this step. GitLab.com provides instance runners for you.

2.  [Create a `.gitlab-ci.yml` file](#create-a-gitlab-ciyml-file) at the root of your repository. This file is where you define the CI/CD jobs.

When you commit the file to your repository, the runner runs your jobs. The job results [are displayed in a pipeline](#view-the-status-of-your-pipeline-and-jobs).

## Ensure you have runners available

In GitLab, runners are agents that run your CI/CD jobs.

If you’re using GitLab.com, you can skip this step. GitLab.com provides instance runners for you.

To view available runners:

1.  In the top bar, select **Search or go to** and find your project.
2.  In the left sidebar, select **Settings** \> **CI/CD**.
3.  Expand **Runners**.

As long as you have at least one runner that’s active, with a green circle next to it, you have a runner available to process your jobs.

If you don’t have access to these settings, contact your GitLab administrator.

### If you don’t have a runner

If you don’t have a runner:

1.  [Install GitLab Runner](https://docs.gitlab.com/runner/install/) on your local machine.
2.  [Register the runner](https://docs.gitlab.com/runner/register/) for your project. Choose the `shell` executor.

When your CI/CD jobs run, in a later step, they run on your local machine.

## Create a `.gitlab-ci.yml` file

Now create a `.gitlab-ci.yml` file. It is a [YAML](https://en.wikipedia.org/wiki/YAML) file where you specify instructions for GitLab CI/CD.

In this file, you define:

- The structure and order of jobs that the runner should execute.
- The decisions the runner should make when specific conditions are encountered.

To create a `.gitlab-ci.yml` file in your project:

1.  In the top bar, select **Search or go to** and find your project.

2.  In the left sidebar, select **Code** \> **Repository**.

3.  Above the file list, select the branch you want to commit to. If you’re not sure, leave the default branch selected. Then, in the upper-right corner, select the plus icon ( plus ) and **New file**:

    ![The new file button to create a file in the current folder.](ci-deployment/pipeline-0.png)

4.  Name the file `.gitlab-ci.yml` and in the larger window, paste this sample code:

    ```yaml
    build-job:
      stage: build
      script:
        - echo "Hello, $GITLAB_USER_LOGIN!"

    test-job1:
      stage: test
      script:
        - echo "This job tests something"

    test-job2:
      stage: test
      script:
        - echo "This job tests something, but takes more time than test-job1."
        - echo "After the echo commands complete, it runs the sleep command for 20 seconds"
        - echo "which simulates a test that runs 20 seconds longer than test-job1"
        - sleep 20

    deploy-prod:
      stage: deploy
      script:
        - echo "This job deploys something from the $CI_COMMIT_BRANCH branch."
      environment: production
    ```

    This example shows four jobs: `build-job`, `test-job1`, `test-job2`, and `deploy-prod`. The comments listed in the `echo` commands are displayed in the UI when you view the jobs. The values for the [predefined variables](https://docs.gitlab.com/ci/variables/predefined_variables/) `$GITLAB_USER_LOGIN` and `$CI_COMMIT_BRANCH` are populated when the jobs run.

5.  Select **Commit changes**.

The pipeline starts and runs the jobs you defined in the `.gitlab-ci.yml` file.

## View the status of your pipeline and jobs

Now take a look at your pipeline and its jobs.

1.  Go to **Build** \> **Pipelines**. A pipeline with three stages should be displayed:

    ![The pipeline list shows a running pipeline with 3 stages](ci-deployment/pipeline-1.png)

2.  View a visual representation of your pipeline by selecting the pipeline ID (`#2435445330` in this example):

    ![The pipeline graph shows each job, its status, and its dependencies across all stages.](ci-deployment/pipeline-2.png)

3.  View details of a job by selecting the job name. For example, `deploy-prod`:

    ![The job details page shows the current status, timing information, and the output of the job log.](ci-deployment/pipeline-3.png)

You have successfully created your first CI/CD pipeline in GitLab. Congratulations!

Now you can get started customizing your `.gitlab-ci.yml` and defining more advanced jobs.

## `.gitlab-ci.yml` tips

Here are some tips to get started working with the `.gitlab-ci.yml` file.

For the complete `.gitlab-ci.yml` syntax, see the full [CI/CD YAML syntax reference](https://docs.gitlab.com/ci/yaml/).

- Use the [pipeline editor](https://docs.gitlab.com/ci/pipeline_editor/) to edit your `.gitlab-ci.yml` file.
- Each job contains a script section and belongs to a stage:
  - [`stage`](https://docs.gitlab.com/ci/yaml/#stage) describes the sequential execution of jobs. If there are runners available, jobs in a single stage run in parallel.
  - Use the [`needs` keyword](https://docs.gitlab.com/ci/yaml/#needs) to [run jobs out of stage order](https://docs.gitlab.com/ci/yaml/needs/), to increase pipeline speed and efficiency.
- You can set additional configuration to customize how your jobs and stages perform:
  - Use the [`rules`](https://docs.gitlab.com/ci/yaml/#rules) keyword to specify when to run or skip jobs. The `only` and `except` legacy keywords are still supported, but can’t be used with `rules` in the same job.
  - Keep information across jobs and stages persistent in a pipeline with [`cache`](https://docs.gitlab.com/ci/yaml/#cache) and [`artifacts`](https://docs.gitlab.com/ci/yaml/#artifacts). These keywords are ways to store dependencies and job output, even when using ephemeral runners for each job.
  - Use the [`default`](https://docs.gitlab.com/ci/yaml/#default) keyword to specify additional configurations that are applied to all jobs. This keyword is often used to define [`before_script`](https://docs.gitlab.com/ci/yaml/#before_script) and [`after_script`](https://docs.gitlab.com/ci/yaml/#after_script) sections that should run on every job.

## Related topics

Migrate from:

- [Bamboo](https://docs.gitlab.com/ci/migration/bamboo/)
- [CircleCI](https://docs.gitlab.com/ci/migration/circleci/)
- [GitHub Actions](https://docs.gitlab.com/ci/migration/github_actions/)
- [Jenkins](https://docs.gitlab.com/ci/migration/jenkins/)
- [TeamCity](https://docs.gitlab.com/ci/migration/teamcity/)

# Pipeline architecture

Pipelines are the fundamental building blocks for CI/CD in GitLab. The following are some of the important concepts related to them.

You can structure your pipelines with different methods, each with their own advantages. These methods can be mixed and matched if needed:

- [Basic](#basic-pipelines): Good for straightforward projects where all the configuration is in one place.

- [Pipelines with the `needs` keyword](#pipelines-with-the-needs-keyword): Good for large, complex projects that need efficient execution.

- [Parent-child pipelines](https://docs.gitlab.com/ci/pipelines/pipeline_architectures/#parent-child-pipelines): Good for monorepos and projects with lots of independently defined components.

  For an overview, see the [Parent-Child Pipelines feature demo](https://www.youtube.com/watch?v=n8KpBSqZNbk).

- [Multi-project pipelines](https://docs.gitlab.com/ci/pipelines/downstream_pipelines/#multi-project-pipelines): Good for larger products that require cross-project interdependencies, like those with a [microservices architecture](https://about.gitlab.com/blog/trends-in-version-control-land-microservices/).

  For example, you might deploy your web application from three different GitLab projects. With multi-project pipelines you can trigger a pipeline in each project, where each has its own build, test, and deploy process. You can visualize the connected pipelines in one place, including all cross-project interdependencies.

  For an overview, see the [Multi-project pipelines demo](https://www.youtube.com/watch?v=g_PIwBM1J84).

## Basic pipelines

Basic pipelines are the simplest pipelines in GitLab. They run everything in the build stage concurrently, and once all of those finish, they run everything in the test and subsequent stages the same way. It’s not the most efficient, and if you have lots of steps it can become complex, but it’s easier to maintain:

![Basic pipeline stages](ci-deployment/stages.png)

Example basic `/.gitlab-ci.yml` pipeline configuration matching the diagram:

```yaml
stages:
  - build
  - test
  - deploy

default:
  image: alpine

build_a:
  stage: build
  script:
    - echo "This job builds something."

build_b:
  stage: build
  script:
    - echo "This job builds something else."

test_a:
  stage: test
  script:
    - echo "This job tests something. It will only run when all jobs in the"
    - echo "build stage are complete."

test_b:
  stage: test
  script:
    - echo "This job tests something else. It will only run when all jobs in the"
    - echo "build stage are complete too. It will start at about the same time as test_a."

deploy_a:
  stage: deploy
  script:
    - echo "This job deploys something. It will only run when all jobs in the"
    - echo "test stage complete."
  environment: production

deploy_b:
  stage: deploy
  script:
    - echo "This job deploys something else. It will only run when all jobs in the"
    - echo "test stage complete. It will start at about the same time as deploy_a."
  environment: production
```

## Pipelines with the `needs` keyword

If efficiency is important and you want everything to run as quickly as possible, you can use the [`needs` keyword](https://docs.gitlab.com/ci/yaml/needs/) to define dependencies between your jobs. When GitLab knows the dependencies between your jobs, jobs can run as fast as possible, even starting earlier than other jobs in the same stage.

In the following example, if `build_a` and `test_a` are much faster than `build_b` and `test_b`, GitLab starts `deploy_a` even if `build_b` is still running.

![Pipeline using needs](ci-deployment/needs.png)

Example `/.gitlab-ci.yml` configuration matching the diagram:

```yaml
stages:
  - build
  - test
  - deploy

default:
  image: alpine

build_a:
  stage: build
  script:
    - echo "This job builds something quickly."

build_b:
  stage: build
  script:
    - echo "This job builds something else slowly."

test_a:
  stage: test
  needs: [build_a]
  script:
    - echo "This test job will start as soon as build_a finishes."
    - echo "It will not wait for build_b, or other jobs in the build stage, to finish."

test_b:
  stage: test
  needs: [build_b]
  script:
    - echo "This test job will start as soon as build_b finishes."
    - echo "It will not wait for other jobs in the build stage to finish."

deploy_a:
  stage: deploy
  needs: [test_a]
  script:
    - echo "Since build_a and test_a run quickly, this deploy job can run much earlier."
    - echo "It does not need to wait for build_b or test_b."
  environment: production

deploy_b:
  stage: deploy
  needs: [test_b]
  script:
    - echo "Since build_b and test_b run slowly, this deploy job will run much later."
  environment: production
```

# Cell Segmentation Platform

A multi-user web platform for segmenting microscopy images with [Cellpose](https://github.com/MouseLand/cellpose). Researchers can review results in the browser, export masks and revisit previous analyses.

I built this prototype for my master’s thesis to keep image processing and storage on the lab’s own infrastructure. The application uses FastAPI, Gradio and PostgreSQL.

---

## Architecture Overview

Three independent services, one internal network:

![FastAPI service architecture](ci-deployment/services.png)

| Service | Technology | Responsibility |
|---|---|---|
| **App Container** | Gradio 4 + FastAPI | UI, user auth (delegates to Model), file handling |
| **Model Container** | FastAPI + Cellpose | Segmentation inference, user accounts, job history |
| **Database** | PostgreSQL 16 | User accounts, segmentation history |

The Model Container and Database are **never exposed to the host** — internal-only services. All external traffic enters only through the App Container (local) or the Ingress (Kubernetes).

The [Compose file](https://github.com/SepehrMortazavi/cell_segmentation_platfoarm/blob/8ebcad5c0d2b2c847e40178c84d1a4fb1e2a4d9b/compose.yaml) and [Helm chart](https://github.com/SepehrMortazavi/cell_segmentation_platfoarm/tree/8ebcad5c0d2b2c847e40178c84d1a4fb1e2a4d9b/helm-chart/) show how the services connect in the local and Kubernetes environments.

### System Architecture Diagram

![Architecture](ci-deployment/fig_ch3_architecture.png)

---

## Screenshots

### Landing Page
![Landing page](ci-deployment/01_landing_page.png)

### Sign In & Register
<p float="left">
  <img src="ci-deployment/02_signin_page.png" width="48%" alt="Sign-in page"/>
  <img src="ci-deployment/09_register_page.png" width="48%" alt="Register page"/>
</p>

### Main UI — Upload & Segment
<p float="left">
  <img src="ci-deployment/06_image_uploaded.png" width="48%" alt="Image uploaded"/>
  <img src="ci-deployment/07_after_segment_click.png" width="48%" alt="After segment click"/>
</p>

### Segmentation Result
![Segmentation result](ci-deployment/07_segmentation_result.png)

### History Tab
![History tab](ci-deployment/08_history_tab.png)

---

## Deployment Paths

| | Local development | Server / GPU |
|---|---|---|
| File | `compose.yaml` | `helm-chart/` |
| Machine | Any laptop (macOS/Linux/WSL2) | Kubernetes cluster with GPU |
| GPU | No — CPU only | Yes — NVIDIA GPU |
| Command | `docker compose up --build` | `helm upgrade --install …` via GitLab CI |
| URL | `http://localhost:8001` | `https://cellpose.example.org` |

---

## Server Deployment — Kubernetes + Helm

### Prerequisites

- MicroK8s cluster with `dns ingress cert-manager registry gpu` add-ons enabled
- GitLab runner tagged `a40gpu` registered on the GPU node
- GitLab CI/CD protected variables set (see [Configuration Reference](https://github.com/SepehrMortazavi/cell_segmentation_platfoarm/blob/8ebcad5c0d2b2c847e40178c84d1a4fb1e2a4d9b/README.md#configuration-reference))

### How the CI/CD Pipeline Works

On the university GitLab instance, pushes to `main` run the [GitLab CI pipeline](#gitlab-ci-configuration). This GitHub repository does not run that pipeline. It runs the unit tests and checks the Helm chart with [GitHub Actions](https://github.com/SepehrMortazavi/cell_segmentation_platfoarm/blob/8ebcad5c0d2b2c847e40178c84d1a4fb1e2a4d9b/.github/workflows/ci.yml).

```
test  →  build  →  deploy  →  verify
```

| Stage | What happens |
|---|---|
| **test** | Runs 33 unit tests using a stubbed Cellpose (no GPU needed) |
| **build** | Kaniko builds and pushes both Docker images to the MicroK8s registry |
| **deploy** | `helm upgrade --install` with a 12-minute timeout |
| **verify** | Dumps pod status, logs, and a live health check — always runs |

The model image is tagged by a **content hash** of `Model_container/` source files. If model code did not change, Kubernetes skips the 6.8 GB image pull entirely (`imagePullPolicy: IfNotPresent`).

### Manual Helm Deployment

```bash
helm upgrade --install cellpose-poc ./helm-chart \
  --set-string app.image.repository=localhost:32000/cellpose-poc-app \
  --set-string app.image.tag=<tag> \
  --set-string model.image.repository=localhost:32000/cellpose-poc-model \
  --set-string model.image.tag=<model-tag> \
  --set-string ingress.host=cellpose.example.org \
  --set-string db.password=<secure-password> \
  --namespace cellpose-poc \
  --create-namespace \
  --wait \
  --timeout 15m
```

The `db.password` value is injected into a Kubernetes `Secret` and never stored in `values.yaml`.

### Accessing the Application

Once deployed:

```
https://cellpose.example.org
```

TLS is provisioned automatically by cert-manager using the `ca-issuer` ClusterIssuer.

### Checking Deployment Status

```bash
kubectl get pods -n cellpose-poc
kubectl logs -n cellpose-poc -l app=cellpose-poc-model --tail=50
```

The model pod takes up to 2 minutes to become ready (loading Cellpose weights into GPU memory). The `startupProbe` allows up to 5 minutes.

---

## GitLab CI configuration

[Original YAML](https://github.com/SepehrMortazavi/cell_segmentation_platfoarm/blob/8ebcad5c0d2b2c847e40178c84d1a4fb1e2a4d9b/.gitlab-ci.yml)

```yaml
stages:
  - test
  - build
  - deploy
  - verify

variables:
  APP_NAME: "cellpose-poc"
  # PUSH_REGISTRY: address Kaniko uses to push — must be the node IP/hostname,
  # NOT localhost (localhost inside a CI pod refers to the pod, not the node).
  PUSH_REGISTRY: "10.136.94.110:32000"
  # PULL_REGISTRY: address Kubernetes uses to pull images from the registry.
  # MicroK8s nodes resolve localhost:32000 to the local registry daemon.
  PULL_REGISTRY: "localhost:32000"
  IMAGE_TAG: $CI_COMMIT_SHORT_SHA
  APP_DOMAIN: "${APP_NAME}.g007.imec.local"

# ── Unit tests — run before building images to catch code issues early ────────
unit-test-model:
  stage: test
  image: python:3.11-slim
  tags:
    - a40gpu
  script:
    # Install lightweight test deps — NO cellpose/torch (stubbed in tests).
    - pip install --no-cache-dir -r Model_container/tests/requirements-test.txt
    # PYTHONPATH points pytest at the FastAPI app module (app.py).
    - PYTHONPATH=${CI_PROJECT_DIR}/Model_container/cellpose_api
      pytest Model_container/tests/
        --junit-xml=junit-model.xml
        -v
  artifacts:
    when: always           # upload even when tests fail so GitLab shows failures
    reports:
      junit: junit-model.xml
    paths:
      - junit-model.xml    # also browsable via Artifacts tab
    expire_in: 30 days

# Build the Gradio App Container image
build-app:
  stage: build
  image:
    name: gcr.io/kaniko-project/executor:v1.14.0-debug
    entrypoint: [""]
  tags:
    - a40gpu
  needs: [unit-test-model]
  script:
    - /kaniko/executor
      --context "${CI_PROJECT_DIR}/App_container"
      --dockerfile "${CI_PROJECT_DIR}/App_container/Dockerfile"
      --destination "${PUSH_REGISTRY}/${APP_NAME}-app:${IMAGE_TAG}"
      --cache=true
      --cache-repo "${PUSH_REGISTRY}/${APP_NAME}-app-cache"
      --insecure
      --insecure-pull

# Build the FastAPI / Cellpose Model Container image.
# The image is tagged with a SHA256 hash of the Model_container/ source files
# (excluding tests).  If model files do not change between commits, the hash
# stays the same → the GPU node already has the tag → imagePullPolicy:
# IfNotPresent skips the 6.8 GB pull entirely.
build-model:
  stage: build
  image:
    name: gcr.io/kaniko-project/executor:v1.14.0-debug
    entrypoint: [""]
  tags:
    - a40gpu
  needs: [unit-test-model]
  script:
    # Compute a stable content hash from model source files only (not tests).
    - MODEL_HASH=$(find ${CI_PROJECT_DIR}/Model_container -type f -not -path '*/tests/*' -not -path '*/__pycache__/*' -not -name '.DS_Store' -print0 | sort -z | xargs -0 sha256sum | sha256sum | cut -c1-12)
    - echo "MODEL_TAG=model-${MODEL_HASH}" > model_tag.env
    - echo "Building model image with tag model-${MODEL_HASH}"
    - /kaniko/executor
      --context "${CI_PROJECT_DIR}/Model_container"
      --dockerfile "${CI_PROJECT_DIR}/Model_container/Dockerfile"
      --build-arg BASE_IMAGE="${PUSH_REGISTRY}/${APP_NAME}-model-base:stable"
      --build-arg INSTALL_REQUIREMENTS=false
      --destination "${PUSH_REGISTRY}/${APP_NAME}-model:model-${MODEL_HASH}"
      --cache=true
      --cache-repo "${PUSH_REGISTRY}/${APP_NAME}-model-cache"
      --insecure
      --insecure-pull
  artifacts:
    reports:
      dotenv: model_tag.env
    expire_in: 1 hour

# Deploy both containers via Helm (only on main branch).
# App image uses commit SHA (changes every push).
# Model image uses content hash (unchanged unless model files changed) so
# the GPU node never re-pulls the 6.8 GB image unless necessary.

deploy:
  stage: deploy
  image: alpine/helm:3.14.0
  tags:
    - a40gpu
  needs: [build-app, build-model]
  script:
    - echo "Deploying app:${IMAGE_TAG}  model:${MODEL_TAG}"
    - helm lint ./helm-chart
    - helm template ${APP_NAME} ./helm-chart
      --set-string app.image.repository=${PULL_REGISTRY}/${APP_NAME}-app
      --set-string app.image.tag=${IMAGE_TAG}
      --set-string model.image.repository=${PULL_REGISTRY}/${APP_NAME}-model
      --set-string model.image.tag=${MODEL_TAG}
      --set-string ingress.host=${APP_DOMAIN}
      --set-string db.password=${DB_PASSWORD}
      >/tmp/rendered.yaml
    # If a previous deploy was interrupted, Helm leaves a "pending" lock that
    # blocks all future upgrades.  Roll back to the last good release to clear
    # it.  If no previous release exists the rollback fails silently (|| true).
    - helm rollback ${APP_NAME} --namespace ${APP_NAME} 2>/dev/null || true
    - helm upgrade --install ${APP_NAME} ./helm-chart
      --set-string app.image.repository=${PULL_REGISTRY}/${APP_NAME}-app
      --set-string app.image.tag=${IMAGE_TAG}
      --set-string model.image.repository=${PULL_REGISTRY}/${APP_NAME}-model
      --set-string model.image.tag=${MODEL_TAG}
      --set-string ingress.host=${APP_DOMAIN}
      --set-string db.password=${DB_PASSWORD}
      --namespace ${APP_NAME}
      --create-namespace
      --wait
      --timeout 12m0s
  only:
    - main

# ── Verify: dump server-side state into CI job output ─────────────────────────
verify:
  stage: verify
  image: bitnami/kubectl:latest
  tags:
    - a40gpu
  when: always
  script:
    - NS="$APP_NAME"

    - echo "===== 0. NODE LABELS AND GPU RESOURCES ====="
    - kubectl get nodes --show-labels || true
    - kubectl describe nodes | grep -E 'Name:|nvidia.com/gpu|Allocatable|Allocated resources' -A 8 || true

    - echo "===== 1. POD STATUS ====="
    - kubectl get pods -n "$NS" -o wide || true

    - echo "===== 1b. DEPLOYMENTS ====="
    - kubectl get deploy -n "$NS" -o wide || true
    - kubectl describe deploy -n "$NS" || true

    - echo "===== 1c. RECENT EVENTS ====="
    - kubectl get events -n "$NS" --sort-by=.lastTimestamp | tail -80 || true

    - echo "===== 2. FULL MODEL POD DESCRIBE (includes OOMKill, probe failures) ====="
    - kubectl describe pod -n "$NS" -l "app=${APP_NAME}-model" || true

    - echo "===== 3. MODEL LOGS — current ====="
    - kubectl logs -n "$NS" -l "app=${APP_NAME}-model" --tail=100 || true

    - echo "===== 4. MODEL LOGS — previous container (crash logs) ====="
    - kubectl logs -n "$NS" -l "app=${APP_NAME}-model" --previous --tail=100 || echo "no previous container"

    - echo "===== 5. APP LOGS — current ====="
    - kubectl logs -n "$NS" -l "app=${APP_NAME}-app" --tail=50 || true

    - echo "===== 6. SERVICES AND ENDPOINTS ====="
    - kubectl get svc -n "$NS" || true
    - kubectl get endpoints -n "$NS" || true

    - echo "===== 7. NODE RESOURCES ====="
    - kubectl top nodes || echo "metrics-server not available"
    - kubectl top pods -n "$NS" || echo "metrics-server not available"

    - echo "===== 8. IMAGE PULL STATUS (are new images actually running?) ====="
    - kubectl get pods -n "$NS" -o jsonpath='{range .items[*]}{.metadata.name}{" image="}{.status.containerStatuses[0].image}{" state="}{.status.containerStatuses[0].state}{"\n"}{end}' || true

    - echo "===== 9. WAIT FOR MODEL READY (up to 3 min) ====="
    - |
      for i in $(seq 1 18); do
        STATUS=$(kubectl get pod -n "$NS" -l "app=${APP_NAME}-model" -o jsonpath='{.items[0].status.containerStatuses[0].ready}' 2>/dev/null || echo "unknown")
        echo "attempt $i/18 — model ready=$STATUS"
        if [ "$STATUS" = "true" ]; then
          echo "Model is ready!"
          break
        fi
        sleep 10
      done

    - echo "===== 10. HEALTH CHECK (direct TCP from app pod) ====="
    - |
      APP_POD=$(kubectl get pod -n "$NS" -l "app=${APP_NAME}-app" -o jsonpath='{.items[0].metadata.name}' 2>/dev/null || true)
      if [ -z "$APP_POD" ]; then
        echo "No app pod found; skipping health and segment smoke tests."
      else
        kubectl exec -n "$NS" "$APP_POD" -- python3 -c 'import httpx,sys; r=httpx.get("http://cellpose-poc-model:8000/health",timeout=15); print("health:",r.status_code,r.text); sys.exit(0 if r.status_code==200 else 1)' || true
      fi

    - echo "===== 11. SEGMENT TEST ====="
    - |
      APP_POD=$(kubectl get pod -n "$NS" -l "app=${APP_NAME}-app" -o jsonpath='{.items[0].metadata.name}' 2>/dev/null || true)
      if [ -z "$APP_POD" ]; then
        echo "No app pod found; skipping segment smoke test."
      else
        kubectl exec -n "$NS" "$APP_POD" -- python3 -c 'import httpx,numpy as np,io; from PIL import Image; img=np.zeros((64,64,3),dtype=np.uint8); buf=io.BytesIO(); Image.fromarray(img).save(buf,format="PNG"); buf.seek(0); r=httpx.post("http://cellpose-poc-model:8000/segment",files={"image":("t.png",buf.getvalue(),"image/png")},data={"flow_threshold":"0.4","cellprob_threshold":"0.0"},timeout=600); print("segment:",r.status_code,"masks shape:",np.load(io.BytesIO(r.content)).shape if r.status_code==200 else r.text[:200])' || true
      fi
  only:
    - main
```

<!-- reading-navigation -->
[← Previous · Plugging AI Models into Endpoints](fastapi-ml.html) · [Contents](README.md) · [Next · AI Coding Dictionary →](ai-coding-dictionary.md)
<!-- /reading-navigation -->
