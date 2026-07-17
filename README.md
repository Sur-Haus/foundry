# Foundry — Founder Discovery Skill

Foundry is an agent skill that turns Claude (or ChatGPT/Codex) into a milestone-driven
customer-discovery coach for first-time founders. It adapts the NSF I-Corps / Steve Blank /
Lean Startup method into an abbreviated, guided path a founder can walk over days or weeks —
from a raw idea to an evidence-backed pivot-or-persevere decision.

The same skill is packaged twice, once per platform:

| Package | Platform | Format |
|---|---|---|
| `foundry-claude.skill` | Claude (Claude Code, Claude desktop / Cowork) | Claude Agent Skill (zip) |
| `foundry-codex-skill.zip` | OpenAI Codex / ChatGPT | Codex skill (zip, with `agents/openai.yaml`) |

## What the skill does

- **Runs a six-milestone discovery journey** — problem & assumption mapping, customer and
  value hypotheses, a non-leading interview plan, real-world interviews ("get out of the
  building"), evidence synthesis with an explicit pivot-or-persevere call, and a smallest-next-test
  solution hypothesis — with an optional consolidated summary at the end.
- **Gates on evidence, not enthusiasm.** Each milestone has a readiness gate, and the skill runs a
  written self-check before passing one. A founder can't talk their way through a gate; only new
  evidence moves the verdict.
- **Coaches like a mentor, not a cheerleader.** Every milestone is a homework loop: assignment →
  founder does the work (often away from the keyboard) → review, critique, and grade.
- **Flags regulatory and safety risk proactively.** A domain-risk scan (health data, money, minors,
  safety-critical systems, …) runs at onboarding and again as the customer segment sharpens; risks
  land on the assumption map by name and every later experiment is checked against them.
- **Maintains a persistent local workspace.** The founder's folder holds a rolling context file, a
  status tracker, a founder-facing dashboard, numbered per-milestone documents, and an enforced
  Open Loops / Untested Assumptions register — so a brand-new session picks up exactly where the
  last one left off and nothing gets silently dropped.
- **Keeps the mentor in the loop.** At every milestone completion it drafts (never sends) an update
  email to the founder's mentor or accountability partner.

## Repo layout

The extracted source of each package lives under `src/`, in a folder named after the archive it
builds, so changes are reviewable as plain diffs:

```
├── foundry-claude.skill          # packaged Claude build (zip)
├── foundry-codex-skill.zip       # packaged Codex build (zip)
└── src/
    ├── foundry-claude.skill/     # source of the Claude build
    │   └── foundry/…
    └── foundry-codex-skill.zip/  # source of the Codex build
        └── foundry/…
```

## What's inside each package

```
foundry/
├── SKILL.md                          # the skill itself — philosophy, session loop, milestones, gates
├── references/
│   ├── assumption-elements.md        # flexible assumption map (replaces the rigid 9-box canvas)
│   ├── domain-risk.md                # regulated/sensitive-domain screening guide
│   ├── interview-craft.md            # non-leading interview technique
│   ├── prototype-options.md          # smallest-test menu (landing page, concierge, Wizard-of-Oz, …)
│   └── mentor-updates.md             # mentor touchpoint email guidance
├── assets/
│   ├── CLAUDE-template.md            # rolling context file template (FOUNDRY-template.md in the Codex build)
│   ├── discovery-tracker-template.md # milestone status tracker template
│   ├── dashboard-template.md         # founder-facing dashboard template
│   └── workspace-README-template.md  # explains the workspace folder to the founder
└── agents/openai.yaml                # Codex package only — display name & default $foundry prompt
```

## Differences between the two builds

The method, milestones, gates, and references are identical. The builds differ only in
platform plumbing:

- **Rolling context file name.** The Claude build uses `CLAUDE.md` (auto-loaded by Claude Code /
  Cowork); the Codex build uses `FOUNDRY.md` and reads it explicitly each session.
- **Invocation.** The Claude build triggers on any mention of "foundry" or on
  discovery/venture-validation intent; the Codex build additionally registers a `$foundry`
  mention via `agents/openai.yaml`.
- **Platform wording.** Workspace-setup instructions and the prototype-options menu reference the
  native platform (Claude Skill vs. Codex Skill, Cowork vs. Codex desktop/CLI).

## Installing

**Claude desktop / claude.ai (Cowork):** upload `foundry-claude.skill` under
Settings → Capabilities → Skills.

**Claude Code:** unzip the package into your skills directory —

```sh
unzip foundry-claude.skill -d ~/.claude/skills/        # personal
# or, per project:
unzip foundry-claude.skill -d <project>/.claude/skills/
```

Then just mention "foundry" (or start talking about validating a startup idea) in a session.

**Codex / ChatGPT:** unzip `foundry-codex-skill.zip` into your Codex skills directory (e.g.
`~/.codex/skills/`), or install it wherever your Codex/ChatGPT surface accepts skill packages.
Invoke it with `$foundry`.

## Using it

Point the agent at an empty working folder and say "foundry." Onboarding sets up the workspace
(tracker, context file, dashboard, README) and captures the problem in the founder's own words;
each subsequent session rehydrates from the folder, recaps open loops, and works one milestone as
a homework loop. Expect roughly one milestone per session — the real work (especially the
interviews) happens away from the keyboard.

## Repacking after edits

Each package is a plain zip of a `foundry/` folder. To rebuild after editing the source under
`src/`, from the repo root:

```sh
(cd src/foundry-claude.skill    && zip -rq ../../foundry-claude.skill foundry -x '*.DS_Store')
(cd src/foundry-codex-skill.zip && zip -rq ../../foundry-codex-skill.zip foundry -x '*.DS_Store')
```

(Delete the old archive first if you want a clean rebuild rather than an in-place update.)

Keep the two builds in sync when editing shared content — the SKILL.md files differ only in the
platform-specific points listed above.
