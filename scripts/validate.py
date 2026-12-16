#!/usr/bin/env python3
"""Structural checks for the skills in this repository. Standard library only.

Usage: python3 scripts/validate.py [skill_dir ...]
With no arguments, every folder under skills/ is checked, plus marketplace.json.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_DESCRIPTION = 1024
MAX_NAME = 64
MAX_LINES = 300


def parse_frontmatter(text):
    """Return (fields, error). Accepts only one-line `key: value` fields."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return {}, "first line must be '---'"
    if "---" not in lines[1:]:
        return {}, "frontmatter is never closed with '---'"
    fields = {}
    for line in lines[1 : lines.index("---", 1)]:
        if not line.strip():
            continue
        match = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if not match:
            return fields, f"not a one-line 'key: value' field: {line[:60]!r}"
        key, value = match.group(1), match.group(2).strip()
        if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        elif ": " in value or " #" in value or value[:1] in "[{&*!|>%@`\"'":
            return fields, f"{key}: value is not safe unquoted YAML (has ': ' or ' #', or a special first character)"
        fields[key] = value
    return fields, None


def check_skill(skill_dir):
    """Yield (passed, message) for each check on one skill folder."""
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        yield False, "SKILL.md exists"
        return
    text = skill_md.read_text(encoding="utf-8")
    fields, error = parse_frontmatter(text)
    yield error is None, "frontmatter parses" + (f": {error}" if error else "")

    name = fields.get("name", "")
    yield bool(name), "frontmatter has name"
    yield bool(re.fullmatch(r"[a-z]+(-[a-z]+)*", name)) and len(name) <= MAX_NAME, (
        f"name uses only lowercase letters and hyphens: {name!r}"
    )
    yield name == skill_dir.name, f"name matches folder: {name!r} / {skill_dir.name!r}"

    description = fields.get("description", "")
    yield bool(description), "frontmatter has description"
    yield len(description) <= MAX_DESCRIPTION, (
        f"description length {len(description)} <= {MAX_DESCRIPTION}"
    )
    yield not re.search(r"[<>]", description), "description has no angle brackets"

    count = len(text.splitlines())
    yield count <= MAX_LINES, f"SKILL.md length {count} <= {MAX_LINES} lines"

    mentioned = set(re.findall(r"references/[\w./-]+\.md", text))
    yield bool(mentioned), "SKILL.md points to reference files"
    for ref in sorted(mentioned):
        yield (skill_dir / ref).is_file(), f"referenced file exists: {ref}"
    for path in sorted((skill_dir / "references").glob("*.md")):
        ref = f"references/{path.name}"
        yield ref in mentioned, f"reference file is mentioned in SKILL.md: {ref}"


def check_marketplace(path):
    """Yield checks that the marketplace lists real skill folders."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        plugins = data["plugins"]
        ok = bool(data["name"] and data["owner"]["name"] and plugins)
    except (ValueError, KeyError, TypeError) as exc:
        yield False, f"marketplace.json is valid: {exc!r}"
        return
    yield ok, "marketplace.json has name, owner and plugins"
    for plugin in plugins:
        for skill in plugin.get("skills", []):
            target = ROOT / plugin["source"] / skill / "SKILL.md"
            yield target.is_file(), f"marketplace skill path exists: {skill}"


def main(argv):
    if argv:
        skills = [Path(arg).resolve() for arg in argv]
    else:
        skills = sorted(p for p in (ROOT / "skills").glob("*") if p.is_dir())
    groups = [(d.name, check_skill(d)) for d in skills]
    marketplace = ROOT / ".claude-plugin" / "marketplace.json"
    if not argv and marketplace.is_file():
        groups.append(("marketplace", check_marketplace(marketplace)))

    failures = 0 if skills else 1
    if not skills:
        print("FAIL  no skill folders found")
    for title, checks in groups:
        print(f"\n{title}")
        for passed, message in checks:
            print(f"  {'ok  ' if passed else 'FAIL'}  {message}")
            failures += not passed
    print(f"\n{'All checks passed' if not failures else f'{failures} check(s) failed'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
