# Claude handoff — independent AI Cognition Study Watch
**Prepared 25 December 2026 for Kai Yu Ma.**

## Objective
Run a second, independent daily literature search alongside (not instead of) the existing ChatGPT monitor. Claude should identify valuable studies the other monitor might miss and integrate directly with the user's established Obsidian second brain. The ChatGPT task remains active; do not pause, edit, or recreate it.

## Contents
- `database/AI_Cognition_Watch_Register.md`: exact current exported register, all 68 records plus search profile, dates, logs, caveats and storage history.
- `database/papers.json` and `papers.csv`: machine-readable versions of the same 68 rows. Original wording, source links, dates and priorities retained; ChatGPT alert status separated from future Claude alerts. All imported evidence remains historical until independently verified.
- `reference/Original_ChatGPT_Research_Watch_SKILL.md`: original generic research-watch skill.
- `reference/Original_ChatGPT_Scheduled_Task.md`: complete saved prompt including original schedule and fallback instructions. Reference only: ChatGPT-specific private connector IDs do not work in Claude.
- `ai-cognition-watch/`: proposed Claude-ready skill, with the full operational workflow in its references.
- `CLAUDE_SETUP_PROMPT.md`: paste into a Claude session with your vault and the extracted files accessible.
- `SCHEDULED_TASK_PROMPT.md`: exact proposed recurring task prompt to use after installation and a test.

## Setup
1. Download and extract this handoff. Open Claude Cowork/Claude Desktop using your existing Obsidian-connected workspace. Share only the intended vault and extracted package folders, not unrelated files.
2. Attach the package or its extracted contents and give Claude the setup prompt. Let it inspect existing vault conventions, install/adapt the proposed skill using Claude's supported method, choose a dedicated state location, and dry-run the import.
3. Create and test the schedule only after you've confirmed the intended local/cloud storage route. The default recommendation is daily 16:00 Europe/Amsterdam, offset from ChatGPT at 08:00 to increase search diversity and catch later indexing. Change if preferred; the important thing is actual independent retrieval rather than two copies of the same query.
4. Ask Claude to execute a one-off background diagnostic on its actual scheduled runtime: read the vault/register, write one harmless unique test entry to the dedicated watch state, read it back, test a versioned fallback when available, and then do one baseline full search and review results. Verify the register grows and new paper notes are deduplicated and appropriately linked. Do not rely on successful interactive access alone.
5. Keep both monitors independent. No automatic cross-platform syncing is assumed or required; Claude's seed is the snapshot in this package. If later reports from both systems become accessible in the vault, compare identifiers to estimate incremental value and suppress duplicate alerts. Never require daily manual reconciliation.

## Claude scheduling and file access
Anthropic documents recurring scheduled tasks on paid plans, which run remotely and can use configured skills and tools. Cloud access to a local Obsidian vault depends on Claude Desktop being open and linked on the computer; if closed, the cloud task may continue without local file access. If using a local Claude Code Desktop scheduled task instead, the computer must be available to execute it. If the vault can be accessed by an authorized cloud connector, test that route explicitly. Do not move the vault, grant broad permissions, or upload sensitive notes to a new third party automatically.

Official documentation:
- https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork
- https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile
- https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
- https://support.claude.com/en/articles/12512180-use-skills-in-claude
- https://code.claude.com/docs/en/overview

## Success criteria
One independent active Claude watch, all seed records imported without data loss or duplicate notes, distinct six-cluster retrieval plus exploratory searches, separate Claude stage dates and alert history, and verified durable writes. Only meaningful alerts. Note links grounded in the user's own existing ideas. No need for the user to maintain the monitor each day.
