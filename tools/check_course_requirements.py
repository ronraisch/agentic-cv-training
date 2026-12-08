"""Check required trainee routes, prerequisite links and mentor sign-offs."""

import argparse
from collections import defaultdict
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path
import tomllib

from check_course_links import HEADING, ROOT, course_markdown, heading_slug, links, local_target
from check_course_links import markdown_lines
from check_reading import Page


MANIFEST = Path(".github/course-requirements.toml")


@cache
def section(path, fragment):
    """Return the prose lines under the heading, including its subsections."""
    current_level = None
    body = []
    for number, line in markdown_lines(path, include_navigation=False):
        heading = HEADING.match(line)
        if heading:
            level = len(line.strip().split(maxsplit=1)[0])
            if current_level is not None and level <= current_level:
                break
            if current_level is None:
                page = Page()
                page.feed(line)
                if fragment in page.ids or fragment == heading_slug(heading[1]):
                    current_level = level
                    continue
        if current_level is not None:
            body.append((number, line))
    return body


def reachable(graph, start):
    visited = set()
    pending = [start]
    while pending:
        page = pending.pop()
        if page not in visited:
            visited.add(page)
            pending.extend(graph[page] - visited)
    return visited


@dataclass
class Snapshot:
    targets: dict = field(default_factory=dict)
    routes: dict = field(default_factory=dict)
    prerequisites: set = field(default_factory=set)
    signoffs: dict = field(default_factory=dict)
    errors: list = field(default_factory=list)


def inspect(root, *, baseline=False):
    snapshot = Snapshot()
    if baseline and not (root / MANIFEST).exists():
        return snapshot

    with (root / MANIFEST).open("rb") as stream:
        config = tomllib.load(stream)

    graph = defaultdict(set)
    incoming = defaultdict(set)
    targets_by_page = {}
    paths = {path for path in course_markdown(root) if path.is_file()}
    for path in paths:
        targets_by_page[path] = [
            (number, target)
            for number, link in links(path)
            if (target := local_target(root, path, link)) is not None
        ]
        for _, (destination, _) in targets_by_page[path]:
            if destination in paths:
                graph[path].add(destination)
                incoming[destination].add(path)

    readme = root / "README.md"
    from_readme = reachable(graph, readme)
    back_to_readme = reachable(incoming, readme)

    def locate(address, context):
        target = local_target(root, readme, address)
        if target is None or target[0] not in paths:
            snapshot.errors.append(f"{address}: {context} has no course Markdown page")
            return None
        path, fragment = target
        if fragment and not any(line.strip() for _, line in section(path, fragment)):
            snapshot.errors.append(f"{address}: {context} has no section with instructions")
            return None
        return target

    def section_targets(target):
        if target is None:
            return []
        path, fragment = target
        lines = section(path, fragment) if fragment else markdown_lines(
            path, include_navigation=False
        )
        numbers = {number for number, _ in lines}
        return [destination for number, destination in targets_by_page[path] if number in numbers]

    addresses = config["steps"]
    snapshot.targets = addresses
    steps = {}
    for step, address in addresses.items():
        target = steps[step] = locate(address, step)
        if target is None:
            continue
        path, _ = target
        if path not in from_readme:
            snapshot.errors.append(f"{address}: {step} is unreachable from README.md")
        if path not in back_to_readme:
            snapshot.errors.append(f"{address}: {step} has no route back to README.md")

    for name, route in config["routes"].items():
        address = route["section"]
        expected = route["steps"]
        exact = {steps[step]: step for step in expected if steps[step] is not None}
        observed = []
        for target in section_targets(locate(address, name)):
            step = exact.get(target) or exact.get((target[0], ""))
            if step and step not in observed:
                observed.append(step)
        snapshot.routes[name] = observed
        for step in expected:
            if step not in observed:
                snapshot.errors.append(f"{address}: {name} is missing {step} ({addresses[step]})")
        ordered = [step for step in expected if step in observed]
        if observed != ordered:
            snapshot.errors.append(
                f"{address}: {name} has steps out of order. "
                f"Expected {' → '.join(ordered)}. Found {' → '.join(observed)}."
            )

    for step, prerequisites in config["prerequisites"].items():
        target = steps[step]
        destinations = section_targets(target)
        for prerequisite in prerequisites:
            prior_target = steps[prerequisite]
            if prior_target and prior_target in destinations:
                if target[0] != prior_target[0] or (
                    prior_target[1] and target[1]
                    and section(*prior_target)[0][0] < section(*target)[0][0]
                ):
                    snapshot.prerequisites.add((step, prerequisite))
                    continue
            snapshot.errors.append(
                f"{addresses[step]}: {step} must follow and link to "
                f"{prerequisite} ({addresses[prerequisite]})"
            )

    for step in config["signoffs"]:
        target = steps[step]
        if target:
            snapshot.signoffs[step] = " ".join(
                " ".join(line for _, line in section(*target)).split()
            )
    return snapshot


def changes(before, after):
    """Describe the observed routes and gates, even when the candidate fails validation."""
    for step in sorted(after.targets.keys() - before.targets.keys()):
        yield f"Added step: {step} ({after.targets[step]})"
    for step in sorted(before.targets.keys() - after.targets.keys()):
        yield f"Removed step: {step} ({before.targets[step]})"
    for step in sorted(before.targets.keys() & after.targets.keys()):
        if before.targets[step] != after.targets[step]:
            yield f"Moved step: {step} from {before.targets[step]} to {after.targets[step]}"
    for route in sorted(before.routes.keys() | after.routes.keys()):
        old = before.routes.get(route, [])
        new = after.routes.get(route, [])
        if old != new:
            yield f"{route}: {' → '.join(old) or '(empty)'} → **{' → '.join(new) or '(empty)'}**"
    for step, prerequisite in sorted(after.prerequisites - before.prerequisites):
        yield f"Added prerequisite: {step} follows {prerequisite}"
    for step, prerequisite in sorted(before.prerequisites - after.prerequisites):
        yield f"Removed prerequisite: {step} follows {prerequisite}"
    for step in sorted(before.signoffs.keys() | after.signoffs.keys()):
        if step not in before.signoffs:
            yield f"Added sign-off: {step}"
        elif step not in after.signoffs:
            yield f"Removed sign-off: {step}"
        elif before.signoffs[step] != after.signoffs[step]:
            yield f"Edited sign-off instructions: {step} ({after.targets[step]})"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, help="Checkout to compare with the current tree")
    parser.add_argument("--summary", type=Path, help="Append a Markdown report to this file")
    args = parser.parse_args()
    try:
        current = inspect(ROOT)
        baseline = inspect(args.baseline.resolve(), baseline=True) if args.baseline else None
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise SystemExit(f"{MANIFEST}: {error}") from error

    if baseline is not None:
        entries = list(changes(baseline, current))
        lines = ["## Course requirements", "", *[f"- {entry}" for entry in entries]]
        if not entries:
            lines.append("Required steps, routes, prerequisites and sign-offs match the base.")
        if current.errors:
            lines += ["", "Validation failures", "", *[f"- {error}" for error in current.errors]]
        report = "\n".join(lines) + "\n"
        if args.summary:
            with args.summary.open("a", encoding="utf-8") as stream:
                stream.write(report)
        else:
            print(report)

    if current.errors:
        raise SystemExit("\n".join(current.errors))
    print(f"Course requirements passed: {len(current.targets)} steps, {len(current.routes)} routes.")


if __name__ == "__main__":
    main()
