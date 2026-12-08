"""Validate approved course requirements and summarize changes for reviewers."""

import argparse
from collections import deque
import json
from pathlib import Path
import subprocess
from urllib.parse import unquote, urlsplit

from check_course_links import anchors, links

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = Path("tools/course_requirements.json")


def load_manifest(root):
    return json.loads((root / MANIFEST_PATH).read_text())


def manifest_target(target):
    """Return a repository-relative page and optional fragment from the manifest."""
    parsed = urlsplit(target)
    path = unquote(parsed.path).lstrip("/")
    fragment = unquote(parsed.fragment)
    return path + (f"#{fragment}" if fragment else "")


def page_links(root, source):
    """Yield (line, repository-relative target) for local links on one page."""
    source_path = root / source
    if not source_path.is_file():
        return
    for number, target in links(source_path):
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc:
            continue
        relative = unquote(parsed.path)
        if relative.startswith("/"):
            destination = (root / relative.lstrip("/")).resolve()
        elif relative:
            destination = (source_path.parent / relative).resolve()
        else:
            destination = source_path.resolve()
        if not destination.is_relative_to(root):
            continue
        normalized = destination.relative_to(root).as_posix()
        fragment = unquote(parsed.fragment)
        yield number, normalized + (f"#{fragment}" if fragment else "")


def reachable(root, start, target):
    """Whether a trainee can follow repository-local Markdown links to target."""
    queue = deque([start])
    seen = set()
    while queue:
        source = queue.popleft()
        if source == target:
            return True
        if source in seen or not (root / source).is_file():
            continue
        seen.add(source)
        for _, destination in page_links(root, source):
            page = destination.split("#", 1)[0]
            if page.endswith(".md") and page not in seen:
                queue.append(page)
    return False


def requirement_error(source, requirement, detail):
    return f"{source} [{requirement['id']}]: {detail} — {requirement['title']}"


def check(root=ROOT):
    """Return validation errors and the number of enforced rules."""
    manifest = load_manifest(root)
    errors = []
    entrypoint = manifest["entrypoint"]
    return_target = manifest["return_target"]

    for kind, pages in manifest["required_pages"].items():
        singular = kind.rstrip("i") + "us" if kind == "syllabi" else kind.rstrip("s")
        for page in pages:
            if not (root / page).is_file():
                errors.append(f"{entrypoint} [required-{singular}]: missing page: {page}")
                continue
            if not reachable(root, entrypoint, page):
                errors.append(
                    f"{entrypoint} [required-{singular}]: required page is not reachable: {page}"
                )
            if kind == "labs" and not reachable(root, page, return_target):
                errors.append(
                    f"{page} [required-lab-return]: no route back to {return_target} "
                    "from this direct lab link"
                )

    for requirement in manifest["requirements"]:
        authoritative_page = requirement["authoritative_page"]
        if not (root / authoritative_page).is_file():
            errors.append(
                requirement_error(authoritative_page, requirement, "authoritative page is missing")
            )

        for rule in requirement.get("required_links", []):
            source = rule["source"]
            target = manifest_target(rule["target"])
            destinations = {destination for _, destination in page_links(root, source)}
            if target not in destinations:
                errors.append(
                    requirement_error(source, requirement, f"missing required link to {target}")
                )

        for rule in requirement.get("required_fragments", []):
            source = rule["source"]
            fragment = rule["fragment"]
            path = root / source
            if not path.is_file() or fragment not in anchors(path):
                errors.append(
                    requirement_error(source, requirement, f"missing required fragment #{fragment}")
                )

        for rule in requirement.get("ordered_links", []):
            source = rule["source"]
            targets = [manifest_target(target) for target in rule["targets"]]
            positions = {}
            for number, destination in page_links(root, source):
                for target in targets:
                    matches = destination == target or (
                        "#" not in target and destination.split("#", 1)[0] == target
                    )
                    if matches and target not in positions:
                        positions[target] = number
            missing = [target for target in targets if target not in positions]
            if missing:
                errors.append(
                    requirement_error(source, requirement, f"missing required steps: {', '.join(missing)}")
                )
                continue
            found = sorted(targets, key=positions.__getitem__)
            if found != targets:
                errors.append(
                    requirement_error(
                        source,
                        requirement,
                        "required steps are out of order; expected " + " -> ".join(targets),
                    )
                )

    return errors, len(manifest["requirements"])


def baseline_manifest(root, revision):
    revision_check = subprocess.run(
        ["git", "rev-parse", "--verify", f"{revision}^{{commit}}"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    if revision_check.returncode != 0:
        raise SystemExit(f"Cannot read review base {revision}: {revision_check.stderr.strip()}")
    result = subprocess.run(
        ["git", "show", f"{revision}:{MANIFEST_PATH.as_posix()}"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return {"required_pages": {}, "requirements": []}
    return json.loads(result.stdout)


def _ordered_steps(requirement):
    return {
        rule["source"]: [manifest_target(target) for target in rule["targets"]]
        for rule in requirement.get("ordered_links", [])
    }


def _required_links(requirement):
    return {
        (rule["source"], manifest_target(rule["target"]))
        for rule in requirement.get("required_links", [])
    }


def _required_fragments(requirement):
    return {
        (rule["source"], rule["fragment"])
        for rule in requirement.get("required_fragments", [])
    }


def diff_manifests(before, after):
    """Describe requirement, prerequisite, sign-off and ordering changes."""
    lines = []
    old_rules = {rule["id"]: rule for rule in before.get("requirements", [])}
    new_rules = {rule["id"]: rule for rule in after.get("requirements", [])}

    for requirement_id in sorted(new_rules.keys() - old_rules.keys()):
        lines.append(f"- **Added requirement** `{requirement_id}`: {new_rules[requirement_id]['title']}")
    for requirement_id in sorted(old_rules.keys() - new_rules.keys()):
        lines.append(f"- **Removed requirement** `{requirement_id}`: {old_rules[requirement_id]['title']}")

    for requirement_id in sorted(old_rules.keys() & new_rules.keys()):
        old = old_rules[requirement_id]
        new = new_rules[requirement_id]
        rule_lines = []
        for field in ("title", "change_type", "authoritative_page", "protects"):
            if old.get(field) != new.get(field):
                rule_lines.append(f"- Changed `{field}`; before: `{old.get(field)}`; now: `{new.get(field)}`")

        old_links, new_links = _required_links(old), _required_links(new)
        for source, target in sorted(new_links - old_links):
            rule_lines.append(f"- Added prerequisite/sign-off link: `{source}` -> `{target}`")
        for source, target in sorted(old_links - new_links):
            rule_lines.append(f"- Removed prerequisite/sign-off link: `{source}` -> `{target}`")

        old_fragments, new_fragments = _required_fragments(old), _required_fragments(new)
        for source, fragment in sorted(new_fragments - old_fragments):
            rule_lines.append(f"- Added required sign-off fragment: `{source}#{fragment}`")
        for source, fragment in sorted(old_fragments - new_fragments):
            rule_lines.append(f"- Removed required sign-off fragment: `{source}#{fragment}`")

        old_steps, new_steps = _ordered_steps(old), _ordered_steps(new)
        for source in sorted(old_steps.keys() | new_steps.keys()):
            previous = old_steps.get(source, [])
            current = new_steps.get(source, [])
            if previous == current:
                continue
            for target in current:
                if target not in previous:
                    rule_lines.append(f"- Added required step in `{source}`: `{target}`")
            for target in previous:
                if target not in current:
                    rule_lines.append(f"- Removed required step in `{source}`: `{target}`")
            old_common = [target for target in previous if target in current]
            new_common = [target for target in current if target in previous]
            if old_common != new_common:
                rule_lines.append(f"- **Reordered required steps** in `{source}`")
            rule_lines.append(f"  - Before: {' -> '.join(previous) or '(none)'}")
            rule_lines.append(f"  - Now: {' -> '.join(current) or '(none)'}")

        if rule_lines:
            lines.append(f"### `{requirement_id}`")
            lines.extend(rule_lines)

    old_pages = before.get("required_pages", {})
    new_pages = after.get("required_pages", {})
    for kind in sorted(old_pages.keys() | new_pages.keys()):
        previous = set(old_pages.get(kind, []))
        current = set(new_pages.get(kind, []))
        for page in sorted(current - previous):
            lines.append(f"- Added required {kind} page: `{page}`")
        for page in sorted(previous - current):
            lines.append(f"- Removed required {kind} page: `{page}`")
    return lines


def review_summary(root, manifest, errors, review_base=None):
    lines = ["## Approved course requirements", ""]
    if errors:
        lines.extend(["### Validation failures", ""])
        lines.extend(f"- {error}" for error in errors)
        lines.append("")
    else:
        lines.extend(["All approved requirements passed.", ""])

    if review_base:
        changes = diff_manifests(baseline_manifest(root, review_base), manifest)
        lines.extend(["### Changes from the PR base", ""])
        lines.extend(changes or ["No changes to the approved requirements manifest."])
        lines.append("")

    lines.extend(["### Protected workflows", ""])
    for requirement in manifest["requirements"]:
        lines.append(
            f"- `{requirement['id']}` ({requirement['authoritative_page']}): "
            f"{requirement['protects']}"
        )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review-base", help="Git revision used to summarize requirement changes")
    parser.add_argument("--summary", type=Path, help="Write Markdown review summary to this file")
    args = parser.parse_args()

    errors, count = check()
    if args.summary:
        args.summary.write_text(review_summary(ROOT, load_manifest(ROOT), errors, args.review_base))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Course requirements passed: {count} approved rules and all required page routes.")


if __name__ == "__main__":
    main()
