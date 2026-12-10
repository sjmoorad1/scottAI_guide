# Changelog

User-facing changes to the Agentic AI Setup Guide. Internal fixes (typos, CSS tweaks) are not logged.

## 2026-12-09

### Added
- [Level 2] !"New topic: several Claude Code sessions at once, each in its own copy of the project, plus jobs that keep going in the background" Several Sessions at Once (claude -w, --bg, claude agents, /goal); overnight note under Jobs on a Schedule; starter .gitignore leaves out .claude/worktrees/.
- [Desktop App] !"Clearer on what Free covers and what needs Pro, and a company-laptop note before you install" Free vs paid moved up into What the App Does; IT line in Install and Sign In; folder tasks need the app open; link to What Actually Works from Eight Things to Try.
- [Level 1] !"Windows: fixes to the Claude PATH step, admin rights, and Troubleshooting; every new project now starts on a branch called main" Admin rights per OS; PATH step always runs on Windows; claude doctor by full path; npm fallback and proxy host list corrected; git init.defaultBranch main in Step 4.1; gh auth login prompts; Code tab notes for install, checkpoint, gh auth login and a daily routine.
- [Level 3] Database line in the starter prompt, see-it-running step, sign-in for users without company accounts, the exact push rule, HTTPS-only default corrected.
- [Reference] Claude Academy link replaces the retired course page; Remote Control QR step, extensions scope, usage credits and Homebrew support wording corrected.
- [Overview] !"The first screen now asks what you want at the end: finished work (the desktop app) or your own tools (Claude Code). Not sure? Start with finished work" Hero: two choice cards (icon, what you get, plan and setup time, one action button), a not-sure default and a returning-reader line; progress bar moved to the top of Level 1.
- [Level 1] !"No terminal? The desktop app's Code tab is Claude Code. Phase 2 shows the few steps that differ; power users stay on the terminal" Level 1 intro names both ways; Phase 2 callout for Code tab users; Phases 3 and 4 point to its terminal pane; Channels marked terminal only.
- [Desktop App] !"New section: the Claude desktop app, for documents, spreadsheets, decks, research and repeating reports with no terminal. Install, day-one settings, connecting your apps, eight things to try, and staying safe" New top-level section between Overview and Phase 1 with Mac and Windows install blocks, settings table, connector approvals and hidden-instruction warning, uses table, hand-off and safety checkpoint.
- [Overview] !"Which way to use Claude: a one-line rule (desktop app for documents and answers, Claude Code for software) and a Before You Start box with plans, admin rights and the privacy setting" Replaces the tools table and its callout; three entry buttons under the Mac/Windows picker; showcase and example cards tagged where they work in the desktop app.
- [Phase 5] !"New: give Claude a check, then ask for proof. Plus who decides what, and one rule for when to continue or start fresh" First What Actually Works card; Review Like a Manager folded in; both tip copies.
- [Level 2] !"New topics: write a spec by letting Claude interview you, steering and safety-check blocks, skills, sharing a result as a page, and jobs that run on a schedule" Topics advanced-spec, advanced-steering, advanced-skills, advanced-artifacts, advanced-schedule; where Claude remembers things (auto memory, project and personal CLAUDE.md).
- [Templates] !"New starter files: a personal instructions file and a short app-review skill. Your spec (SPEC.md) is now written by Claude interviewing you" templates/personal-CLAUDE.md, templates/SPEC.md, templates/skills/app-review/SKILL.md (40 lines).
- [Reference] Commands: /memory, /usage, /code-review, /doctor, /btw, /rename, /clear; Glossary: Artifact, Computer use, Cowork, Desktop extension, Memory, PowerShell, Project, Remote Control, Scheduled task; Resources: official desktop app help links; link index atop Tips.

### Fixed
- [Phase 2] !"Plans updated: Max is now $100 (5x Pro) and Ultra is $200 (10x weekly, no 5-hour limit)" Plan cards and glossary; Fable on Pro billed as usage credits.
- [Phase 2] !"Leave effort at its default (medium). Use ultrathink for one hard question instead of raising it for everything" Model and effort step; Opus 5.5 is the default on every paid plan; /model then s for a session-only Fable.
- [Phase 1, Phase 2] !"Windows: Python now installs through python.org's install manager, and the two PATH lines for Claude Code are part of the main steps" Install manager wording; PATH lines in 2.1; Homebrew and npm installs moved to Troubleshooting.
- [Phase 3, Phase 4] !"Each phase now starts by opening my-first-project, so GitHub never uploads the wrong folder. Windows script blocking is fixed as a normal step" Open Folder at the end of 2.5 and top of Phases 3 and 4; Set-ExecutionPolicy before venv activation.
- [Phase 2] !"The notification sound is now one request to Claude instead of hand-editing a settings file" Sound step and its Tips copy.
- [Level 2] !"Remote access updated: Dispatch is retired, so use cloud sessions in the Claude app's Code tab. Channels need Bun" Dispatch row replaced; Channels cut to one line and a docs link; iMessage Full Disk Access shown on Mac only; tmux replaced by caffeinate (Mac) and a sleep setting (Windows).
- [Tips] Guardrails example is a deny list for both Bash and PowerShell (force push, hard reset, .env reads), no allow list and no defaultMode.
- [Styles] Only the first bold in a callout is its title (six callouts rendered every bold as a block); readable key caps and links in checkpoints; inline links underlined; callout-info styled.

### Changed
- [Templates] !"Starter files are shorter and sit in the project folder: CLAUDE.md, SESSION_LOG.md, README.md and SPEC.md. The old rules files are gone" Removed templates/rules/ (AI_CODING_GUIDELINES, CODE_REVIEW_REQUIREMENTS, ARCHITECTURE, PROJECT); Step 3.2 is four downloads plus a move prompt and an interview prompt; Save As modal removed.
- [Level 3] !"Level 3 is about half as long: testing is three checks sized to risk, one deploy route through GitHub Actions, and a push is treated as a release" SQL Server merged into Databases; CI/CD merged into Deploy (level3-deploy); testing in level3-guards.
- [All] Every phase trimmed for readers who already install software and manage accounts; Claude Code used as the one product name; em dashes replaced throughout.
- [Reference] PRD tab relabeled Spec Template (anchor #tab-prd kept); Troubleshooting has one home per Windows fix.
- [Overview] Showcase analytics screenshot: hotel name replaced with a fictional one (Hilton Houston Heathstone) in the header, map card and map label.
- [Repo] SECTION_LINKS.md is generated by tools/section_links.py; retired anchors advanced-api-keys, advanced-sqlserver, level3-cicd; demo animation and two outdated screenshots removed.

## 2026-09-11

### Fixed
- [Phase 2] !"Setup order fixed — you now create your account and sign in before configuring Claude, and Node.js is no longer required" Restructured Phase 2: 2.1 Install Claude CLI → 2.2 Create Account → 2.3 Authenticate → 2.4 Configure Claude (model, effort, permission modes, audio) → 2.5 First Session. The old Step 2.1 (Node.js) was removed: the native installer does not need Node; the npm fallback accordion now carries its own Node instructions. "Five Components" → "Four Components".
- [Phase 2] !"Windows: the PATH step is no longer a routine step — the installer sets it; it's now troubleshooting only" Replaced the Windows "add Claude to PATH" warning with a SmartScreen note; PATH fix (PowerShell one-liner + GUI steps) lives in the Troubleshooting accordion. Removed a reference to a PowerShell-dropdown screenshot that never existed in the repo.
- [Phase 2] !"Model guidance updated — Opus stays the recommended default; Fable is the top tier for hard problems; note that Pro starts on Sonnet" Rewrote Set Your Default Model; models link now points to platform.claude.com. Effort tips now say xhigh for hard debugging (max reserved for rare one-offs) — Phase 2 and the Tips tab agree again.
- [Phase 1] !"Version checks updated — Homebrew 6.x, Python 3.14" Success strings updated; Node success string removed with the step.
- [Phase 1, Phase 2, Phase 5] !"Projects folder moved out of Documents — it's now ~/projects (Mac) or C:\Users\you\projects (Windows) so OneDrive/iCloud sync can't interfere" All paths updated (1.6, 2.5 Part A, Phase 5 examples, Switching Projects) plus a callout explaining why, and a Windows troubleshooting entry for finding the folder.
- [Level 2] !"Removed Azure Data Studio (retired by Microsoft Feb 2026) — use the VS Code SQL Server extension" SQL Server topic now lists the mssql extension only.
- [Level 3] Updated GitHub Actions pins (checkout@v7, setup-python@v7, Python 3.13) and replaced the "use Python 3.12 on Azure" tip with "pin the same version you run locally" (3.12–3.14 supported).
- [Level 2] Relabeled the remote-access "Desktop App" row as Dispatch; removed the unsupported "Channels requires v2.1.100+" claim (now: research preview, admin-enabled on Team/Enterprise); Remote Control no longer labeled "GA".
- [Tips] Settings.json example no longer sets model, effortLevel, or defaultMode (a defaultMode there overrides Auto mode for every session); deny rules corrected to `:*` form so `git push --force` and `git reset --hard` are actually caught. Windows image-paste shortcut (Alt+V) added.
- [Level 3] Genericized domain-specific guard examples (status literals, "sleeve costs / truck capacities", "bot" schema).
- [Templates] CLAUDE.md venv line now shows both OSes; README structure diagram matches the guide's `rules/` layout. SECTION_LINKS.md regenerated against the live GitHub Pages URL (the old ascendnxt.com links did not resolve).

### Added
- [Phase 2] !"New: How Claude Asks Permission — Auto mode is now the default; learn the four modes, Shift+Tab, Plan mode, and Esc-Esc rewind" New sub-step in Step 2.4 with the mode table, the auto-mode caveat, and rewind. Phase 2 checkpoint gained a mode-awareness item.
- [Phase 2] !"New: one privacy setting to check before pasting company data into Claude (Pro/Max model-training setting)" Callout in Step 2.2.
- [Phase 5] !"Resume a conversation with claude --continue — and why the SESSION_LOG is still the clean record" Returning-checklist and Ending-a-Session text updated; the "remind Claude of the guidelines" paste replaced with a note that rules auto-load plus a one-line partner prompt; new "pick a permission mode" step.
- [Level 2] !"New topic: Plan Mode, Helper Agents & Skills — how one assistant becomes a small team you direct" Under Working Smarter, after Debugging.
- [Level 2] !"New topic: Connecting Your Tools (Connectors & MCP) — Drive, Gmail, Microsoft 365, Slack inside Claude Code with no code" First topic under Working with Data; Working with APIs now points here first.
- [Overview] !"Which interface should you start with? CLI vs the Desktop app's Cowork tab" Decision callout under the interface table; Desktop row describes the Chat / Cowork / Code tabs; Web marked research preview. "How It Works" diagram now shows Claude planning and asking.
- [Reference] Commands: /plan, /rewind, /clear, /mcp, /config, claude --continue, claude --resume, claude doctor; new "Inside Claude" shortcut table (Esc, Esc Esc, Shift+Tab, image paste). Glossary: Checkpoint/Rewind, Connector (MCP), Context window, Effort, Hook, Model, Permission mode, Plan mode, Skill, Subagent. Troubleshooting: rewind-first for "Claude made a mistake"; six Windows entries (execution-policy group policy, SmartScreen, proxy/SSL, python opens the Store, finding the projects folder, "claude is not recognized"). Tips: code-review callout mentions /code-review ultra; Safety Basics "Review Before Approving" → "Know Which Mode You're In".

### Changed
- [Level 2] Keeping Long Sessions Sharp: removed the "plan in one session, execute in a new one" and "fresh session after a plan revision" rows — continuing in-session is the default; go fresh on drift symptoms.
- [Level 2] Audio-notification rationale reframed for Auto mode (Claude prompts less; the sound is for questions and blocked actions).

## 2026-07-01

### Added
- [Overview] !"The 'Where This Goes' showcase now shows real app screenshots instead of placeholders" Replaced the three placeholder tiles (Trading Operations, Production Tracking, Market Analytics) with real, anonymized screenshots — logos and identifying text masked, sensitive figures replaced with fake numbers, one chart blurred.

## 2026-06-30

### Fixed
- [Phase 2] !"Corrected the Max plan — it's two tiers (5&times; $100 / 20&times; $200), and Claude Code usage isn't unlimited (5-hour rolling window + weekly cap)" Fixed the Max plan card: was "Max Plan ($100/month)" with "Unlimited Claude Code usage" — both inaccurate. Now shows both Max tiers and the real usage limits.

### Added
- [Phase 2] !"Added the new xhigh effort level" Added an `xhigh` row to the effort-level table (between `high` and `max`) and to the Reference command list; clarified `max` as the hardest one-off tasks.

## 2026-06-10

### Fixed
- [Phase 2] !"Default model and effort commands updated — `claude config set` no longer exists; use `/model sonnet` and `/effort high` inside a Claude session (they now save as your default)" Replaced `claude config set model sonnet` and `claude config set effortLevel high` (removed subcommand, silently swallowed as a chat prompt in v2.1.170) with in-session `/model` and `/effort` slash commands, which persist as defaults since v2.1.153. Code labels changed from "Terminal" to "Inside Claude" and added a note about the interactive `/model` picker.

### Added
- [Phase 2] !"New troubleshooting note for Mac: installed Claude with Homebrew? It can't auto-update — here's how to switch to the native installer" Accordion in Step 2.2 (Mac block) explaining Homebrew casks can't self-update and `claude-code` lags ~1 week, with a one-line migration command (uninstall both casks, run native installer) and a warning not to use `brew upgrade` afterward.

### Changed
- [Phase 2] !"Recommended default model is now Opus — use Sonnet only if you're watching your quota" Flipped the model recommendation from Sonnet-default/Opus-when-needed to Opus-default/Sonnet-for-routine-tasks. Updated the Phase 2 model section, the "When to use" callout (now Sonnet-focused), and both `"model"` values in the Tips tab settings.json example.

## 2026-06-09

### Fixed
- [Phase 3] !"Windows commands now work in PowerShell — replaced `&&` (unsupported in the built-in Windows PowerShell) with `;`, and fixed `%USERPROFILE%` to `$env:USERPROFILE`" The guide directs Windows users to PowerShell, but Windows PowerShell 5.1 (shipped with Windows 10/11) does not support `&&`. Fixed the `&&` in the create-project-folder and `mkdir .claude` variants, added proper PowerShell variants to both git command blocks (git init/add/commit and git add/commit/push), corrected `%USERPROFILE%` to `$env:USERPROFILE` in the projects-folder and switch-project commands, and updated the && explanation note. (The `%USERPROFILE%` in the PATH/Environment-Variables GUI step is left as-is — correct for that dialog.)

## 2026-05-25

### Added
- [Level 2] !"New topic: Keeping Long Sessions Sharp — why Claude drifts in long sessions and when to start a fresh one" New advanced-session-hygiene content block under Working Smarter, placed between Teaching Claude About Your Project and Debugging with Claude. Covers context rot, drift symptoms, when-to-start-fresh trigger table, what carries between sessions vs. what doesn't.
- [Tips] !"New section: Catching Claude's Shortcuts — six shortcut patterns, warning phrases to listen for, and a 60-second pre-commit audit" Added between Code Reviews & Quality Checks and Safety Basics. Six principle cards, warning-phrase translation table, and a copy-pasteable pre-commit audit prompt.
- [Level 3] !"Testing & Mechanical Guards: added Tier 5 — git hooks that catch mistakes at commit time, before CI" New Tier 5 accordion in level3-guards covering pre-commit (diff-only audit) and commit-msg (plan-item reference) hooks, with install_hooks.sh symlink pattern and Ask-Claude prompt.

## 2026-05-16

### Changed
- [Level 3] !"Mechanical Guards expanded into a full 'Testing & Mechanical Guards' section with four tiers: smoke tests, functional tests, mechanical guards, and CI quality gates" Restructured level3-guards block: kept original SSOT/security/framework guard content as Tier 3, added Tier 1 (import/route/page smoke), Tier 2 (unit/integration/form validation/data round-trip/lifecycle/browser/edge case/regression/P0-P1-P2), and Tier 4 (style/format, type checks, security scans, schema drift, resource lifecycle, env guards, test quality meta). Each tier follows the existing What it is / Why / list / Ask Claude pattern — no new CSS introduced.
- [Level 3] Renamed topic-index link from "Mechanical Guards" to "Testing & Mechanical Guards"
- [Level 3] Wrapped the four testing tiers in collapsible accordions (reusing existing troubleshoot-accordion pattern) so readers get a one-line overview per tier and can expand only what they need. Tier 1 open by default.

## 2026-05-11

### Added
- [Level 3] !"New topic: Mechanical Guards — pytest tests that scan your codebase on every push and fail when Claude reintroduces a banned pattern (SSOT, security, framework rules)" New level3-guards content block between CI/CD and Modern UI Patterns, with three grouped categories of guards, AST example, and Ask-Claude prompt
- [Level 3] Added `pytest` step to the CI/CD GitHub Actions YAML example so the guard suite runs on every push

## 2026-05-10

### Added
- [Phase 2] !"New setup step: set your effort level — controls how deeply Claude reasons before responding" Effort level configuration with table of levels and mid-session switching guidance
- [Tips] !"New section: Tuning Claude's Quality — effort levels, extended thinking, and permission settings" Three tip cards covering effort, thinking, and reducing permission prompts, plus a copyable settings.json example
- [Commands] Added `/effort max` to Claude CLI commands table

### Changed
- [Phase 2] !"Model setup updated — use aliases (sonnet, opus) so you always get the latest version" Model config now uses aliases instead of pinned version numbers
- [Phase 1] Fixed Python version success text — was listing unreleased version
- [Level 2] Updated Channels minimum version requirement and removed stale "research preview" label
- [Phase 2] Added current-pricing link to plan comparison

## 2026-04-20

### Added
- [Phase 3] !"New template: Code Review Requirements — teaches Claude a disciplined review process so it catches bugs instead of saying 'looks good'" Added CODE_REVIEW_REQUIREMENTS.md to rules templates and download table
- [Tips] Code Reviews & Quality Checks section in Tips & Best Practices with guidance on when and how to trigger reviews

## 2026-04-11

### Added
- [Phase 2] !"New optional step: enable audio notifications so you never miss a Claude prompt" Audio notification setup with platform-specific instructions (Mac: afplay, Windows: PowerShell SystemSounds)
- [Tips] Audio notification tip card in Tips & Best Practices
- [Level 2] !"New topic: Access Claude from anywhere — Remote Control, Channels (Telegram/Discord/iMessage), and phone dispatch" New "Accessing Claude from Anywhere" topic covering Remote Control, Channels, and Desktop App dispatch
- [Level 2] !"Level 2 topics now grouped with a clickable index — find what you need faster" Topic index with anchor links grouped by category (Working Smarter, Working with Data, Working Remotely)
- [Level 3] Topic index with anchor links for all six topics
- [Overview] !"Clearer tool overview — what this guide sets up and what comes later" Added "What This Guide Sets Up" recommendation block

### Changed
- [Overview] !"Claude tool comparison redesigned — interfaces vs companion tools" Tool comparison table restructured into two tiers
- [Level 2] Topics reorganized into three groups: Working Smarter, Working with Data, Working Remotely
- [Overview] Removed VS Code/JetBrains from tool comparison — this guide teaches CLI, not IDE extensions
- [Overview] Claude Code Web marked as preview

## 2026-04-10

### Added
- [Overview] !"See all Claude tools compared side-by-side" Added tool comparison table
- [Overview] !"New showcase: see real apps people have built with Claude" Added "Where This Goes" section
- [Level 2] !"New topics: Teaching Claude About Your Project, Working with APIs, Prompt Engineering" Three new Level 2 skill topics
- [Level 3] !"New Level 3: Building Real Apps — web apps, databases, cloud deployment, auth, CI/CD, modern UI" Full Level 3 section added

### Changed
- [Nav] Reorganized navigation — setup phases, skill-building, and reference are now clearly separated
- [Phase 2] Updated to latest Claude model versions (Sonnet 4.6, Opus 4.6)

## 2025-02-23

### Added
- [Overview] !"Node.js added to setup list — request IT approval for all tools at once" Node.js now listed as 5th component
- [Phase 5] !"New section: how to switch between projects mid-session" Added Switching Projects steps

## 2025-02-21

### Added
- [Level 2] !"New Advanced Topics section: databases, API keys, large files, debugging" SQLite, SQL Server, API key management, large files, debugging with Claude
- [Tips] !"New tip: paste screenshots directly into Claude with Ctrl+V" Paste Images Liberally tip added
- [Phase 2] Model configuration step — default to Sonnet 4.5 to save tokens, with guidance on when to use Opus
- [Phase 2] PATH fix warning for Mac users after Claude CLI install
- [Phase 1] Troubleshooting for Mac Python version mismatch (old 3.9/3.10 showing instead of Homebrew version)
- [Phase 1] Tip about avoiding spaces in folder/project names
- [Phase 3] Note explaining why project root .gitignore is needed even though venv creates its own
- [All] "What's New" changelog popup for returning users

### Changed
- [Phase 4] Git config moved here from Phase 1 — now happens after GitHub account creation so users know which email to use
- [Phase 1] Updated version checks: Homebrew 5.x, Node v22+, Python 3.12-3.14
- [Phase 3] mkdir command now creates .claude and rules folder in one step
- [Nav] Renamed "Phase 1: VS Code" to "Installs", "Phase 3: Python" to "Project Setup"
- [All] Standardized terminal restart instructions to use `exit` command (clearer than "close tab")

### Fixed
- [Phase 2] Added PowerShell vs Command Prompt explanation for Windows users
