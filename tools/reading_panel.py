"""Prepare blind reviewer assignments and score independent reports."""

import argparse
import json
from pathlib import Path

from check_source_reviews import evaluate

GUIDE = Path(__file__).resolve().parents[1] / "docs/decisions/illustrated-reading.md"


def prompt(source, section, goal, reviewer):
    guide = GUIDE.read_text()
    instructions = guide.split("### Reviewer instructions\n", 1)[1].split("\n### ", 1)[0]
    return f"""Review only this source and section as a first-time trainee.
Source: {source}
Section: {section}
Learning goal: {goal}

{instructions.strip()}

Record the visual teach-back first. If the article or essential visuals are
inaccessible, report the missing evidence and stop without scoring.
Otherwise return just one JSON object. Replace the placeholders with your
own findings. Use eight integer components in order, their sum as score,
and a JSON boolean for fit. Cite a specific example or figure and a limitation.

{{"reviewer":"{reviewer}","components":[],"score":0,"fit":false,"skim":"","evidence":""}}
"""


def score(folder, advanced=False):
    panel = [json.loads((folder / f"{key}.json").read_text()) for key in "ABC"]
    median, eligible = evaluate(panel)
    return dict(
        reviews=panel, median=median, passes_rubric=eligible and (not advanced or median >= 90)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare = commands.add_parser("prepare")
    prepare.add_argument("folder", type=Path)
    for option in ("source", "section", "goal"):
        prepare.add_argument("--" + option, required=True)
    assess = commands.add_parser("score")
    assess.add_argument("folder", type=Path)
    assess.add_argument("--advanced", action="store_true")
    args = parser.parse_args()
    if args.command == "prepare":
        args.folder.mkdir(parents=True, exist_ok=False)
        for key in "ABC":
            (args.folder / f"{key}.md").write_text(
                prompt(args.source, args.section, args.goal, key)
            )
    else:
        print(json.dumps(score(args.folder, args.advanced), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
