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
| `ideas/` | Kai's own thinking | Kai. Claude may add links and suggestions in a callout, never rewrite. |
| `projects/<name>/` | Active work: hub note (`type: project`) + outputs (`type: output`) | Kai, Claude on request |
| `areas/` | Ongoing responsibilities (Teaching, Research, Networks) | Kai |
| `archive/` | Finished or paused projects | Kai |
| `maps/` | Maps of content and `.canvas` boards | Claude on request |
| `bases/` | `.base` views | Claude on request |
| `templates/` | Note templates, one per `type` | Claude on request |

**Papers vs articles (defined 2026-12-09).** `kind: paper` = scholarly publication: peer-reviewed journal or conference paper, academic book or chapter, or a preprint (marked as preprint). Stub goes in `raw/papers/`. Everything else from outside (reports, policy and guidance documents, frameworks, institutional web pages, blogs, news pieces, tools) goes in `raw/articles/` with a more specific `kind` (report, policy, guide, blog, article, tool). In index.md, papers are listed under *Papers*; policy, guidance and frameworks under *Policy documents*; blogs, posters and web pieces under *Articles and talks*.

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
- **Tags** (faceted, few): `topic/literacy`, `topic/assessment`, `topic/tutoring`, `topic/feedback`, `topic/policy`, `topic/curriculum-design`, `topic/professional-development`, `topic/ethics`, `topic/agents`, `topic/ai-and-learning`, `level/medical-education`, `level/higher-ed`, `level/k12`, `method/rct`, `method/qualitative`, `method/review`, `method/design-based`. Add a new tag only if no existing one fits, and list it here.
- **Privacy**: meeting notes name colleagues. Entity pages for people hold roles and shared work only, nothing personal.
- **Never** delete, move or rewrite anything outside this vault. Kai's old vault (`~/Documents/Obsidian Vault`) is read-only.
