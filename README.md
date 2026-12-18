# Foundry: from finished study to wider use

Foundry is an agent skill that turns Claude (or ChatGPT/Codex) into a coach for research teams
taking software from a finished study to wider use: an **effectiveness trial**, a **general
rollout** as a standard intervention, or a **public service**. It adapts the NSF I-Corps
customer-discovery method to translation, where the "customers" are the people who would adopt,
run, use and fund the software after the study ends.

The same skill is packaged twice, built from one shared source:

| Package | Platform | Format |
|---|---|---|
| `foundry-claude.skill` | Claude (Claude Code, Claude desktop / Cowork) | Claude Agent Skill (zip) |
| `foundry-codex-skill.zip` | OpenAI Codex / ChatGPT | Codex skill (zip, with `agents/openai.yaml`) |

## What the skill does

- **Starts with a friendly first session.** One question at a time about the team, the study and
  the software; reads the paper or protocol instead of quizzing; sets up the working folder once
  there's something worth saving; and ends with a shareable translation snapshot.
- **Runs six evidence-gated milestones**: translation map (what the study proved versus what wider
  use assumes), adopter and value hypotheses, stakeholder interview plan, getting out of the lab,
  choosing the path, and the smallest next step. A gate passes only on new evidence, after a
  written self-check.
- **Keeps a top-level view.** A "conductor" keeps one Status block (path, milestone, stage, next
  action and owner, what it's waiting on, health), runs the same check at the start of every
  session (time since last session, anything stale, open loops), and applies a common-sense pass
  before setting any work.
- **Flags risk early.** A domain-risk scan covers device regulation, HIPAA, research versus
  quality improvement, public-sector security and accessibility review, university ownership and
  duty of care. A software-readiness checklist asks whether the code can run without the study
  team.
- **Keeps a local workspace.** A context file with the Status block and open-loops register, a
  team-facing dashboard rebuilt from it, a README, and numbered milestone documents, so a new
  session picks up exactly where the last one left off.
- **Optional partner updates.** If the team names a chair, mentor or collaborator, it drafts (never
  sends) short milestone updates.

## Repo layout

```
├── build.py                      # builds both packages from src/foundry/
├── foundry-claude.skill          # packaged Claude build (zip, generated)
├── foundry-codex-skill.zip       # packaged Codex build (zip, generated)
├── platforms/
│   └── codex/agents/openai.yaml  # files added only to the Codex build
└── src/foundry/                  # the one shared source
    ├── SKILL.md
    ├── references/
    │   ├── assumption-elements.md  # translation-map building blocks
    │   ├── domain-risk.md          # regulatory and sensitive-domain screen
    │   ├── interview-craft.md      # non-leading stakeholder conversations
    │   ├── next-step-options.md    # Milestone 6 menu (pilot, hybrid trial, release, …)
    │   ├── software-readiness.md   # can the code run without the study team?
    │   └── partner-updates.md      # optional accountability-partner drafts
    └── assets/
        ├── context-template.md        # becomes CLAUDE.md / FOUNDRY.md in the team's folder
        ├── dashboard-template.md
        └── workspace-README-template.md
```

## How the two builds differ

Only in platform plumbing, all defined in `PLATFORMS` in `build.py`:

- **Context file name**: `CLAUDE.md` (auto-loaded by Claude Code / Cowork) vs `FOUNDRY.md` (read
  explicitly by Codex).
- **Description and invocation**: the Codex build also registers `$foundry` via
  `agents/openai.yaml`.
- **Platform wording**: folder setup and the AI-prototype option name.

Shared text marks these spots with `{{KEY}}`. The build fails on any unresolved or unknown key and
on a description over 1,024 characters, so the builds can't drift apart.

## Building after edits

Edit `src/foundry/` (and `build.py` for platform differences), then from the repo root:

```sh
python3 build.py           # rebuilds both packages (unpacked copies land in build/, git-ignored)
python3 build.py --check   # verify only, writes nothing
```

## Installing

**Claude desktop / claude.ai (Cowork):** upload `foundry-claude.skill` under
Settings → Capabilities → Skills.

**Claude Code:** unzip the package into your skills directory:

```sh
unzip foundry-claude.skill -d ~/.claude/skills/        # personal
# or, per project:
unzip foundry-claude.skill -d <project>/.claude/skills/
```

**Codex / ChatGPT:** unzip `foundry-codex-skill.zip` into your Codex skills directory (e.g.
`~/.codex/skills/`). Invoke it with `$foundry`.

## Using it

Open an empty working folder and say "foundry", or just start talking about taking your study's
software further. Expect a few sessions over a few weeks; the real work, especially the
conversations with adopters, happens between them. Ask "where are we?" at any time.
