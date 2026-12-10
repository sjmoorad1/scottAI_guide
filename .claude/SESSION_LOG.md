# Agentic AI Setup Guide - Session Log

## 2026-12-09: December update, first-screen chooser, second review
- **Done:** December refresh (c6d947d); first screen asks what the reader wants at the end (desktop app or Claude Code) and Level 1 has a Code tab path; second review by four reader walk-throughs (business, Code tab, power user, Windows) plus a docs fact check, every finding verified before fixing; new Level 2 topic Several Sessions at Once.
- **Decided:** orange on the hero marks only actions; terminal stays the guide's main path; nothing goes on the page that Anthropic's docs don't state (folder click path and Code tab slash command limits left out).
- **Watch out:** the What's New popup shows every `!` line of the newest date (18 now); review notes live in GUIDE_AUDIT_*.md and docs/briefs/, both gitignored.
- **Next:** none open.

## 2026-09-11: Pre-send audit + fixes for two new Windows users
- **What was done:** Full audit (`GUIDE_AUDIT_2026-09-11.md`, supersedes GUIDE_REVIEW.md) then applied it: Phase 2 restructured (account/auth before config, Node dropped, new "How Claude Asks Permission" — auto mode is now the default), projects folder moved to ~/projects, stale versions/links/tools fixed, two new Level 2 topics (plan mode/subagents/skills; connectors/MCP), Reference tabs extended, Windows troubleshooting expanded, templates + SECTION_LINKS fixed. Verified in headless Chromium for both OS views; tag balance + anchors + external links checked.
- **Key decisions:** New users on personal Pro (no Team plan). Native installer only (no Homebrew for Claude). Settings.json example must not set defaultMode. Callouts: only the first <strong> per callout (CSS makes later ones block-level) — use <em> for inline emphasis.
- **Gotchas:** `images/powershell-dropdown.png` was referenced but never committed — removed the reference. Mac "If you see a message about PATH" warning-box in Step 2.1 renders unstyled (pre-existing, untouched).
- **Next steps:** Scott to decide personal vs org GitHub accounts for company repos and state it in Phase 4. Screenshot shot-list from the June review still open (no Claude-side screenshots exist).

## 2026-04-11: Audio notification setup step
- **What was done:** Added optional "Enable Audio Notifications" sub-step in Phase 2 (after model config). Platform-specific: Mac (afplay) and Windows (PowerShell SystemSounds). Added matching tip card in Reference > Tips tab. Updated CHANGELOG.
- **Key decisions:** Placed in Phase 2 initial setup (not Level 2) — users benefit from day one. Kept as optional with accordion-free layout since it's short.

## 2026-04-10: Major restructure + multi-role review polish
- **What was done:** 3-level structure (L1 Setup, L2 Skills, L3 Apps). 9 new content sections. Nav redesign with divider. Tips merged into Reference. "Choose Your Tool" table. Showcase section with placeholders. Model refs → 4.6. Templates → Five Absolutes. Multi-role review fixes: glossary (+10 terms), hidden files note, banner manual dismiss, info-table mobile fix, /model + /compact commands, model docs link. "From Theory to Reality" duplicated into Tips tab + cross-linked from L2. Graduation block colors → warm gold.
- **Key decisions:** CLI-first (not Desktop) for terminal literacy. Tips duplicated intentionally (documented in CLAUDE.md). L3 full content not teasers. Graduation blocks: gold for L1/L2, green for L3 summit.
- **Gotchas:** DOM reorder required sed cleanup. info-table vs command-table CSS split needed for L2/L3 content tables. Graduation block color took 3 iterations (purple → rust → gold) to get contrast + warmth right. h3 needed `!important` white override due to global orange heading style.
- **Next steps:** Add 3 anonymized showcase screenshots (trading ops, production/inventory, market analytics). Consider: context window management L2 topic, scheduled scripts topic, Streamlit intermediate step before L3 Flask.

## 2026-02-16: Trainee feedback fixes, walkthroughs, command explanations
- Fixed `code` command issue - replaced with File → Open Folder instructions
- Added restart terminal after Homebrew + Claude CLI installs with PATH troubleshooting
- Clarified Claude vs terminal: added callout box, Part A/B/C structure, consistent labels
- Improved Homebrew explanation ("like an app store for developer tools")
- Added command syntax notes for mkdir, cd, &&, git commands throughout
- Added phase completion logging to Google Sheets
- Completed novice + expert walkthroughs - all technically verified

## 2026-02-14: Icons, email logging, PRD content
- Replaced all emoji with flat filled SVG icons; fixed CSS conflicts causing double icons/logos
- Added email capture + Google Sheets logging (success/failed/return visits)
- Added PRD section to principles, glossary, and new Reference tab

## 2026-06-10: Fixed stale model/effort commands, added Homebrew migration note
- `claude config set` subcommand removed in CLI v2.1.170 (verified live — gets swallowed as a chat prompt); replaced with in-session `/model sonnet` and `/effort high`, which persist as defaults since v2.1.153
- Added Mac accordion in Step 2.2: Homebrew casks can't auto-update (and `claude-code` cask lags ~1 week); migration one-liner to native installer
- Install instructions (native installer + npm fallback) verified still correct; Telegram channel steps verified still correct
- CHANGELOG.md updated with popup-flagged entries
- Flipped model recommendation to Opus-default (Scott's preference); Sonnet now positioned as the quota-saver option. Updated Phase 2 section, callout, and Tips settings.json example.

## 2026-12-09: December update (desktop app section, currency, practice, cuts)
- Four reviews (currency, desktop, practices, reader) then three parallel builders; plan and reports in GUIDE_AUDIT_2026-12-09*.md (gitignored, local only). Merged on branch dec26; QC (repo `scottAI_guide`) and a fresh reviewer both run, every confirmed finding fixed.
- New: Desktop App section and three entry buttons (Scott approved the nav change); Level 1 label; templates now four short root files plus skills/app-review; rules/ retired. Old anchors advanced-api-keys, advanced-sqlserver, level3-cicd kept as spans inside the merged topics.
- Gotchas: `.modal-overlay`/`.modal-content` styles serve the What's New popup (a builder deleted them as dead); popup now shows only the newest dated entry; run `python3 tools/tipcheck.py` and `../venv/bin/python tools/section_links.py` after edits.
- Open: Windows-only steps untested on a real PC (Scott: "not right now"); showcase screenshots still show a named hotel's revenue and the coffee client's product names, Scott's call.
