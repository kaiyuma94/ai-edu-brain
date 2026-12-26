---
name: ai-cognition-watch
description: Daily search for new empirical studies on generative AI and human cognition, independent of Kai's ChatGPT watch. Use for the scheduled AI cognition watch run, or when Kai asks to search for, check or add papers in the AI cognition watch register.
---

# AI cognition watch

Find the best new primary empirical studies on generative AI and human thinking that Kai would want to know about, and keep them in the vault. Kai's ChatGPT watch runs separately at 08:00: never change it, and don't copy its searches. The vault's `CLAUDE.md` and Kai's own words win over this file.

## Files

| File | Use |
|---|---|
| `wiki/watch/register.json` | All papers. Source of truth, changed only through the script |
| `wiki/watch/AI cognition watch register.md` | Readable register, generated |
| `wiki/watch/AI cognition watch log.md` | Stage dates, extra terms, seed papers, candidates, run history |
| `wiki/sources/` | A note per paper worth keeping (template and frontmatter as the notes with `found_via`) |
| `scripts/register.py` (here) | `validate`, `check`, `add`, `render`; run from the vault root |

## Each run

1. **Start clean.** `git fetch origin main`, work from the newest `origin/main` (Kai's Obsidian commits to it too). Run `register.py validate`. Read the log: which stages are due, open candidates.
2. **Search** (below) before looking at what the register already holds, so the searches stay independent.
3. **Remove duplicates.** `register.py check "<doi / arXiv id / title>"` for every candidate, by identifier and by title: a preprint and its journal version are one paper.
4. **Verify** each new paper on its own page, abstract or PubMed record. A search snippet is not verification.
5. **Judge** it: Must-read, Interesting or Archive.
6. **Save**: all verified in-scope papers to the register; a source note for Must-reads and especially useful Interesting ones; the log entry and stage dates.
7. **Push** to main and check that the push arrived.
8. **Report** only if there is something worth Kai's time.

## Scope

In: primary empirical studies of people using generative AI, with a cognitive, behavioural or physiological outcome: offloading, surrender, over-reliance, metacognition, independent performance, effort and load, learning, retention, transfer, critical thinking, attention, error detection. Education, work and general population. Benefit, harm, mixed and null results count equally.

Out: reviews, editorials and opinion pieces (use them to find studies), surveys of attitudes only, tests of the model instead of people.

## Search

Query all six clusters every day, each combined with a generative-AI term (generative AI, LLM, ChatGPT, language model, AI-assisted).

| Cluster | Terms |
|---|---|
| A Offloading and reliance | cognitive offloading, cognitive surrender, overreliance, automation bias, cognitive outsourcing, advice taking |
| B Learning | learning, knowledge retention, delayed assessment, transfer, skill acquisition |
| C Independent performance | independent performance, unassisted performance, without AI, unaided, skill degradation |
| D Effort | cognitive effort, mental effort, cognitive load, attention, working memory |
| E Metacognition | metacognition, calibration, confidence, trust, error detection, verification |
| F Reasoning | reasoning, critical thinking, problem solving, decision making, cognitive performance |

Add at least one free query that avoids the words "cognitive offloading" and "cognitive surrender". Ideas: epistemic vigilance, effort allocation, monitoring accuracy, unaided post-test, fading, cognitive apprenticeship, decision quality, task substitution. Use the extra terms from the log, and vary wording and order from day to day.

**Routes.** Use at least three a day:
- PubMed connector, with `datetype: edat` for recent indexing.
- Consensus connector: broad index, returns abstracts. At most 3 searches at a time.
- Web search limited to arXiv, OSF/PsyArXiv, SSRN, publishers and conference sites. arXiv pages can be opened.
- APIs with `curl`: OpenAlex (`api.openalex.org/works`, `filter=cites:W…` for forward citations), Crossref (`api.crossref.org/works/<doi>`, checks metadata), Europe PMC (`www.ebi.ac.uk/europepmc/webservices/rest/search`), arXiv (`export.arxiv.org/api/query`). Semantic Scholar (`api.semanticscholar.org`) often answers 429: retry once, then move on. Never put Kai's name or e-mail in a request.

**Windows.**
- Daily: from the last completed daily search minus 10 days. First run: 30 days.
- Weekly (7 days since the last completed one, or never done): last 45 days; follow citations and related papers of 3–5 seed papers.
- Monthly (30 days, or never done): last 90 days; late indexing, missed work, revised preprints, new vocabulary. Up to three new extra terms, each from a verified paper.

Due weekly and monthly searches happen in the same run. Update a stage date only when that stage was really done; say in the log what was partial. Older papers that turn up are welcome: mark them as older.

## Verify and judge

Record: design, sample size, comparison, what the AI did, what was measured and when, the main result, the main limitation. Leave out what you could not confirm, and never fill it in.

Keep apart: performance with AI, performance without AI straight afterwards, delayed retention or transfer; measured effort and self-reported effort; causal evidence and association (mediation is not proof of a mechanism). Mark preprints and abstract-only reading.

- **Must-read**: answers a core question with new evidence, and the design supports the conclusion.
- **Interesting**: useful, but less direct, less new or less certain.
- **Archive**: relevant but weak or indirect. Register only.

There is no quota. A day with nothing new is a normal day.

## Save

**Register.** Write new records to a temporary JSON list and run `register.py add`. Give `id` (`doi:…`, `arxiv:…`, `pmid:…` or `url:…`), `alt_ids`, `title` ("Author et al. — Title"), `url`, `published`, `theme`, `priority`, `finding` (one or two English sentences, with the limitation), `verified` (date), `claude_found`, `claude_alerted` (date Kai was told, otherwise null), `note`. `origin` is filled in. For a paper that came from ChatGPT, update the same way after checking it; its ChatGPT history stays.

**Note.** Follow the vault's Ingest steps: raw stub, source note, concept pages, `index.md`, `log.md`. Use `found_via: "[[AI cognition watch register]]"` and `verified: true` only for what you checked. Add a short "Connection to Kai's work" with links to ideas or projects you have read, saying whether the paper supports, complicates or contradicts them. Never edit the text of Kai's ideas, and mark any new idea as a suggestion. No synthesis pages.

**Backlog.** After the new papers, check up to three ChatGPT papers that have no vault note, Must-reads first. Verify, update the register, and write a note if it earns one. Don't report these unless one matters to current work.

**Log.** Add a run entry at the top of *Runs*: date, window, clusters covered, real queries and routes, candidates (or "unknown"), new, reported, what failed. Quiet runs go here only; `log.md` gets an entry when notes were added.

**Push.** Commit, `git fetch origin main`, merge or rebase if it moved, push to main, then compare `git rev-parse HEAD` with `git ls-remote origin main`. If pushing fails, attach the new records to the message to Kai and say they are not saved yet.

## Report

Usually 1–3 papers, never more than 5, and only new Must-reads or especially useful Interesting ones. For each: linked title, authors, date and status, what was done and with whom, what was found, the main limitation, and one line on why it matters for Kai's work. English, short, link to the vault note by name.

Don't repeat a paper that `check` shows as already reported by either watch, unless it changed in a way that matters; then say so. Say "new to our register", not "ChatGPT missed this": the ChatGPT list is a copy from 25 December 2026.

If nothing qualifies and everything was saved, send no message. Do send one when searching or saving failed in a way that Kai needs to know about, once per problem and not every day.
