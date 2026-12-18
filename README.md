# Foundry: from finished study to wider use

Foundry is an agent skill that turns Claude (or ChatGPT/Codex) into a coach for research teams
taking software from a finished study to wider use: an **effectiveness trial**, a **general
rollout** as a standard intervention, or a **public service**. It adapts the NSF I-Corps
customer-discovery method to translation, where the "customers" are the people who would adopt,
run, use and fund the software after the study ends.

It's a standard [Agent Skills](https://agentskills.io) folder, so the same files work in Claude,
ChatGPT, Codex, Cursor, GitHub Copilot, Gemini CLI and other tools that follow the standard.

## Get started

**Easiest: start from a link.** These open a new chat with a setup prompt already typed in. Press
send and the assistant reads the skill from this repo, installs it if the app allows, and starts
the first session. Web access needs to be on.

- [Start in Claude](https://claude.ai/new?q=Please%20set%20me%20up%20with%20Foundry%2C%20a%20free%20coaching%20skill%20from%20S%C3%BCr%20Haus%20for%20taking%20research%20software%20from%20a%20finished%20study%20to%20wider%20use.%20Read%20the%20skill%20at%20https%3A%2F%2Fgithub.com%2FSur-Haus%2Ffoundry%2Ftree%2Fmain%2Fskills%2Ffoundry%2C%20starting%20with%20SKILL.md%20%28raw%3A%20https%3A%2F%2Fraw.githubusercontent.com%2FSur-Haus%2Ffoundry%2Fmain%2Fskills%2Ffoundry%2FSKILL.md%29%20and%20the%20reference%20files%20it%20points%20to.%20If%20this%20app%20lets%20you%20save%20or%20install%20skills%2C%20set%20it%20up%20as%20a%20skill%20for%20me.%20If%20it%20doesn%27t%2C%20tell%20me%20the%20simplest%20way%20to%20keep%20using%20it%20here.%20Then%20start%20Foundry%27s%20first%20session%20with%20me.)
- [Start in the Claude desktop app](claude://claude.ai/new?q=Please%20set%20me%20up%20with%20Foundry%2C%20a%20free%20coaching%20skill%20from%20S%C3%BCr%20Haus%20for%20taking%20research%20software%20from%20a%20finished%20study%20to%20wider%20use.%20Read%20the%20skill%20at%20https%3A%2F%2Fgithub.com%2FSur-Haus%2Ffoundry%2Ftree%2Fmain%2Fskills%2Ffoundry%2C%20starting%20with%20SKILL.md%20%28raw%3A%20https%3A%2F%2Fraw.githubusercontent.com%2FSur-Haus%2Ffoundry%2Fmain%2Fskills%2Ffoundry%2FSKILL.md%29%20and%20the%20reference%20files%20it%20points%20to.%20If%20this%20app%20lets%20you%20save%20or%20install%20skills%2C%20set%20it%20up%20as%20a%20skill%20for%20me.%20If%20it%20doesn%27t%2C%20tell%20me%20the%20simplest%20way%20to%20keep%20using%20it%20here.%20Then%20start%20Foundry%27s%20first%20session%20with%20me.)
- [Start in ChatGPT](https://chatgpt.com/?q=Please%20set%20me%20up%20with%20Foundry%2C%20a%20free%20coaching%20skill%20from%20S%C3%BCr%20Haus%20for%20taking%20research%20software%20from%20a%20finished%20study%20to%20wider%20use.%20Read%20the%20skill%20at%20https%3A%2F%2Fgithub.com%2FSur-Haus%2Ffoundry%2Ftree%2Fmain%2Fskills%2Ffoundry%2C%20starting%20with%20SKILL.md%20%28raw%3A%20https%3A%2F%2Fraw.githubusercontent.com%2FSur-Haus%2Ffoundry%2Fmain%2Fskills%2Ffoundry%2FSKILL.md%29%20and%20the%20reference%20files%20it%20points%20to.%20If%20this%20app%20lets%20you%20save%20or%20install%20skills%2C%20set%20it%20up%20as%20a%20skill%20for%20me.%20If%20it%20doesn%27t%2C%20tell%20me%20the%20simplest%20way%20to%20keep%20using%20it%20here.%20Then%20start%20Foundry%27s%20first%20session%20with%20me.)

The prompt, if you'd rather paste it yourself:

> Please set me up with Foundry, a free coaching skill from Sür Haus for taking research software from a finished study to wider use. Read the skill at https://github.com/Sur-Haus/foundry/tree/main/skills/foundry, starting with SKILL.md (raw: https://raw.githubusercontent.com/Sur-Haus/foundry/main/skills/foundry/SKILL.md) and the reference files it points to. If this app lets you save or install skills, set it up as a skill for me. If it doesn't, tell me the simplest way to keep using it here. Then start Foundry's first session with me.

**Upload it.** Download [`foundry.zip`](foundry.zip).

- *Claude (web and desktop):* Plugins (or Customize → Skills) → Add → Upload, and choose the zip.
  "Create and edit files" must be on in Settings.
- *ChatGPT (Business, Enterprise, Edu):* Plugins → Skills → Create → Upload from your computer.
  Personal plans can't upload skills yet; use the link above instead.

**Coding agents (Claude Code, Codex, Cursor and others):**

```sh
npx skills add Sur-Haus/foundry
```

or copy `skills/foundry/` into `~/.claude/skills/` (Claude Code) or `~/.agents/skills/` (Codex).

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
- **Keeps a local workspace.** `FOUNDRY.md` with the Status block and open-loops register, a
  team-facing dashboard rebuilt from it, a README, and numbered milestone documents, so a new
  session picks up exactly where the last one left off.
- **Keeps the team on track between sessions.** With their OK, it ends each session with a short
  recap email and an all-day calendar check-in with a friendly, personal title (or an `.ics` file
  when no calendar is connected).
- **Optional partner updates.** If the team names a chair, mentor or collaborator, it drafts (never
  sends) short milestone updates.

## Repo layout

```
├── build.py                 # validates the skill and writes foundry.zip
├── foundry.zip              # the skill folder, zipped for upload (generated)
└── skills/foundry/          # the skill itself, in the standard layout
    ├── SKILL.md
    ├── agents/openai.yaml   # display name and $foundry prompt for Codex/ChatGPT
    ├── references/          # translation map, domain risk, interviews, next steps,
    │                        # software readiness, session wrap-up, partner updates
    └── assets/              # templates for FOUNDRY.md, DASHBOARD.md, README.md
```

## Building after edits

Edit `skills/foundry/`, then from the repo root:

```sh
python3 build.py           # checks name, description length, referenced files; writes foundry.zip
python3 build.py --check   # checks only
```

## Using it

Open an empty working folder and say "foundry", or just start talking about taking your study's
software further. Expect several sessions over two to four months; the real work, especially the
conversations with adopters, happens between them. Ask "where are we?" at any time.
