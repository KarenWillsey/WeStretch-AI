# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project status

This repository contains no application source code, build system, test suite, or lint config. Per the README:

> WeStretch is a fitness app. This project will be used as the global overview from a business view.

This repo models WeStretch's business/org structure as Claude Code skills rather than as application code. When application code is eventually added, update this file with the actual build/lint/test commands and architecture notes at that point; do not invent them ahead of time.

## Work Tracker

`WORK-TRACKER.md` (repo root) lists every open task across all roles/
projects, so nothing gets lost across chats or people. Check it at the
start of any session. Any open item you create (decision needed, gap,
blocked task) in `In Progress/` or `Ready/` work gets a line there in the
same session, in addition to noting it in that project's own `Memory.md`,
not instead of. **Never add items from `Ideas/` folders**, not active
work yet; surface those separately, only when asked to find new work.

**Keep it short (rewritten 2026-11-19).** `WORK-TRACKER.md` holds one line per real decision or blocker, grouped by project, about 8 lines per project at most. No run logs, no completed entries, no build narration; those go in the project's `Memory.md`. Delete a line when it is resolved. Old history is in `Archive/`.

**Editing a project's own open-item file (`USER_TODO.md`, `Backlog.md`, or
similar) is not sufficient on its own.** If you resolve, add, or change an
item there, update `WORK-TRACKER.md` to match in that same turn; treat
the two as one edit, not two separate tasks. A project's own tracker going
out of sync with `WORK-TRACKER.md` is exactly the failure mode this file
exists to prevent (caught and fixed 2026-08-21, see `WORK-TRACKER.md`
history). Same rule for `Review ToDo/` folders: check every role's for new
files at session start, not just the ones already listed.

## The Manager (this level) and the Team (`Team/`)

This root (the repo top level, this `CLAUDE.md`) is **the Manager**: the orchestrator/delegator. It doesn't do officer-specific work itself. When Karen says "tell the Manager to do X," the job is to read the request, figure out which officer(s) under `Team/` have the relevant skills/mandate, and delegate to their `CLAUDE.md` + `skills/` (routing to multiple officers and synthesizing their output when a request is genuinely cross-functional; see "Cross-functional feature planning" below).

All 11 C-suite officer folders (WeStretch's org chart: WeStretch → CEO → 10 direct reports) live under `Team/`, one top-level folder per officer, isolated so each officer's responsibilities, memory, and conventions don't bleed into another's:

| Role | Mandate | Details |
|---|---|---|
| `Team/CEO/` | Karen's own operational hub, daily brief, personal ideas/initiatives | [Team/CEO/CLAUDE.md](Team/CEO/CLAUDE.md) |
| `Team/CTO/` | Technical architecture review, engineering roadmap | [Team/CTO/CLAUDE.md](Team/CTO/CLAUDE.md) |
| `Team/CXO/` | Customer journey audit, UX design review | [Team/CXO/CLAUDE.md](Team/CXO/CLAUDE.md) |
| `Team/CRO/` | Revenue pipeline review, pricing strategy | [Team/CRO/CLAUDE.md](Team/CRO/CLAUDE.md) |
| `Team/COO/` | Ops process audit, cross-team execution planning | [Team/COO/CLAUDE.md](Team/COO/CLAUDE.md) |
| `Team/CIO/` | Data systems audit, data governance review | [Team/CIO/CLAUDE.md](Team/CIO/CLAUDE.md) |
| `Team/CHRO/` | Hiring plan, org/culture review | [Team/CHRO/CLAUDE.md](Team/CHRO/CLAUDE.md) |
| `Team/CFO/` | Financial model review, budget planning | [Team/CFO/CLAUDE.md](Team/CFO/CLAUDE.md) |
| `Team/CMO/` | Brand, marketing, App Store assets and copy | [Team/CMO/CLAUDE.md](Team/CMO/CLAUDE.md) |
| `Team/CPO/` | Roadmap prioritization, user research synthesis | [Team/CPO/CLAUDE.md](Team/CPO/CLAUDE.md) |
| `Team/CGO/` | Growth experiment design, retention funnel analysis | [Team/CGO/CLAUDE.md](Team/CGO/CLAUDE.md) |

### Per-role structure (consistent across all 11 folders under `Team/`)

```
Team/ROLE/
  CLAUDE.md         # this role's scope + conventions; read at the start of any work in this folder
  Memory.md         # this role's persistent memory (facts/feedback/context specific to this role)
  skills/           # Claude Code Skills (SKILL.md files) scoped to this role's tasks
  Ideas/            # early-stage concepts, not yet started
  In Progress/      # active initiatives; each gets its own subfolder
  Ready/            # finished/decided initiatives, kept for reference
  Review ToDo/      # optional, done, waiting on Karen's sign-off before moving to Ready/
```

`Review ToDo/` is optional and only exists in a role once that role has
something pending approval; don't pre-create it empty. Name sorts after
`Ready/` alphabetically on purpose (Karen's preference). Once Karen
approves an item in `Review ToDo/`, move it wherever it actually belongs
(not always `Ready/`) and remove its line from `WORK-TRACKER.md`.

Each real project inside `Ideas/`, `In Progress/`, `Review ToDo/`, or `Ready/` (e.g. `Team/CMO/In Progress/App Store/App Store Image Creation/`) gets its own `CLAUDE.md` (what this project is, how to work on it) + `Memory.md` (durable decisions, calibrated values, standing rules for that project only) pair, the same way roles do. Claude Code auto-loads nested `CLAUDE.md` files as you work within a subtree, so these are picked up automatically, no manual pointer needed. Empty `Ideas/In Progress/Ready` folders just hold a `README.md` explaining their purpose until a real project starts there.

Each skill is scoped to a single decision or review task for that function (e.g. `Team/CFO/skills/budget-planning`), not a general-purpose "be the CFO" persona; invoke the specific skill that matches the task at hand. When adding a new skill, follow the existing `SKILL.md` frontmatter pattern (`name`, `description` starting with "Use when...") and keep the body to a short, structured output format rather than open-ended prose.

**Every skill in this repo is invokable as a slash command, and one script keeps it that way.** Claude Code only auto-discovers skills at `.claude/skills/<name>/SKILL.md`. The real files deliberately live elsewhere: vendored packages under `.agents/skills/<name>/`, and each officer's own skills under `Team/ROLE/skills/<name>/` (or inside a project folder) so they sit beside that officer's work. `.claude/skills/<name>` is therefore a Windows directory junction pointing at the real folder, never a copy.

Run **`node scripts/sync-skill-links.mjs`** to create every missing junction, and `--check` to report without changing anything (exit 1 if something is wrong). It is idempotent. **Run it after adding a skill anywhere, after installing a skill package, and after cloning**, since junctions are local filesystem state, not git objects, and a fresh clone has none of them. It also rewrites the `/.claude/skills/` block in `.gitignore` so the junctions themselves are never committed.

**The link name is the skill's `name:` frontmatter, not its folder name**, because that is what Claude Code matches on. Two skills sharing a `name:` is a hard error the script refuses to link, since one would silently shadow the other; this is why the eight per-role joke skills are `cfo-jokes`, `cgo-jokes` and so on rather than eight skills all called `jokes`. Folder name and `name:` should normally match, and do everywhere except a few skills that live in a Title Case project folder (`Team/CMO/In Progress/Radio Specialist/Single Radio Ad Revision/` is the skill `radio-ad-revise`).

`CLAUDE.md` files need none of this: those nest and auto-load normally, which is why the per-role/per-project `CLAUDE.md` structure above works without extra plumbing.

**Third-party skill packages (e.g. Higgsfield, `coreyhaines31/marketingskills`):** installed skills live in `.agents/skills/<skill-name>/`, the cross-agent standard location referenced by the Agent Skills spec, used because it is the canonical home both Claude Code and other agent tools (Codex, Cursor) can share. Git tracks only that real content. Do not edit a vendored `SKILL.md`; it is overwritten on package update. After installing one, run `node scripts/sync-skill-links.mjs` to junction it into `.claude/skills/`.

**Git submodules:** a project folder can be a real application-code repo (as opposed to the planning-doc folders the rest of `Team/` holds) checked in as a git submodule, e.g. `Team/CMO/Ready/website-repo` → `git@github.com:WeBananas/westretch-website-astro.git`. `.gitmodules` at repo root tracks these. A fresh clone needs `git submodule update --init --recursive` to populate them; an empty submodule folder after cloning is expected, not broken. Treat the submodule's own `CLAUDE.md`/`AGENTS.md` (if it has one) as authoritative for that codebase; this repo's `CLAUDE.md`/`Memory.md` files describe the business/org layer, not the application code inside the submodule.

## Brand, voice and the design system

Three files are the source of truth for anything WeStretch says or shows. They
are not optional reading for copy or design work in any role.

| Topic | File |
|---|---|
| **Voice, tone, audience, banned words, per-channel examples** | `Team/CMO/In Progress/Brand System/core/voice.md` |
| **Product, differentiation, competitors, proof points** | `Team/CMO/In Progress/Brand System/core/positioning.md` |
| **Colour, type, logo, shape** | `Team/CMO/In Progress/Brand System/core/tokens.css` and `core/brand-core.json` |
| **Ad, email, social, print and web display sizes** | `Team/CMO/In Progress/Brand System/marketing/formats.md` |

The architecture is **one brand core, two skins**. The CMO owns the core plus
the marketing skin. The CXO owns the app skin
(`Team/CXO/In Progress/App Design System/`), which imports the core and never
redefines a brand value. A colour or font hex belongs in the core, nowhere else.

`Knowledge Base/Brand Guildeline.pdf` (47pp) is the official brand book. If any
file or surface disagrees with it, the file is wrong.

**Three tiers of file, and the difference matters.** Keeping them straight is
what stops the same fact living in five places and drifting apart.

- **Authority.** The real content, one home each: `core/voice.md`,
  `core/positioning.md`, `core/tokens.css`. Change facts here.
- **Bootstrap.** Auto-loaded by a harness, so they carry a short rule floor plus
  pointers: this file and `AGENTS.md`. Deliberate insurance, kept minimal.
- **Router.** Pointers only, no content: `.agents/product-marketing.md`. 49 of
  the installed third-party skills open by reading that exact path, which is the
  only reason it exists. Do not edit the vendored `SKILL.md` files to inject
  context; they are overwritten on package update.

If any of these disagree, the authority file wins. Change it first.

**Non-Claude harnesses read `AGENTS.md`**, not this file. It carries the same
pointers and hard rules. Keep the two in step.

## Naming convention

`NAMING-CONVENTION.md` (repo root) is the rule for every folder and skill
name: folders are Title Case With Spaces, skills are dash-separated
lowercase. Read it before creating or renaming any folder; it also lists
what's exempt (role codes, tool/working subfolders, vendored skills) and
what's still flagged pending Karen's call.

## Cross-functional feature planning: `Team/CPO/Ideas/Features/`

`Team/CPO/Ideas/Features/<Feature Name>/` holds multi-role planning docs for a proposed product feature, e.g. `Multiplayer Stretches/` and `1000 DAU Growth Plan/`. It lives under CPO because a not-yet-started feature is a roadmap idea (CPO's mandate) even though building it out means pulling in other roles. Pattern per feature folder:

- `README.md`: what the feature is, why it matters, and a table mapping each role doc to the skill used to produce it.
- One doc per role (`cto.md`, `cmo.md`, `cfo.md`, ...); that role's output from applying its skill(s) to the feature.
- `synthesis.md`: cross-role summary: where roles agree, open questions, and the recommended next step. Read this first; it's the entry point into the folder.

When asked to plan a new feature across the org, follow this same structure rather than inventing a new one. Once a feature moves from concept to active build, move its folder into `Team/CPO/In Progress/` (or the most relevant owning role), same as any other project.

## Memory

Memory is distributed to match the folder it's about; read the file(s) relevant to what you're working on, not just this one:

- **`Memory.md`** (repo root, this level); only facts that are truly cross-role: general Karen workflow preferences, org-wide decisions, anything not specific to one officer's work. Always read this at the start of any work in the repo.
- **`Team/ROLE/Memory.md`**: facts, feedback, and context specific to that one role. Read it whenever working inside that role's folder.
- **`Team/ROLE/.../ProjectName/Memory.md`**: facts specific to that one project only (calibrated values, standing decisions, session learnings). Read it whenever working inside that project's folder.

Write new durable facts into the most specific file that's still true after this session ends; a project-specific decision goes in that project's `Memory.md`, not the role's or root's. Do not use the external per-user auto-memory store for this project; everything relevant lives in these checked-in files so it travels with the repo and is visible to anyone working in it.
