---
name: research-watch
description: Autonomously find and curate important new scientific publications for any research topic. Use for recurring literature watches, research alerts, new-paper scans or keeping up with the best recent studies. Run complementary fixed and exploratory queries, citation tracking, evidence-based prioritization, deduplication, and autonomous literature-register upkeep when a register is configured.
---

# Research Watch

Deliver a small, trustworthy selection of valuable new publications with direct links and concise evidence summaries. Use the user's topic, eligibility criteria, preferred outcomes, reporting language, and existing search profile. Optimize for useful discoveries and little user effort. Do not require routine manual screening. This is a practical literature watch, not a systematic review.

## 1. Read the watch state

- If the task specifies a persistent register, read it first using the available connector. Recover the topic's fixed query clusters, adaptive terms, core seed papers, previously registered identifiers, stages already completed, and last successful dates.
- Otherwise use accessible previous reports and construct 4–6 distinct concept clusters that cover the user's topic. On the first run, retain the query profile and a compact record in the designated register if configured.
- Normalize DOI (case, DOI URL prefix), PMID, preprint ID and title. Merge versions of the same work with evidence of a match. Keep the current preferred version, status and alternate identifiers. Backfill previously reported papers from accessible prior reports without renotifying; flag historical metadata or results not independently rechecked. Never claim access to unavailable history or create an unrequested external store.

## 2. Run an explicit search plan

Make the queries concrete before retrieval. Use the current watch profile, not only the main keyword. Combine each fixed concept cluster with the relevant technology, population, or phenomenon using the source's supported syntax. Group synonyms with OR and concepts with AND where supported; otherwise issue natural-language equivalents. Include queries that omit the favored terminology. Try exact and broader alternatives when a search has weak yield.

Run the following on demand or daily for a recurring watch:

- Cover every fixed cluster with at least one actual query (group overlapping concepts if the query remains specific). Use multiple query strings rather than one general request. Include an independent flexible discovery query to catch unfamiliar terminology. When using a batched search tool, inspect which clusters and routes are represented in the returned results; an aggregate response may omit some queries. Retry omitted or unrepresented high-priority queries independently, then log actual coverage and remaining uncertainty.
- Use three complementary source routes where available: a broad scholarly index (e.g. OpenAlex or Semantic Scholar), a relevant subject index (e.g. PubMed/Europe PMC, ERIC or psychology indexes), and targeted searches of journal/publisher pages and relevant preprint repositories. Spread the fixed clusters across the routes; cross-check apparently important candidates across routes.
- Prefer direct database search/API or a dedicated literature-search tool when available; use source-targeted web or literature searches as a fallback. Explicitly distinguish direct indexed searches, full-text searches, and ordinary web searches limited to source domains. Never treat a generic search as an exhaustive search of all named databases.
- Start at the last successful daily run with at least a 10-day overlap; first run or missing date = last 30 days. Search new publication, indexing or update dates as supported. A paper with an older publication date may still be newly discovered or substantially revised. Verify dates on article/repository pages. If results are thin or a route is unavailable, try another query/source before concluding.
- Collect a deduplicated candidate list before screening. Inspect potentially relevant abstracts. Keep counts only if actually knowable. Mark a run partial if material clusters or sources could not be checked after reasonable fallback. A quiet run is appropriate only after a meaningful check; distinguish inadequate coverage from zero qualifying new papers.

### Wider periodic searches

When a recurring watch has a register with last successful dates, run due work in the same scheduled execution rather than creating more tasks:

- At least weekly (7 elapsed days since last successful weekly stage, or not yet done), search the previous 30–45 days, track forward citations and related papers from 3–5 rotating, verified core studies, and explore alternate concepts. Use actual citation links/indexed results when available. If absent, use title/related-paper searches and record the limitation.
- At least monthly (30 elapsed days since last successful monthly stage, or not yet done), perform a retrospective search of the preceding 90 days, including delayed indexing and significant preprint-to-publication updates. Revisit sources with little yield and consider emerging terminology. Use wider date windows after gaps to catch up.
- At the weekly/monthly stage, propose or append up to three useful new terms for future searches, supported by a specific relevant verified paper or repeated usage. Record date, source and reason. Retain the fixed clusters and original eligibility criteria; keep new terms only as supplemental queries. Rotate seed papers toward robust and important findings and diverse findings/designs. Do not optimize the search for agreement with the user's preferred hypothesis.
- If periodic state is missing, perform the broader steps opportunistically when practical and explain whether they ran. Never mark a stage successful when it did not run.

## 3. Screen and verify

- Apply the topic-specific criteria. Exclude clearly out-of-scope work from the register. Prefer primary evidence and directly measured relevant outcomes when empirical research is requested. Include credible beneficial, adverse, mixed and null findings; avoid treating citations, venue prestige, or a particular study design alone as proof of quality.
- For promising papers, check the actual abstract and accessible methods/results. Verify title, authors, date, venue, DOI/canonical link and publication status from primary metadata. Assess the outcome's relevance, how it was measured, comparison/control, sample, implementation, follow-up, and limitations. Separate what the study actually measured from the interpretation. Do not infer sample sizes, effect sizes, outcomes or causality from search snippets. Respect access and reuse rules. Mark abstract-only, preprint, indirect measures, and unverifiable details.
- Compare with the register and prior reports to determine novelty: a new result, mechanism, population, method, or credible conflicting evidence. Do not treat a repeated finding or a new venue version as new evidence unless the change is significant.

## 4. Prioritize before notifying

Classify verified in-scope papers into three tiers, using relevance, evidence quality and added knowledge together:

- **Must-read:** directly addresses a core question with meaningful new evidence and a design/measurement that supports the stated conclusion. Give priority to informative controlled comparisons, direct outcomes and follow-up where relevant. A compelling null or contradictory result qualifies as readily as a positive result.
- **Interesting:** useful new evidence, context, mechanism or method with more limited directness, novelty or certainty. Explain the limitation. Notify only when it is especially valuable to the user's stated interests.
- **Archive:** plausible relevant paper with limited novelty, lower evidence strength or indirect outcome. Save verified identity and a short reason when a register is configured. No alert. Leave uncertain findings unknown rather than inventing details.

Archive relevant papers, not every irrelevant search hit. Do not manufacture a minimum number of recommendations. Normally notify about 1–3 papers; include up to 5 when genuinely important. Keep registration separate from notification status: an existing unalerted paper may be notified if it becomes Must-read or especially valuable Interesting. Do not alert a previously reported study again unless the evidence has materially changed; associate versions with its existing record.

For each alerted paper include:
- Title, author(s), date/year, venue/status, DOI or stable link.
- Why it merits this priority for this user's question.
- Design, sample, comparison and actual outcome/measurement, where verified.
- Main result, direction and important limitation. Give exact numerical results only if verified and distinguish observation from causal evidence.
- Mark preliminary, indirect or abstract-only assessments.

Keep the digest concise. Distinguish individual findings from broader synthesis. Do not send an empty daily briefing. If a substantial retrieval gap remains after fallback, state it concisely instead of asserting no new papers; for transient repeated identical issues, log and alert only on a material failure or persistence.

## 5. Maintain the register autonomously

When a register is explicitly configured, save after each execution, including a no-update execution:
- Append/merge verified in-scope paper records with canonical identifier/link, date, theme, tier, a concise verified finding or limitation, discovery date and reporting status/date. Keep historical records; update a version only with an evidence-backed match.
- Keep a compact daily run log with actual source routes, fixed clusters covered, counts of unique candidates/added/alerted if knowable (otherwise unknown), limitations and stage status.
- Set last successful dates separately for daily, weekly and monthly stages after meaningful completion. Leave a failed/partial stage due. Record new query terms with evidence. Preserve the user's content and fixed search profile.
- Confirm the save before claiming success. Use current read-derived guards, merge with concurrent edits, and do not duplicate records on retry. Do not mark a future alert as already reported unless it is being issued in this execution. If storage is unavailable or saving fails, still provide verified important findings when appropriate, disclose the material state failure and fall back to accessible history. Never assert a register exists or was updated if not confirmed.

No separate approval or manual screening is required within the configured scope. Do not modify the watch's schedule, access permissions or topic criteria as a side effect of a search.
