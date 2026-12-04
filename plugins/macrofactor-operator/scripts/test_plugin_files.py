"""The plugin's own files load and keep to the house rules.

- every skill frontmatter is valid YAML with a name and a description;
- the skill is a thin adapter: it points at the harness-neutral brief and holds no procedure of its own;
- every reference a file names exists;
- no Notion-style ID and no personal path anywhere (the staging repo is public).
"""
import glob
import json
import os
import re

import pytest

yaml = pytest.importorskip("yaml")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = sorted(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md")))
TEXTS = sorted(p for p in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True)
               if os.path.isfile(p) and p.endswith((".md", ".py", ".json")) and "__pycache__" not in p)


def frontmatter(path):
    text = open(path, encoding="utf-8").read()
    assert text.startswith("---\n"), f"{path}: no frontmatter"
    head, sep, body = text[4:].partition("\n---\n")
    assert sep, f"{path}: frontmatter not closed"
    return yaml.safe_load(head), body


def test_one_skill():
    assert [os.path.basename(os.path.dirname(p)) for p in SKILLS] == ["macrofactor"]


@pytest.mark.parametrize("path", SKILLS, ids=lambda p: os.path.relpath(p, ROOT))
def test_skill_is_a_thin_adapter(path):
    fm, body = frontmatter(path)
    assert fm["name"] == "macrofactor"
    d = fm["description"]
    assert "Use when" in d and len(d) <= 400
    assert "import-food" in d            # names the skill it must not be confused with
    assert "references/briefs/operator.md" in body
    assert len(body.splitlines()) <= 60  # the procedure lives in the brief


def test_plugin_json():
    meta = json.load(open(os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8"))
    assert meta["name"] == "macrofactor-operator"
    assert meta["version"].count(".") == 2


REF_RE = re.compile(r"`((?:references|scripts|skills)/[\w./-]+\.(?:md|py|json))`")


def test_every_named_reference_exists():
    for p in TEXTS:
        if not p.endswith(".md"):
            continue
        for ref in REF_RE.findall(open(p, encoding="utf-8").read()):
            assert os.path.exists(os.path.join(ROOT, ref)), f"{os.path.relpath(p, ROOT)} names missing {ref}"


ID_RE = re.compile(r"\b[0-9a-f]{8}-?[0-9a-f]{4}-?[0-9a-f]{4}-?[0-9a-f]{4}-?[0-9a-f]{12}\b")
PERSONAL_RE = re.compile(r"C:\\\\Users|/c/Users/|@gmail\.com", re.I)


def test_no_id_or_personal_path():
    for p in TEXTS:
        if p == os.path.abspath(__file__):
            continue
        t = open(p, encoding="utf-8").read()
        assert not ID_RE.findall(t), f"{os.path.relpath(p, ROOT)} holds an ID"
        assert not PERSONAL_RE.findall(t), f"{os.path.relpath(p, ROOT)} holds a personal path"
