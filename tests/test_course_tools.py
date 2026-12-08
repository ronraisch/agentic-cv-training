"""Validation of course skills and Markdown navigation."""

from pathlib import Path
import shutil
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]


def run(script, cwd, *args):
    return subprocess.run(
        [sys.executable, str(script), *map(str, args)],
        cwd=cwd, capture_output=True, text=True, timeout=30,
    )


def tool_copy(tmp_path, name):
    root = tmp_path / "source"
    tools = root / "tools"
    tools.mkdir(parents=True)
    path = tools / name
    shutil.copyfile(ROOT / "tools" / name, path)
    return root, path


def test_skills_check_works_outside_checkout(tmp_path):
    result = run(ROOT / "tools/check_skills.py", tmp_path)
    assert result.returncode == 0, result.stderr
    assert "Validated research-data-review" in result.stdout
    assert "Validated torch-inference-review" in result.stdout
    assert "Validated 2 required course skills" in result.stdout


@pytest.mark.parametrize("missing", ["all", "torch-inference-review"])
def test_skills_check_rejects_absent_required_files(tmp_path, missing):
    root, script = tool_copy(tmp_path, "check_skills.py")
    if missing != "all":
        shutil.copytree(ROOT / ".agents/skills", root / ".agents/skills")
        shutil.rmtree(root / ".agents/skills" / missing)
    result = run(script, tmp_path)
    assert result.returncode != 0
    assert "Missing required course skill" in result.stderr


def test_course_links_checks_paths_and_fragments(tmp_path):
    root, script = tool_copy(tmp_path, "check_course_links.py")
    shutil.copyfile(ROOT / "tools/check_reading.py", root / "tools/check_reading.py")
    (root / "docs").mkdir()
    (root / "AGENTS.md").write_text("[Setup guide](/docs/setup.md#repeat-1)\n")
    (root / "docs/setup.md").write_text(
        '# Python & uv\n\n## Repeat\n\n## Repeat\n\n<a name="source-anchor"></a>\n'
    )
    readme = root / "README.md"
    valid = (
        "[`Python`](docs/setup.md#python--uv)\n"
        "[Source][source]\n\n[source]: <docs/setup.md#source-anchor>\n"
        '<a href="docs/setup.md#source-anchor">HTML link</a>\n'
        "`[Code example](absent.md)`\n\n~~~md\n[Code example](absent.md)\n~~~\n"
    )
    readme.write_text(valid)
    result = run(script, tmp_path)
    assert result.returncode == 0, result.stderr
    assert "4 local links" in result.stdout

    readme.write_text(valid + "[Missing fragment](docs/setup.md#missing)\n")
    (root / "AGENTS.md").write_text("[Missing file](docs/missing.md)\n")
    result = run(script, tmp_path)
    assert result.returncode != 0
    assert "AGENTS.md:1: missing target: docs/missing.md" in result.stderr
    assert "README.md:11: missing fragment: docs/setup.md#missing" in result.stderr


@pytest.fixture
def course(tmp_path):
    root, script = tool_copy(tmp_path, "check_course_requirements.py")
    for helper in ("check_course_links.py", "check_reading.py"):
        shutil.copyfile(ROOT / "tools" / helper, root / "tools" / helper)
    for folder in (".github", "docs", "labs"):
        shutil.copytree(ROOT / folder, root / folder)
    shutil.copyfile(ROOT / "README.md", root / "README.md")
    return root, script


def test_required_lab_link_cannot_be_replaced_by_generated_navigation(course):
    root, script = course
    syllabus = root / "docs/syllabi/deep.md"
    text = syllabus.read_text()
    link = "- [Cloud segmentation research project](../../labs/research/04-clouds.md)\n"
    assert link in text
    syllabus.write_text(text.replace(link, ""))

    result = run(script, root)
    assert result.returncode == 1
    assert "docs/syllabi/deep.md#practical-work:" in result.stderr
    assert "missing cloud-segmentation (labs/research/04-clouds.md)" in result.stderr


def test_course_check_reports_order_and_prerequisite_regressions(course, tmp_path):
    root, script = course
    base = tmp_path / "base"
    shutil.copytree(root, base)
    setup = root / "docs/setup/GETTING_STARTED_INTERNAL.md"
    text = setup.read_text()
    signoff = (
        "3. [Draw pandas with Python and get your mentor's sign-off]"
        "(../../labs/research/01-python-manual.md#submit-and-demonstrate).\n"
    )
    assert signoff in text
    text = text.replace(signoff, "").replace("5. Use the remaining checks", signoff + "5. Use the remaining checks")
    before_model = (
        "Finish [the manual Python review](../../labs/research/01-python-manual.md#submit-and-demonstrate)\n"
        "and get your mentor's sign-off before configuring the model connection.\n\n"
    )
    assert before_model in text
    setup.write_text(text.replace(before_model, ""))
    summary = tmp_path / "summary.md"

    result = run(script, root, "--baseline", base, "--summary", summary)
    assert result.returncode == 1
    assert "Development setup has steps out of order" in result.stderr
    assert "omp-model must follow and link to python-sign-off" in result.stderr
    report = summary.read_text()
    assert "omp-model → skills → python-sign-off" in report
    assert "Removed prerequisite: omp-model follows python-sign-off" in report


def test_course_check_accepts_wording_and_linked_page_moves(course, tmp_path):
    root, script = course
    base = tmp_path / "base"
    shutil.copytree(root, base)

    manual = root / "labs/research/01-python-manual.md"
    manual.write_text(manual.read_text().replace(
        "Review covers modularity, readability and correctness.",
        "Your mentor reviews how the modules fit together and how clearly the code works.",
    ))
    cloud = root / "labs/research/04-clouds.md"
    moved = cloud.with_name("04-cloud-research.md")
    cloud.rename(moved)
    for path in [*root.rglob("*.md"), root / ".github/course-requirements.toml"]:
        original = path.read_text()
        if cloud.name in original:
            path.write_text(original.replace(cloud.name, moved.name))

    result = run(script, root, "--baseline", base)
    assert result.returncode == 0, result.stderr
    assert "Moved step: cloud-segmentation" in result.stdout
    assert "Edited sign-off instructions: python-sign-off" in result.stdout
