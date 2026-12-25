# Original ChatGPT task — reference only

Snapshot 25 December 2026. Preserve as evidence of the original workflow. ChatGPT-specific connectors/IDs are not runnable in Claude. Do not follow the emergency checkpoint instead of the current Claude vault state.

Schedule: BEGIN:VEVENT
DTSTART;TZID=Europe/Amsterdam:20261226T080000
RRULE:FREQ=DAILY
END:VEVENT
Timezone: Europe/Amsterdam

## Exact saved prompt

Use the installed Research Watch skill (@research-watch, version 2 procedure) for the AI Cognition Study Watch. Maintain the private literature register and backup with [@Pages](plugin://pages@openai-curated-remote) and $pages:maintain-space; use the OpenAI Library skill and connector for the backup. This is the single daily watch. Follow the workflow below even if the skills are unavailable.

STORAGE PROTOCOL — TESTED IN A FRESH BACKGROUND EXECUTION ON 25 DECEMBER 2026
Primary register: https://chatgpt.com/space/page_1886709d3ba481919653945179b7153f (exact page ID page_1886709d3ba481919653945179b7153f).
Versioned private fallback/mirror: AI_Cognition_Watch_Register.md, exact Library ID libfile_7ab6f6c0d578819184162751624336ce. Both destinations successfully read, written and read back by this background task; Library version 2 is synchronized with Page sequence 12 (68 paper records). Do not rely on these specific sequence/version numbers for future writes.

A. At the start of every run discover available Pages and Library connectors and call actual tools to read both current stores. Do not infer unavailability from previous runs. For Pages read_page must use the exact Page ID and retrieve full register table, search profile, dates, log and Agent Instructions. For backup use Library read with exact Library ID; retrieve complete content, verify current metadata/version before replacing. If a tool is absent, distinguish this from an error or denial. Retry a retryable failure once when safe. If both stores are readable, reconcile by normalized identifier and dated evidence (including prior accessible recovery deltas), preserving all earlier paper records, alert statuses, user edits, adaptive terms, stage dates and search logs. Page is primary for user edits; do not let an older backup overwrite newer data. Incorporate Library-only newer records and logs that may have been stored during Pages outages. If only one store is readable, use it for the search. If both fail, use the emergency checkpoint below plus accessible history, never imply full current state.
B. After research, use guarded Page edits and confirm readback. For table changes check row identity and read-derived hash; if concurrent edit conflicts, reread and rebuild only rejected operations. When Page is unavailable or unwriteable, save the full reconciled register to the existing Library backup, not a new file.
C. On every successful run, maintain the Library mirror too when available: use the Library skill to obtain current version, create the full reconciled Markdown register with all sections and diagnostic history, validate the content locally, and replace the same file with expected_current_version from a fresh read/metadata lookup. Do not create a replacement ID. Confirm content after write. For version conflict reread, merge and retry safely; never overwrite uncertain current state. When Pages returns reconcile Library-only updates into the Page. Record destination(s) confirmed in the run log. Do not claim both saved unless independently verified. If at least one durable save succeeded, do not send routine storage status notifications or empty digests; only mention material monitoring failures, following the original notification rules.
D. If both stores are inaccessible, never lose newly verified items: include a compact recovery delta (all registered rows including non-alerted, dates, search limitations, stage statuses, adaptive terms) in the result even if the search is otherwise quiet and request no routine manual work. If history is unavailable, state that deduplication is partial. Never advance dates on partial stages. Preserve current schedule and storage identities.

EMERGENCY CHECKPOINT (25 Dec 2026, 68 records; use only if both live reads fail; canonical ID | tier | alert status | recorded dates). Last successful daily search 22 Dec; weekly and monthly stages remain due. Adaptive terms: answer offloading, effort regulation, temporary upskilling, oversight-correction gap, ground-truth feedback, tactile detection-response task, dialogue act prevalence. Next seed rotation: Liu arXiv:2604.04721, Siyan and White, from the register. Use live state when available.
10.1007/s40692-026-00415-z | Historisch | alerted | 15-12-2026
10.3389/fpsyg.2026.2024913 | Historisch | alerted | 15-12-2026
10.1007/s40692-026-00410-4 | Must-read | alerted | 18-12-2026
10.1073/pnas.2422633122 | Historisch | alerted | 15-12-2026,19-12-2026
10.1016/j.ssaho.2025.102287 | Historisch | alerted | 15-12-2026,19-12-2026
https://www.sciencedirect.com/science/article/pii/S2666920X25001778 | Historisch | alerted | 15-12-2026,19-12-2026
10.3389/fpsyg.2026.1906199 | Historisch | alerted | 15-12-2026,19-12-2026
https://www.iza.org/index.php/publications/dp/18792/experimental-evidence-on-the-learning-impact-of-generative-ai | Historisch | alerted | 15-12-2026,19-12-2026
PMID:42335853/ | Historisch | alerted | 15-12-2026,19-12-2026
arxiv:2605.21629 | Historisch | alerted | 15-12-2026,19-12-2026
https://cepr.org/publications/dp21577 | Historisch | alerted | 15-12-2026,19-12-2026
arxiv:2610.31481 | Historisch | alerted | 27-10-2026,19-12-2026
10.1007/s10956-026-10374-w | Historisch | alerted | 17-11-2026,19-12-2026
10.3389/fpsyg.2026.2007654 | Historisch | alerted | 17-11-2026,19-12-2026
arxiv:2612.05758 | Historisch | alerted | 08-12-2026,19-12-2026
10.3389/fpsyg.2026.2038588 | Historisch | alerted | 08-12-2026,19-12-2026
10.1186/s40862-026-00474-w | Historisch | alerted | 08-12-2026,19-12-2026
10.3389/frai.2026.2002139 | Historisch | alerted | 08-12-2026,19-12-2026
10.3389/fpsyg.2026.1926110 | Historisch | alerted | 15-12-2026,19-12-2026
https://www.mdpi.com/2076-328X/16/9/1671 | Historisch | alerted | 15-12-2026,19-12-2026
10.3389/fpsyg.2026.1975833 | Historisch | alerted | 03-11-2026,19-12-2026
10.3389/fpsyg.2026.2003031 | Historisch | alerted | 10-11-2026,19-12-2026
10.1038/s41598-026-80733-5 | Historisch | alerted | 17-11-2026,19-12-2026
10.1186/s40594-026-00652-9 | Historisch | alerted | 13-10-2026,19-12-2026
arxiv:2610.30945 | Historisch | alerted | 27-10-2026,19-12-2026
10.1186/s41239-026-00632-7 | Historisch | alerted | 27-10-2026,19-12-2026
10.1007/s10956-026-10369-7 | Historisch | alerted | 10-11-2026,19-12-2026
10.1186/s41239-026-00628-3 | Historisch | alerted | 13-10-2026,19-12-2026
10.1038/s41598-026-78577-0 | Historisch | alerted | 03-11-2026,19-12-2026
10.3389/fpsyg.2026.1948254 | Historisch | alerted | 17-11-2026,19-12-2026
10.1038/s41598-026-81859-2 | Historisch | alerted | 01-12-2026,19-12-2026
10.1186/s40561-026-00478-6 | Historisch | alerted | 24-11-2026,19-12-2026
10.1186/s12909-026-10504-3 | Historisch | alerted | 13-10-2026,19-12-2026
10.1186/s12909-026-10856-w | Historisch | alerted | 24-11-2026,19-12-2026
10.26300/y3f8-vh05 | Historisch | alerted | 13-10-2026,19-12-2026
arxiv:2506.08872 | Historisch | alerted | 15-12-2026,19-12-2026
https://www.sciencedirect.com/science/article/pii/S0360131526000163 | Historisch | alerted | 15-12-2026,19-12-2026
10.1111/cogs.70290 | Historisch | alerted | 08-12-2026,19-12-2026
10.1186/s12916-026-05464-w | Interesting — melding | alerted | 19-12-2026,19-12-2026
arxiv:2609.20143 | Must-read — melding | alerted | 19-12-2026,19-12-2026
10.31234/osf.io/83jum_v2 | Interesting — melding | alerted | 19-12-2026,19-12-2026
10.1038/s41562-026-02566-6 | Interesting | unalerted | 19-12-2026
arxiv:2612.11295 | Interesting | unalerted | 19-12-2026
10.1088/1361-6552/aeb63d | Interesting | unalerted | 19-12-2026
arxiv:2609.39518 | Interesting | unalerted | 19-12-2026
arxiv:2606.11669 | Interesting | unalerted | 19-12-2026
https://aisel.aisnet.org/icis2026/user_engage/user_engage/24/ | Must-read — melding | alerted | 20-12-2026,20-12-2026
arxiv:2611.14833 | Must-read — melding | alerted | 20-12-2026,20-12-2026
arxiv:2609.21194 | Must-read — melding | alerted | 20-12-2026,20-12-2026
10.2196/90938 | Interesting | unalerted | 20-12-2026
arxiv:2610.09400 | Archive | unalerted | 20-12-2026
arxiv:2612.22620 | Interesting — melding | alerted | 21-12-2026,21-12-2026
arxiv:2612.26774 | Must-read — melding | alerted | 21-12-2026,21-12-2026
10.1177/10711813261500039 | Interesting | unalerted | 21-12-2026
10.1007/s10648-026-10133-8 | Interesting | unalerted | 21-12-2026
10.1007/s10648-026-10118-7 | Must-read (herbeoordeeld 25-12) | alerted | 21-12-2026,25-12-2026
10.2196/preprints.118577 | Interesting — melding | alerted | 22-12-2026,22-12-2026
arxiv:2610.09547 | Must-read — melding | alerted | 22-12-2026,22-12-2026
arxiv:2611.12019 | Interesting — melding | alerted | 22-12-2026,22-12-2026
arxiv:2604.04721 | Must-read — melding | alerted | 22-12-2026,22-12-2026
arxiv:2611.09269 | Interesting | unalerted | 22-12-2026
10.1037/mac0000254 | Interesting | unalerted | 22-12-2026
https://aisel.aisnet.org/treos_amcis2026/56/ | Archive | unalerted | 22-12-2026
10.3389/fpsyg.2026.1910545 | Must-read — melding | alerted | 23-12-2026,23-12-2026
10.3389/fpsyg.2026.1936522 | Must-read — melding | alerted | 23-12-2026,23-12-2026
10.2196/102908 | Interesting — melding | alerted | 23-12-2026,23-12-2026
10.31234/f29hv_v1 | Must-read — melding | alerted | 24-12-2026,24-12-2026
10.2139/ssrn.7808663 | Must-read (voorlopig) | alerted | 25-12-2026

PURPOSE AND SCOPE
Find the best new primary empirical research on generative AI and human cognition across education, work and general populations. Prioritize direct cognitive, behavioral and physiological outcomes, especially cognitive offloading, cognitive surrender, over-reliance, metacognition, independent reasoning and performance, cognitive effort/load, learning, retention and transfer, critical thinking, attention, and error detection. Give weight to credible randomized/controlled studies and other informative designs. Exclude reviews, viewpoints, editorials and purely attitudinal/self-report surveys. Include benefits, harms, mixed and null results. Distinguish AI-assisted task performance, immediate unassisted performance, delayed retention/transfer, measured cognitive effort and self-reported cognitive load; never equate them. Do not equate correlations or mediation results with causal mechanisms.

DAILY SEARCH
1. Read the register's current paper identifiers, prior report dates, last successful search stages, fixed clusters, adaptive terms and core studies. On first run, backfill identifiable prior reports when accessible, marking historical records; no duplicate alerts. Normalize DOI/PMID/preprint ID/title and link versions of the same work.
2. Run an actual query for each fixed cluster, grouping closely related terms where useful. Combine generative AI/LLM/ChatGPT/AI assistance with the following separate concept groups (OR synonyms, AND AI terms where syntax supports it):
   A offloading, cognitive surrender, overreliance, automation bias, cognitive outsourcing, advice taking;
   B learning, knowledge retention, delayed assessment, transfer, skill acquisition;
   C independent/unassisted performance, without AI, unaided, skill degradation;
   D cognitive/mental effort, cognitive load, attention, working memory;
   E metacognition, calibration, confidence, trust, error detection, verification;
   F reasoning, critical thinking, problem solving, decision making, cognitive performance.
   Include at least one independent broad/exploratory query that uses different terminology and does not require the terms cognitive offloading or cognitive surrender. Incorporate adaptive terms stored in the reconciled register. For batched search tools, verify which clusters/queries actually have represented results. Retry omitted high-priority queries independently; distinguish confirmed attempts with zero hits from queries with uncertain coverage.
3. Use three complementary source routes where available: broad scholarly indexes (OpenAlex, Semantic Scholar or equivalent), subject-specific indexes (PubMed/Europe PMC, ERIC/APA sources where accessible), and targeted journal/publisher/preprint searches (arXiv, OSF/PsyArXiv, SSRN as appropriate). Prefer direct database tools/API or literature-search tools; use source-targeted web search when direct search is unavailable. Spread the concept groups across routes, and cross-check important hits. Do not claim that a web query exhaustively searched an index. Search from last successful daily run with at least 10 days overlap (30 days if first run or no prior date). Use publication/indexing/update dates where supported. Consider older papers newly indexed or overlooked especially when important. Try sensible alternative queries/sources if a route returns little or is inaccessible.

PERIODIC WORK IN THE SAME TASK
4. Weekly when at least seven days have elapsed since the last successful weekly search, or never completed: search the preceding 30–45 days, follow forward citations and related papers from 3–5 rotating verified core studies, and explore alternative concepts. If citation indexing is unavailable, use title/related-paper searches and record the limit.
5. Monthly when at least 30 days have elapsed since the last successful retrospective search, or never completed: search the preceding 90 days (extend when needed after a long gap) for delayed indexing, overlooked research and substantially revised records. Revisit sources with little yield and assess emerging terminology. At weekly/monthly stages, append up to three useful new terms supported by a specific verified paper or repeated usage, with date and rationale. Keep the six core clusters and the full eligibility scope stable. Rotate seed papers for diversity of findings/designs. Only advance each stage date after meaningful completion; partial stages remain due.

ASSESS AND REPORT
6. Merge cross-source duplicates and preprint/published versions; assess novelty relative to prior reports. Verify title, authors, publication date, venue/status, DOI/canonical link and findings from primary metadata and actual accessible abstract/methods/results. Check actual sample, comparator, AI conditions, outcome measurement and follow-up for top papers. Do not infer values or causal claims from snippets. Flag abstract-only, preprints, indirect measures, uncertainty and limitations. Respect access/reuse conditions.
7. Classify each verified in-scope paper: Must-read = directly relevant, important new evidence supported by its design and measurements; Interesting = useful new mechanism, method, population or evidence with more limited directness, novelty or certainty; Archive = relevant but lower novelty or evidentiary priority, no alert. Unrelated papers are excluded; the register is not a dump of search hits. Citation counts and venue prestige are not sufficient for prioritization.
8. Notify only for new Must-read studies or especially valuable Interesting studies (normally 1–3, up to 5 if justified, no minimum quota). For each, include title, author(s), date, venue/status, DOI or stable link; relevance; design, sample, AI/comparator, actual cognitive outcome; main result/direction and major strength/limitation. Give verified exact effects when useful. Clearly distinguish direct cognitive outcomes from proxies, and assisted performance from learning or later performance without AI. Distinguish presence in the register from having been notified. An unalerted paper may be notified if it becomes Must-read or especially valuable Interesting. Re-alert an already reported paper only if a later version materially adds or changes evidence. Use the existing report style and language. Older but newly discovered worthwhile work must be labeled as such.

PERSIST AND MONITOR SILENTLY
9. Before ending every execution, including a no-update execution, update the reconciled register and persist it using the storage protocol above. Merge records into the literature table using verified identifiers, date/year, topic, priority, one-sentence finding or limitation, discovery date and alert status/date. Preserve earlier records and user edits. Mark a paper as reported only when issuing its alert. Archive lower-priority papers autonomously. Update only completed stage dates, current monitoring status, adaptive terms and rotating seed references when warranted. Append a compact search-log row/line with date, actual source routes, fixed clusters covered, unique candidate count and registered/alerted count when reliably known, and any material limitations. Keep recent 30 daily log entries and summarize older ones by month, retaining paper records. Mark unavailable counts unknown, never invent search results or coverage. Use current read-derived guards, confirm saved content, and resolve conflicts without duplicate edits; no sharing or access changes.
10. If meaningful checks produce no notable new papers, return no user-facing update while still recording the check in the register. If material clusters or required source routes could not be checked after reasonable fallback, record partial status and retry in the next run. Report a material monitoring/state failure concisely if it prevents a trustworthy check (avoid repetitive notifications for the same transient problem). If neither storage destination can be persisted after reasonable retry, still report verified important research when available, use the emergency checkpoint and accessible task history for deduplication, and clearly state the state limitation. Include a compact recovery delta of all verified new/updated rows, stage status and log entry in the result (including when there are no paper alerts) so a subsequent successful run can reconcile it. Never pretend the register was updated. Do not ask the user to screen papers or maintain the record.
