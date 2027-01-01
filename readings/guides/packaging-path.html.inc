<h1>Can a teammate import your package?</h1>
<p>You can import <code>researchlab</code> from your checkout. Your teammate gets a missing module error after installing your wheel. Which files actually travelled to their machine?</p>
<figure>
<img src="packaging-path/13-2.png" alt="Source code and metadata become distribution files that someone else can install.">
<figcaption>Follow the build arrow in this pyOpenSci diagram. For this exercise, carry the wheel straight into a clean environment. The registry comes later.</figcaption>
</figure>
<h2>Follow one package through the build</h2>
<p>Open the repository’s <a href="../pyproject.toml">pyproject.toml</a>. Under <code>[project]</code> find the distribution name, version, Python requirement and dependencies. Under <code>[build-system]</code> find the backend that decides what goes into the archive. Here uv asks Hatchling to build it.</p>
<p>A source distribution (<code>.tar.gz</code>) contains the inputs for another build. A wheel (<code>.whl</code>) already has the installable files. In <code>research_engineering_onboarding-0.1.0-py3-none-any.whl</code>, the last three tags describe Python, the binary interface and the platform. This wheel contains portable Python code. Its dependencies can still require a specific platform. The import name is <code>researchlab</code>.</p>
<h2>Install a fresh wheel locally</h2>
<p>Start at the repository root in the <a href="../docs/setup/GETTING_STARTED_INTERNAL.md#python-and-uv-through-artifactory">prepared environment</a>. These shell commands need a populated uv cache. If a build or runtime dependency is missing, check the <a href="../docs/setup/OFFLINE_SETUP.md">offline setup</a> with your mentor.</p>
<pre><code>out=$(mktemp -d)
uv build --offline --wheel --out-dir "$out"
uv run --offline --no-project --isolated --with "$out"/*.whl \
  python -I -c 'import researchlab; print(researchlab.__file__)'</code></pre>
<p>Look for <code>site-packages/researchlab/__init__.py</code>. A fresh output directory avoids accidentally testing an older wheel. The isolated environment keeps the editable checkout out of the test. Python’s <code>-I</code> also keeps the current directory and <code>PYTHONPATH</code> off the import path.</p>
<details><summary>The import passed. Does that prove a data file shipped?</summary>
<p>Try opening the resource through the installed package. If it is missing, inspect the archive with <code>python -m zipfile -l "$out"/*.whl</code>, check the backend’s inclusion rules, rebuild in a new directory and repeat. An editable install can read a file that stayed behind in the checkout.</p></details>
<h2>Optional · Publishing with uv</h2>
<p>The exercise ends at the local test. For an authorized release, identify the destination first. Public PyPI is the default for an unconfigured <code>uv publish</code>. The team’s PyPI-compatible repository lives in Artifactory. Check the approved project configuration with the release owner. These example addresses are placeholders.</p>
<pre><code>[[tool.uv.index]]
name = "team"
url = "https://packages.example.invalid/artifactory/api/pypi/team/simple"
publish-url = "https://packages.example.invalid/artifactory/api/pypi/team"
explicit = true</code></pre>
<p>The installer reads the simple index. The publisher sends files to the upload endpoint. Some installations use separate repositories for reading and writing. Confirm both URLs. Keep credentials in the approved release environment.</p>
<p>With that named index and the approved wheel, the release command would be <code>uv publish --index team "$out"/*.whl</code>. This uploads a file. Leave it to the release owner. Verify a release by installing the exact version from the intended registry in another clean environment and repeating the consumer check.</p>
<p>Course walkthrough based on pyOpenSci’s <a href="#p13-python-wheel">wheel explanation</a> and <a href="#p0-step-4-check-out-the-metadata-in-your-pyproject-toml-file">metadata example</a> below. Online references · <a href="https://docs.astral.sh/uv/guides/package/">uv packaging</a> · <a href="https://docs.astral.sh/uv/guides/integration/jfrog/">Artifactory integration</a>.</p>
