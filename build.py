#!/usr/bin/env python3
"""Check and package the Foundry skill.

    python3 build.py          # validates skills/foundry/ and writes foundry.zip
    python3 build.py --check  # validates only, writes nothing

skills/foundry/ is a standard Agent Skills folder (SKILL.md plus references/ and assets/),
so it installs as-is in Claude, ChatGPT, Codex and other tools that follow the standard.
foundry.zip is that folder zipped, for apps that take an upload.
"""

import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills" / "foundry"
PACKAGE = ROOT / "foundry.zip"


def frontmatter(text: str) -> dict:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise SystemExit("SKILL.md: missing frontmatter")
    fields, key = {}, None
    for line in m.group(1).splitlines():
        if re.match(r"^[a-z_-]+:", line):
            key, _, value = line.partition(":")
            fields[key] = value.strip()
        elif key:
            fields[key] = (fields[key] + " " + line.strip()).strip()
    fields["description"] = re.sub(r"^>-\s*", "", fields.get("description", ""))
    return fields


def validate() -> None:
    text = (SKILL / "SKILL.md").read_text()
    fm = frontmatter(text)
    problems = []
    if fm.get("name") != SKILL.name:
        problems.append(f"name '{fm.get('name')}' must match folder '{SKILL.name}'")
    desc = fm["description"]
    if not desc or len(desc) > 1024:
        problems.append(f"description is {len(desc)} chars (must be 1-1024)")
    if "<" in desc or ">" in desc:
        problems.append("description must not contain angle brackets")
    if "{{" in text:
        problems.append("unresolved {{placeholder}} in SKILL.md")
    for ref in sorted(set(re.findall(r"`((?:references|assets)/[\w.-]+)`", text))):
        if not (SKILL / ref).exists():
            problems.append(f"SKILL.md points to missing file {ref}")
    if problems:
        raise SystemExit("build failed:\n- " + "\n- ".join(problems))
    print(f"ok: name={fm['name']}, description={len(desc)} chars")


def package() -> None:
    if PACKAGE.exists():
        PACKAGE.unlink()
    with zipfile.ZipFile(PACKAGE, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(SKILL.rglob("*")):
            if f.is_file() and f.name != ".DS_Store":
                zf.write(f, f.relative_to(SKILL.parent))
    print(f"wrote {PACKAGE.name}")


if __name__ == "__main__":
    validate()
    if "--check" not in sys.argv:
        package()
