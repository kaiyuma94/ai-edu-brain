# AI-Edu Brain: schema and rules for Claude

This vault is Kai's second brain on AI and education. It follows Karpathy's LLM-wiki pattern: raw sources go in untouched, Claude maintains a wiki of interlinked pages on top, and Kai's own work links into it. Read this file before any change to the vault.

## Layers

| Folder | What | Who edits |
|---|---|---|
| `00 Inbox/` | Unprocessed captures | Kai drops, Claude processes and empties |
| `raw/` | Immutable sources: `papers/`, `articles/`, `talks/`, `my-archive/` (copies of Kai's old notes), `assets/` | Nobody edits. Add only. |
| `wiki/sources/` | One summary page per raw source | Claude |
| `wiki/concepts/` | One page per idea, method, framework | Claude |
| `wiki/entities/` | People, organisations, tools, models, programmes | Claude |
| `wiki/syntheses/` | Answers to Kai's questions, comparisons, overviews | Claude |
| `wiki/watch/` | The list of all AI Cognition Observatory papers, generated (see *AI Cognition Observatory*) | Claude |
| `meetings/` | One note per meeting, named `YYYY-MM-DD Person or topic – subject` (`YYYY-MM` when the day is unknown) | Kai writes; Claude files and splits |
| `ideas/` | Kai's own thinking, one idea per note | Kai. Claude may add links and suggestions in a callout, never rewrite. Claude may extract ideas from meetings, marked "Extracted by Claude… Kai to confirm". |
| `projects/<name>/` | Active work: hub note (`type: project`) + outputs (`type: output`) + `drafts/` (pasted draft texts, `type: draft`) | Kai, Claude on request |
| `areas/` | Ongoing responsibilities (Teaching, Research, Networks) | Kai |
| `archive/` | Finished or paused projects | Kai |
| `maps/` | Maps of content and `.canvas` boards | Claude on request |
| `bases/` | `.base` views | Claude on request |
| `templates/` | Note templates, one per `type` | Claude on request |

**Papers vs articles (defined 2026-12-09).** `kind: paper` = scholarly publication: peer-reviewed journal or conference paper, academic book or chapter, or a preprint (marked as preprint). Stub goes in `raw/papers/`. Everything else from outside (reports, policy and guidance documents, frameworks, institutional web pages, blogs, news pieces, tools) goes in `raw/articles/` with a more specific `kind` (report, policy, guide, blog, article, tool). In index.md, papers are listed under *Papers*; policy, guidance and frameworks under *Policy documents*; blogs, posters and web pieces under *Articles and talks*.

## Kai's own notes (structure agreed 2026-12-11)

Kai's notes are messy by nature (Dutch and English, some undated, some abandoned after a few lines). They are sorted by **note type**, not polished:

- **Meetings** → `meetings/`. A file with several meetings is split into one note per meeting. Missing dates are inferred from the content and marked `date_estimated: true`.
- **Ideas** → `ideas/`, one idea per note. Ideas found in meeting scribbles are extracted into their own note and linked back to the meeting.
- **Draft texts** (pasted versions of documents) → `projects/<project>/drafts/`, `status: draft` (or `superseded` for old versions).
- **Fragments** (a few lines, never continued) stay short: `status: fragment`. Link them, don't pad them.
- Original language is kept. Dutch notes get a one-line English summary callout at the top.
- `raw/my-archive/` keeps the untouched originals; working notes link to them with `raw:`.
- Non-AI notes are not imported (vault scope). Notes with student data or confidential reviews stay out.

**Frontmatter for meetings, ideas and drafts:** `type` (meeting / idea / draft), `date` (YYYY-MM-DD or empty), `date_estimated`, `language` (nl / en / mixed), `project` (wikilink to the hub), `status` (notes / fragment / draft / superseded / done / seed), `summary` (one line, English), `raw`, `created`, `updated`. Meetings may add `kind: course`.

**Views:** `bases/My notes.base` (all notes, meetings, fragments, undated, drafts, ideas, and a *By project* view embedded in each project hub).

**Inbox process.** Kai drops anything messy in `00 Inbox/` (any language, no frontmatter needed). On "process the inbox", Claude: (1) classifies each note as meeting, idea, draft or fragment; (2) moves it to the right folder with the frontmatter above, splitting multi-meeting files and extracting ideas; (3) links it to its project hub and relevant concepts; (4) if it carries knowledge for the wiki, updates or creates the `wiki/sources/Kai - …` summary; (5) logs it in `log.md` and empties the inbox. Claude asks before deleting anything. `00 Inbox/To-do inbox.md` is permanent and is never emptied: see *To-dos* below.

## To-dos (agreed 2026-12-15)

Kai's to-dos use the **Tasks** community plugin. The overview is `To-dos.md` (vault root); quick capture is `00 Inbox/To-do inbox.md`.

- **Where a to-do lives:** as a checkbox in the note where it comes up (meeting note, project hub, draft), under a `## To-do` heading at the end. Never copy a to-do into a second note: the overview collects them.
- **Syntax:** `- [ ] Verb-first description 📅 2026-12-19`. Keep it one line, in the note's language.
  - `📅 YYYY-MM-DD` = hard deadline (due). Use only when there is a real deadline; never invent one.
  - `⏳ YYYY-MM-DD` = the day Kai plans to do it (scheduled).
  - `#quick` = little work, do it soon (minutes, not hours).
- **Categories on the overview:** *Today* = due or scheduled today or earlier, or `#quick`. *This week* = due in the next 7 days. *Later* = the rest, grouped by folder (each `projects/<name>/` folder, `meetings/`, `00 Inbox/` and so on).
- **Only Kai's own actions.** Actions assigned to colleagues stay as text in the meeting note, not checkboxes. Colleagues' input is not turned into to-dos (Kai, 2026-12-15). Use roles, not names, in to-dos Claude writes.
- **Claude never ticks a to-do off or deletes one** without Kai saying it is done. When processing the inbox, Claude adds a checkbox for each action of Kai's it finds, and moves project to-dos from the To-do inbox into the right meeting note or hub.
- `raw/`, `templates/` and `archive/` are excluded from the overview. A note whose checkboxes are content, not to-dos (e.g. a checklist for teachers inside a draft), is excluded with a `path does not include <note name>` line in every query of `To-dos.md`.
- **No JavaScript in queries.** Tasks 8+ disables `filter/sort/group by function` by default (Kai, 2026-12-15). Use only plain filters, `group by folder`/`filename`, and `sort by`.

## AI Cognition Observatory (agreed 2026-12-26)

The observatory (private repo `kaiyuma94/ai-cognition-observatory`) is the full database of studies on generative AI and human cognition; ChatGPT and Claude fill it daily. The vault takes from it, one way: **never change the observatory from here.** Method: `.claude/skills/observatory-link/SKILL.md`; read it before touching `wiki/watch/`.

- `wiki/watch/AI Cognition Observatory papers.md` lists every paper by topic. It is generated: never edit between its markers.
- Only a selection gets a note in `wiki/sources/`: strong, surprising, or useful for higher or medical education. Claude selects without asking; Kai can always ask for another one. These notes have `found_via: "[[AI Cognition Observatory papers]]"` and an `observatory_id`, and show up in `bases/Cognition study watch.base`.
- Once a week Claude refreshes the list, writes the new notes and adds their evidence to concept pages under *From the AI Cognition Observatory*. Where studies disagree, that goes under *Tensions and open questions*.
- Papers marked "not checked" in the list are unverified: don't use them as evidence in the wiki.
- The vault's own daily watch was stopped by Kai on 2026-12-25 and must not be restarted. Its register, log and method are in `archive/AI cognition watch (Dec 2026)/`.

## Operations

### Ingest
1. Put the original in the right `raw/` subfolder (clip URLs to Markdown with Defuddle). Never modify it afterwards.
2. Write `wiki/sources/<Author Year - Short title>.md` from `templates/source.md`. For Kai's own notes use `<Kai - Title>`.
3. For every concept, person, organisation or tool that matters: update its page, or create one when it appears in 2+ sources or is central to one. Add the claim with a link to the source page.
4. If the source is or feeds Kai's own work, link it from the relevant `projects/` hub.
5. Add new pages to `index.md` (one line each, under the right heading).
6. Append an entry to `log.md`.

### Query
Answer from the wiki, citing pages with wikilinks. Write a page in `wiki/syntheses/` **only when Kai asks for one** (Kai, 2026-12-08: too many papers are coming for syntheses to stay current). When ingesting, put links between papers on the source and concept pages instead.

### Lint (monthly, or on request)
Report, then fix only with Kai's OK: orphan pages, broken links, concepts mentioned 3+ times without a page, contradictions between sources, claims without a source link, stale `status` values.

## Conventions

- **Language**: wiki pages in English. Dutch terms go in `aliases` (e.g. `AI-geletterdheid` on AI literacy). Raw sources stay in their original language.
- **File names**: plain titles in sentence case. No dates in concept names.
- **Links**: `[[wikilinks]]` for every mention of something with a page. Links carry the structure, not folders or tags.
- **Every claim in `wiki/` links a source page.** Opinions go in `ideas/`.
- **Frontmatter**: every note has `type`, `created`, `updated`. See templates for the rest.
- **Tags** (faceted, few): `topic/literacy`, `topic/assessment`, `topic/tutoring`, `topic/feedback`, `topic/policy`, `topic/curriculum-design`, `topic/professional-development`, `topic/ethics`, `topic/agents`, `topic/ai-and-learning`, `topic/ai-values-reflection` (students reflecting on the values behind their own AI use), `level/medical-education`, `level/higher-ed`, `level/k12`, `method/rct`, `method/qualitative`, `method/review`, `method/design-based`, and `#quick` on to-dos only (see *To-dos*). Add a new tag only if no existing one fits, and list it here.
- **Privacy**: meeting notes name colleagues. Entity pages for people hold roles and shared work only, nothing personal.
- **Never** delete, move or rewrite anything outside this vault. Kai's old vault (`~/Documents/Obsidian Vault`) is read-only.
