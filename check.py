"""Checks that every factory here is valid, can improve itself and has a README that fits it.

Usage: python check.py (needs superqode, which brings PyYAML)
"""

import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
OWN = ("vishnumg", "open-industries")

# What FACTORY_README.md asks for.
ROWS = ["You give", "You get", "It asks you", "It does alone", "It costs"]
HEADINGS = ["Start", "How it works", "Who does it", "Good to know", "Look closer"]
MOST_WORDS = 400
MOST_SURPRISES = 5


def settings(file: Path) -> dict:
    """The front matter of a worker, a scorer or an automation."""
    if not file.is_file():
        return {}
    return yaml.safe_load(file.read_text().split("---\n")[1]) or {}


def names_itself(repositories: list | None, **also: object) -> bool:
    return any(
        (entry.get("owner"), entry.get("name")) == OWN
        and all(entry.get(key) == value for key, value in also.items())
        for entry in repositories or []
    )


def problems(factory: Path) -> list[str]:
    """What this factory lacks to improve itself."""
    about = yaml.safe_load((factory / "factory.yaml").read_text())
    stages = about["blueprint"]["stages"]
    workers = {file.parent.name: settings(file) for file in factory.glob("workers/*/worker.md")}
    found = []

    improvers = [
        name
        for name, worker in workers.items()
        if worker.get("x-past-tasks") is True and worker.get("x-comparisons") == "run"
    ]
    rounds = [name for name, stage in stages.items() if stage.get("worker") in improvers]
    if not rounds:
        return ["no stage whose worker has x-past-tasks: true and x-comparisons: run"]
    if not all(names_itself(workers[name].get("requiredRepos")) for name in improvers):
        found.append("the improve worker does not require this repository")
    if not names_itself(about.get("repositories"), deferred=True):
        found.append("factory.yaml does not list this repository as deferred")

    scorers = [settings(file) for file in factory.glob("scorers/*/scorer.md")]
    if not any(scorer.get("scopeMode") == "task" for scorer in scorers):
        found.append("no scorer judges the whole task (scopeMode: task)")

    scheduled = [settings(file) for file in factory.glob("automations/*/automation.md")]
    if not any(
        entry.get("stage") in rounds
        and any(trigger.get("provider") == "schedule" for trigger in entry.get("triggers") or [])
        for entry in scheduled
    ):
        found.append("no automation starts the improve stage on a schedule")

    for name in rounds:
        to = stages[name]["to"]
        following = [to] if isinstance(to, str) else [edge["stage"] for edge in to]
        judges = [
            stages[stage]["worker"]
            for stage in following
            if stage in stages
            and stages[stage]["worker"] not in improvers
            and workers[stages[stage]["worker"]].get("x-comparisons") == "read"
        ]
        if not judges:
            found.append(f"{name} does not lead to a reviewer with x-comparisons: read")
        for judge in judges:
            text = (factory / "workers" / judge / "worker.md").read_text()
            if f"git rev-parse <head commit>:{factory.name}`" not in text:
                found.append(f"{judge} does not check that {factory.name}/ is what was compared")
    return found


def arrows(diagram: str) -> set[tuple[str, str]]:
    """The arrows of a Mermaid flowchart, as pairs of node names."""
    node = r"([a-z][\w-]*?)"
    # Labels go first: what a node or an arrow says can hold any character.
    bare = re.sub(r'\(\[.*?\]\)|\{\{.*?\}\}|\[\(.*?\)\]|\[".*?"\]|\|.*?\|', "", diagram)
    return set(re.findall(rf"^ *{node} <?(?:-->|-\.->) ?{node}$", bare, flags=re.MULTILINE))


def diagram_problems(factory: Path, blueprint: dict, way: str, team: str) -> list[str]:
    """Where the diagrams show something else than the factory does."""
    stages = blueprint["stages"]
    first = blueprint["start"]["to"]
    routes = {("start", first)}
    for name, stage in stages.items():
        to = stage["to"]
        routes |= {(name, to)} if isinstance(to, str) else {(name, edge["stage"]) for edge in to}
    reached = {to for _, to in routes}
    gates = {gate: name for name, stage in stages.items() for gate in stage.get("gates") or {}}

    drawn = arrows(way)
    nodes = {node for arrow in drawn for node in arrow}
    # A stage that nothing leads to is started by an automation, not by a request.
    expected = {"start", "done", *gates} | {name for name in stages if name in reached}
    found = [f"README: the first diagram lacks {name}" for name in sorted(expected - nodes)]
    for start, to in sorted(drawn):
        # A gate belongs to its stage: what leaves the gate leaves the stage.
        pair = (gates.get(start, start), gates.get(to, to))
        if to != "done" and pair[0] != pair[1] and pair not in routes:
            found.append(f"README: the first diagram shows {start} to {to}, which is no route")

    workers = {file.parent.name for file in factory.glob("workers/*/worker.md")}
    shown = {to for start, to in arrows(team) if start == "foreman"} | {"foreman"}
    if shown != workers:
        wrong = ", ".join(sorted(shown ^ workers))
        found.append(f"README: the second diagram and workers/ differ: {wrong}")
    return found


def readme_problems(factory: Path) -> list[str]:
    """Where this factory's README leaves the standard or no longer fits the factory."""
    file = factory / "README.md"
    if not file.is_file():
        return ["no README.md"]
    text = file.read_text()
    about = yaml.safe_load((factory / "factory.yaml").read_text())
    stages = about["blueprint"]["stages"]
    found = []

    if text.splitlines()[:1] != [f"# {factory.name}"]:
        found.append(f"README: the title is not {factory.name}")
    # Examples and diagrams may hold lines that look like headings.
    prose = re.sub(r"^```.*?^```$", "", text, flags=re.MULTILINE | re.DOTALL)
    diagrams = re.findall(r"^```mermaid\n(.*?)^```$", text, flags=re.MULTILINE | re.DOTALL)
    parts = re.split(r"^## (.+)\n", prose, flags=re.MULTILINE)
    sections = dict(zip(parts[1::2], parts[2::2]))
    if parts[1::2] not in (HEADINGS, [*HEADINGS, "Credits"]):
        return [*found, f"README: its headings are not {', '.join(HEADINGS)}"]
    if re.findall(r"^\| \*\*(.+?)\*\* \|", parts[0], flags=re.MULTILINE) != ROWS:
        found.append(f"README: the rows of its table are not {', '.join(ROWS)}")

    # Credits can be owed, so they do not count. An address is not a word to read.
    counted = re.sub(r"\]\([^)]*\)", "]", text.split("\n## Credits\n")[0])
    counted = re.sub(r"^```mermaid\n.*?^```$", "", counted, flags=re.MULTILINE | re.DOTALL)
    words = len(re.findall(r"[^\W_][\w'.,$-]*", counted))
    if words > MOST_WORDS:
        found.append(f"README: {words} words, more than {MOST_WORDS}")
    if len(re.findall(r"^- ", sections["Good to know"], flags=re.MULTILINE)) > MOST_SURPRISES:
        found.append(f"README: more than {MOST_SURPRISES} points in Good to know")

    how = sections["How it works"]
    shown = set(re.findall(r"\*\*`(.+?)`\*\*", how))
    if shown != set(stages):
        wrong = ", ".join(sorted(shown ^ set(stages)))
        found.append(f"README: How it works and factory.yaml differ in stages: {wrong}")
    for stage in stages.values():
        found += [
            f"README: How it works does not name the gate {gate}"
            for gate in stage.get("gates") or {}
            if f"`{gate}`" not in how
        ]
    if len(diagrams) == 2:
        found += diagram_problems(factory, about["blueprint"], *diagrams)
    else:
        found.append("README: it needs two diagrams, of the way of a request and of the workers")
    found += [
        f"README: Start does not name the secret {secret}"
        for secret in about.get("secrets") or []
        if f"`{secret}`" not in sections["Start"]
    ]
    for link in re.findall(r"\]\(([^)#]+)", prose):
        if "://" not in link and not (factory / link).exists():
            found.append(f"README: {link} does not exist")
    return found


def main() -> int:
    failed = False
    for file in sorted(ROOT.glob("*/factory.yaml")):
        factory = file.parent
        command = [sys.executable, "-m", "superqode.ofs", "validate", str(factory)]
        done = subprocess.run(command, capture_output=True, text=True, check=False)
        found = [(done.stdout + done.stderr).strip()] if done.returncode else []
        if not found:
            found = problems(factory) + readme_problems(factory)
        print(f"{factory.name}: {'; '.join(found) or 'OK'}")
        failed = failed or bool(found)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
