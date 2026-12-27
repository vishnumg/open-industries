"""The check that a factory's README keeps to FACTORY_README.md and fits its factory."""

import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT))

from check import readme_problems  # noqa: E402


@pytest.fixture
def factory(tmp_path):
    shutil.copy(ROOT / "RUNNING.md", tmp_path)
    return Path(shutil.copytree(ROOT / "software", tmp_path / "software"))


def change(file, old, new):
    text = file.read_text()
    assert old in text
    file.write_text(text.replace(old, new, 1))


def test_accepts_a_readme_that_fits(factory):
    assert readme_problems(factory) == []


@pytest.mark.parametrize(
    ("old", "new", "problem"),
    [
        ("# software", "# Software factory", "title"),
        ("## Good to know", "## Notes", "headings"),
        ("| **It does alone** |", "| **Alone** |", "rows"),
        ("**`merge`**", "**`ship`**", "stages: merge, ship"),
        ("plan-approval --> implement", "plan-approval --> merge", "plan-approval to merge"),
        ("    start([Your request]) --> triage\n", "", "lacks start"),
        ("foreman --> plan[", "foreman --> design[", "differ: design, plan"),
        ("```mermaid", "```mermaid\n```\n\n```mermaid", "two diagrams"),
        ("`try-it`", "a gate", "gate try-it"),
        ("Needs `GITHUB_TOKEN`", "Needs a token", "secret GITHUB_TOKEN"),
        ("(scorers/)", "(judges/)", "judges/ does not exist"),
        ("- **Approving", "- **One.**\n- **Approving", "more than 5 points"),
        ("## Start\n", "## Start\n" + "word " * 400, "words, more than 400"),
    ],
)
def test_finds(factory, old, new, problem):
    change(factory / "README.md", old, new)
    [found] = readme_problems(factory)
    assert problem in found


def test_finds_a_stage_that_the_readme_lacks(factory):
    change(factory / "factory.yaml", "    merge:\n", "    publish: {worker: review, to: handoff}\n    merge:\n")
    assert readme_problems(factory) == ["README: How it works and factory.yaml differ in stages: publish"]


def test_finds_a_missing_readme(factory):
    (factory / "README.md").unlink()
    assert readme_problems(factory) == ["no README.md"]
