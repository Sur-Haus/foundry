#!/usr/bin/env python3
"""Build both Foundry packages from the one shared source in src/foundry/.

    python3 build.py          # writes foundry-claude.skill and foundry-codex-skill.zip
    python3 build.py --check  # builds into a temp dir and fails if anything is unresolved

Platform differences live only in PLATFORMS below and in platforms/<name>/ (extra files
copied into that build). Shared text marks a platform-specific spot with {{KEY}}; the
build fails if any {{KEY}} is left unresolved, so the two builds cannot drift apart.
"""

import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src" / "foundry"

SHARED_DESCRIPTION = (
    "Guides a research team taking software from a finished study to wider use: an "
    "effectiveness trial, a general rollout as a standard intervention, or a public service. "
    "Runs a short, evidence-gated discovery process adapted from NSF I-Corps: a translation map "
    "of what the study proved versus what wider use assumes, adopter and value hypotheses, "
    "stakeholder interviews, a path decision, and the smallest next step. Coaches warmly, one "
    "step at a time; keeps one status view across sessions in a local working folder; advances "
    "only on new evidence; and flags regulatory, data, and software-readiness risk early. Use "
    "when someone wants to take a study app, digital intervention, research tool, or trial "
    "software beyond the original study, plan an effectiveness or implementation trial, find a "
    "health system, agency, or partner to adopt research software, or keep it alive after the "
    "grant ends."
)

PLATFORMS = {
    "claude": {
        "package": "foundry-claude.skill",
        "vars": {
            "DESCRIPTION": SHARED_DESCRIPTION
            + ' Also use whenever the user mentions "foundry" or "the Foundry".',
            "CONTEXT_FILE": "CLAUDE.md",
            "PLATFORM": "Claude",
            "AI_PROTOTYPE": "Claude Skill",
            "FOLDER_SETUP": (
                "In Cowork, connect a folder; in Claude Code or the desktop app, open the "
                "folder as the working directory."
            ),
            "CONTEXT_AUTOLOAD": (
                "Cowork and Claude Code load a `CLAUDE.md` in the working folder automatically; "
                "still read its Status block deliberately at the start of every session."
            ),
        },
    },
    "codex": {
        "package": "foundry-codex-skill.zip",
        "vars": {
            "DESCRIPTION": SHARED_DESCRIPTION
            + " Also use whenever the user mentions Foundry, the Foundry, or $foundry.",
            "CONTEXT_FILE": "FOUNDRY.md",
            "PLATFORM": "Codex",
            "AI_PROTOTYPE": "Codex Skill",
            "FOLDER_SETUP": (
                "In the Codex desktop app, open or connect the folder as the workspace; in the "
                "Codex CLI, start the session from that directory."
            ),
            "CONTEXT_AUTOLOAD": (
                "Codex does not load `FOUNDRY.md` on its own; read it explicitly at the start of "
                "every session."
            ),
        },
    },
}

PLACEHOLDER = re.compile(r"\{\{([A-Z_]+)\}\}")


def render(text: str, variables: dict, where: str) -> str:
    def sub(match):
        key = match.group(1)
        if key not in variables:
            raise SystemExit(f"{where}: unknown placeholder {{{{{key}}}}}")
        return variables[key]

    return PLACEHOLDER.sub(sub, text)


def build(name: str, spec: dict, out_dir: Path) -> Path:
    stage = out_dir / name / "foundry"
    if stage.exists():
        shutil.rmtree(stage)
    for src in sorted(SRC.rglob("*")):
        if src.is_dir() or src.name == ".DS_Store":
            continue
        dest = stage / src.relative_to(SRC)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render(src.read_text(), spec["vars"], str(src.relative_to(ROOT))))
    extra = ROOT / "platforms" / name
    if extra.exists():
        for src in sorted(extra.rglob("*")):
            if src.is_file() and src.name != ".DS_Store":
                dest = stage / src.relative_to(extra)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dest)

    description = spec["vars"]["DESCRIPTION"]
    if len(description) > 1024:
        raise SystemExit(f"{name}: description is {len(description)} chars (limit 1024)")

    package = out_dir / spec["package"]
    if package.exists():
        package.unlink()
    with zipfile.ZipFile(package, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(stage.rglob("*")):
            if f.is_file():
                zf.write(f, f.relative_to(stage.parent))
    return package


def main() -> None:
    check = "--check" in sys.argv
    if check:
        out = Path(tempfile.mkdtemp(prefix="foundry-build-"))
    else:
        out = ROOT / "build"
    for name, spec in PLATFORMS.items():
        package = build(name, spec, out)
        if not check:
            shutil.copyfile(package, ROOT / spec["package"])
        print(f"{name}: ok -> {spec['package']}")
    if check:
        shutil.rmtree(out)


if __name__ == "__main__":
    main()
