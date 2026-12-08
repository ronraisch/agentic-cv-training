"""Regression tests for approved course requirements and reviewer signals."""

import json
from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def run(script, cwd, *args):
    return subprocess.run(
        [sys.executable, str(script), *map(str, args)],
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=30,
    )


def write_manifest(root, manifest):
    (root / "tools/course_requirements.json").write_text(json.dumps(manifest, indent=2) + "\n")


def make_course(root):
    tools = root / "tools"
    tools.mkdir(parents=True)
    for name in ("check_course_requirements.py", "check_course_links.py", "check_reading.py"):
        shutil.copyfile(ROOT / "tools" / name, tools / name)

    (root / "docs/syllabi").mkdir(parents=True)
    (root / "labs/research").mkdir(parents=True)
    (root / "README.md").write_text("[Development](docs/syllabi/development.md)\n")
    (root / "docs/syllabi/development.md").write_text(
        "# Development\n\n"
        "[Start](../../README.md)\n"
        "[Manual lab](../../labs/research/lab.md)\n"
        "[Next lab](../../labs/research/next.md)\n"
    )
    (root / "labs/research/lab.md").write_text(
        "# Manual lab\n\n## Hands-on review\n\n"
        "Original wording.\n\n[Development syllabus](../../docs/syllabi/development.md)\n"
    )
    (root / "labs/research/next.md").write_text(
        "[Development syllabus](../../docs/syllabi/development.md)\n"
    )
    manifest = {
        "version": 1,
        "entrypoint": "README.md",
        "return_target": "README.md",
        "required_pages": {
            "syllabi": ["docs/syllabi/development.md"],
            "labs": ["labs/research/lab.md"],
        },
        "requirements": [
            {
                "id": "manual-before-next",
                "title": "Complete the manual lab before the next lab",
                "change_type": "sign-off",
                "authoritative_page": "docs/syllabi/development.md",
                "protects": "The manual boundary stays visible.",
                "required_fragments": [
                    {"source": "labs/research/lab.md", "fragment": "hands-on-review"}
                ],
                "required_links": [
                    {
                        "source": "labs/research/lab.md",
                        "target": "docs/syllabi/development.md",
                    }
                ],
                "ordered_links": [
                    {
                        "source": "docs/syllabi/development.md",
                        "targets": ["labs/research/lab.md", "labs/research/next.md"],
                    }
                ],
            }
        ],
    }
    write_manifest(root, manifest)
    return tools / "check_course_requirements.py"


def test_current_course_satisfies_approved_requirements():
    result = run(ROOT / "tools/check_course_requirements.py", ROOT)
    assert result.returncode == 0, result.stderr
    assert "6 approved rules" in result.stdout


def test_wording_only_edit_and_correctly_linked_page_move_pass(tmp_path):
    script = make_course(tmp_path)
    lab = tmp_path / "labs/research/lab.md"
    lab.write_text(lab.read_text().replace("Original wording.", "Completely different wording."))
    assert run(script, tmp_path).returncode == 0

    moved = tmp_path / "labs/research/moved-lab.md"
    lab.rename(moved)
    for path in tmp_path.rglob("*.md"):
        path.write_text(path.read_text().replace("lab.md", "moved-lab.md"))
    manifest_path = tmp_path / "tools/course_requirements.json"
    manifest_path.write_text(manifest_path.read_text().replace("lab.md", "moved-lab.md"))
    result = run(script, tmp_path)
    assert result.returncode == 0, result.stderr


def test_deleted_required_lab_navigation_names_page_and_requirement(tmp_path):
    script = make_course(tmp_path)
    syllabus = tmp_path / "docs/syllabi/development.md"
    syllabus.write_text(syllabus.read_text().replace("[Manual lab](../../labs/research/lab.md)\n", ""))
    result = run(script, tmp_path)
    assert result.returncode != 0
    assert "README.md [required-lab]" in result.stderr
    assert "required page is not reachable: labs/research/lab.md" in result.stderr
    assert "docs/syllabi/development.md [manual-before-next]" in result.stderr


def test_reordered_prerequisite_names_source_and_requirement(tmp_path):
    script = make_course(tmp_path)
    syllabus = tmp_path / "docs/syllabi/development.md"
    syllabus.write_text(
        "# Development\n\n"
        "[Start](../../README.md)\n"
        "[Next lab](../../labs/research/next.md)\n"
        "[Manual lab](../../labs/research/lab.md)\n"
    )
    result = run(script, tmp_path)
    assert result.returncode != 0
    assert "docs/syllabi/development.md [manual-before-next]" in result.stderr
    assert "required steps are out of order" in result.stderr


def test_direct_lab_must_have_route_back(tmp_path):
    script = make_course(tmp_path)
    lab = tmp_path / "labs/research/lab.md"
    lab.write_text(lab.read_text().replace("[Development syllabus](../../docs/syllabi/development.md)", "Development syllabus"))
    result = run(script, tmp_path)
    assert result.returncode != 0
    assert "labs/research/lab.md [required-lab-return]" in result.stderr
    assert "no route back to README.md" in result.stderr


def test_review_summary_reports_added_removed_and_reordered_rules(tmp_path):
    script = make_course(tmp_path)
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "config", "user.email", "tests@example.com"], cwd=tmp_path, check=True)
    subprocess.run(["git", "config", "user.name", "Course tests"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
    subprocess.run(["git", "commit", "-qm", "baseline"], cwd=tmp_path, check=True)

    manifest_path = tmp_path / "tools/course_requirements.json"
    manifest = json.loads(manifest_path.read_text())
    rule = manifest["requirements"][0]
    rule["ordered_links"][0]["targets"].reverse()
    rule["required_links"].append(
        {"source": "labs/research/lab.md", "target": "labs/research/next.md"}
    )
    rule.pop("required_fragments")
    write_manifest(tmp_path, manifest)
    (tmp_path / "docs/syllabi/development.md").write_text(
        "# Development\n\n"
        "[Start](../../README.md)\n"
        "[Next lab](../../labs/research/next.md)\n"
        "[Manual lab](../../labs/research/lab.md)\n"
    )
    (tmp_path / "labs/research/lab.md").write_text(
        "# Manual lab\n\n[Development syllabus](../../docs/syllabi/development.md)\n"
        "[Next lab](next.md)\n"
    )
    summary = tmp_path / "summary.md"
    result = run(script, tmp_path, "--review-base", "HEAD", "--summary", summary)
    assert result.returncode == 0, result.stderr
    report = summary.read_text()
    assert "Added prerequisite/sign-off link" in report
    assert "Removed required sign-off fragment" in report
    assert "Reordered required steps" in report
