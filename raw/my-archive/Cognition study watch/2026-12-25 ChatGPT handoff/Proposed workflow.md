# Operational specification for the Claude AI Cognition Watch

## Purpose and scope

Find the best new primary empirical research on generative AI and human cognition in education, work and general populations. Prioritize direct cognitive, behavioral and physiological outcomes: cognitive offloading, cognitive surrender, over-reliance, metacognition, independent reasoning and performance, cognitive effort/load, learning, retention, transfer, critical thinking, attention, and error detection. Include human benefit, harm, mixed and null results. Favor informative controlled designs and credible causal evidence, while retaining relevant observational methods. Exclude reviews, editorials, viewpoints and purely attitudinal/self-report surveys (use reviews as discovery resources only). Distinguish AI-assisted task performance, immediate unassisted performance, delayed retention/transfer, measured cognitive effort, physiological proxies and self-reported cognitive load. Correlations and mediation are not proof of causal mechanisms.

## Independent search profile

All six clusters must be queried every successful daily run. Combine each with generative AI, LLM, ChatGPT, language model, AI-assisted or equivalent. Use AND/OR and date syntax where supported.

| Cluster | Fixed terms |
|---|---|
| A: Offloading and reliance | cognitive offloading, cognitive surrender, overreliance, automation bias, cognitive outsourcing, advice taking |
| B: Learning | learning, knowledge retention, delayed assessment, transfer, skill acquisition |
| C: Independent cognition | independent performance, unassisted performance, without AI, unaided, skill degradation |
| D: Effort | cognitive effort, mental effort, cognitive load, attention, working memory |
| E: Metacognition | metacognition, calibration, confidence, trust, error detection, verification |
| F: Reasoning | reasoning, critical thinking, problem solving, decision making, cognitive performance |

Maintain the six clusters as a stable baseline, but intentionally vary Claude's actual search strings and order. Generate at least one independent conceptual query without the words cognitive offloading or cognitive surrender. Useful supplementary constructs include cognitive engagement, effort allocation, epistemic vigilance, self-regulation, monitoring accuracy, reliance calibration, unaided post-test, fading, cognitive apprenticeship, cognitive reflection, decision quality, and task substitution. These are exploratory suggestions, not claims about existing papers. Retain the imported adaptive terms and their source/rationale (answer offloading, effort regulation, temporary upskilling, oversight-correction gap, ground-truth feedback, tactile detection-response task, dialogue act prevalence). Add up to three new evidence-backed terms in due weekly/monthly work; preserve fixed scope.

Use three complementary routes where available:
- Broad scholarly indexes (OpenAlex, Semantic Scholar or equivalent).
- Subject-specific datasets (PubMed/Europe PMC, ERIC, APA databases where actually accessible).
- Publisher/journal, conference and repository routes (arXiv, OSF/PsyArXiv, SSRN, publisher pages).

Try a direct index or official API where authorized and feasible; otherwise use domain-limited web/literature searches and accurately report limits. Use source routes differently from the ChatGPT monitor: emphasize actual forward citation or related-work graphs, recent indexing and alternative synonyms; rotate sources and seed papers. Explicitly confirm each cluster was queried, retry omitted high-priority queries independently, and distinguish zero results from uncertain retrieval. Do not treat ordinary search results as exhaustive database coverage, nor fabricate unique-candidate counts. Report blocked routes and fallback.

### Time windows

- Daily: last successful Claude daily stage minus at least 10 days; first independent run or missing date = preceding 30 days. Search publication, index and update dates where supported. Consider older newly discovered studies and substantive revisions.
- Weekly: every seven days since last successfully completed weekly search, or never completed. Search preceding 30–45 days, follow forward citations and related papers from 3–5 rotating verified core studies, explore alternatives. Use the actual citation index if available; otherwise title/related-paper searches with limitation noted. Start from Liu (arXiv:2604.04721), Siyan (arXiv:2610.09547), White (arXiv:2611.12019) and other strong seeds in the imported register; rotate for positive, negative, null and diverse designs.
- Monthly: every 30 days since last successful retrospective search, or never completed. Cover preceding 90 days (extend after a gap). Include late indexing, overlooked work, significant revised records and emerging terminology. Keep stages separate, only mark meaningfully completed. Partial work remains due.

## Screening and evidence extraction

Collect candidate identifiers before final screening. Merge DOI variants, normalized title/author, PMID and preprint/published versions only when evidence supports the match. Verify identity, authors, date, venue/status, DOI or stable URL using primary article/repository/official index metadata. Examine accessible abstract, methods and results; for top papers record sample, study design, comparison/control, AI conditions, outcome measure, outcome timing, actual finding and strength/limitation. Preserve exact effects only when verified. Qualify abstract-only, preliminary, indirect or unverified claims. Avoid interpreting snippets as full results or attributing a causal mechanism to mediation. Respect content access and rights. Store references/notes rather than redistribute copyrighted PDFs.

### Priority and alerts

- Must-read: direct core question, meaningful new evidence, design and measurement support the stated conclusion.
- Interesting: useful new evidence, design, population or mechanism, but limited directness, novelty or certainty. Notify only when especially valuable.
- Archive: relevant but limited novelty/evidence strength or indirect outcome; store verified identity with one-line reason, no alert.

Do not alert already alerted studies merely because they appear in another database or new publication venue. An existing unalerted study may be worth reporting if materially reclassified. Keep ChatGPT and Claude alert status distinct, including dates and versions. Mark new-to-Claude discoveries as not in the imported baseline only when true, but do not claim new-to-ChatGPT since the snapshot without later cross-check evidence. If later ChatGPT digests become available, compare paper IDs, not generated rankings. Track overlap and incremental unique value; do not make manual syncing a daily requirement.

## Obsidian and durable state

At setup inspect the selected vault and existing instructions, folder structure, note templates/frontmatter, link patterns, existing bibliography/idea notes and identifiers. Select the least intrusive existing locations, or create a dedicated watch subfolder with the user's authorization. Do not create another vault. Seed the living register from the provided full Markdown and machine-readable data, preserving all 68 inherited records, original priorities, date/alert history, caveats, search profile and logs. Mark every import as historical/inherited. Set Claude-specific daily/weekly/monthly completion dates to unknown/not run; do not transplant ChatGPT stage dates as Claude completion dates.

Maintain a canonical register with paper identifier(s), title, stable link, author/date/venue/status (unknown when unavailable), theme, priority, one-sentence finding/limitation, origin, verification status/date, discovery and notification dates by track, note path when present and version links. Use the vault's conventions (Markdown/frontmatter if applicable), keeping separate machine-readable state if useful. Keep dated run logs with actual queries/routes, date windows, clusters, candidate count/unknown, registered and alerted count, source limitations, storage destination and separate stage results. Retain at least 30 recent daily logs with compact monthly summaries thereafter; never discard records. Maintain a versioned backup or pending-delta queue only in an authorized durable location; don't assume cloud session files are persistent between runs.

**Note integration:** locate existing matching literature notes by normalized DOI/preprint/PMID and title before creating any note. Import the whole historical database into the dedicated register; don't bulk-create 68 low-context notes if existing notes already cover them or if vault conventions favor selective notes. For newly verified Must-read/especially useful Interesting papers, create/update paper notes with bibliographic metadata, research question, design/comparison, measurement, key findings and limitations, source links, verification status, and a concise relevance-to-my-work section. Archive records need not become individual notes unless vault convention requires it. Link to grounded existing idea/project notes only after reading them; say how the new evidence supports, complicates, conflicts with or extends the existing idea. Preserve contradictory/null evidence. Suggest new ideas as clearly labeled possibilities, not as the user's own beliefs. Prefer adding links from the paper note so Obsidian backlinks work; follow any established safe bidirectional-link practice, but don't rewrite existing idea notes or broaden permissions.

**Storage reliability:** at each start resolve current store access by actual read, reconcile pending entries and verify version/freshness. Use guarded/atomic writes when possible (read content/hash or current version, merge, stage validated temporary copy, replace only if unchanged); never overwrite user edits, never duplicate records. Verify saved content and identifiers by readback. If vault is unreachable, use a previously tested authorized persistent fallback (cloud file/connector), mark pending import, then reconcile idempotently when vault returns. If both unavailable, emit a compact recovery delta with newly verified/updated paper rows (even not alerted), log, stage status and adaptive terms; label deduplication partial, don't pretend saved. Do not advance incomplete stage dates or claim an empty successful scan where coverage was inadequate. Do not create additional scheduled tasks silently.

## Digest

Normally 1–3, max 5 justified papers; no minimum. Report only particularly important or valuable new alerts, not all archive entries. Give author/title, date, journal/status, DOI/stable link, relevance, design/sample/comparator/AI condition, actual cognitive outcome and timing, main result and important limitation. Concise, evidence-first; report in the user's preferred language (English for research alerts unless the vault/owner specifies otherwise). Note connections to existing ideas where grounded, distinguishing evidence from interpretation. For older finds explicitly mark older discovery. If no qualifying alerts and meaningful search and persistence succeeded, no user-facing digest if scheduler supports silence. Log quiet runs. Report material unresolved gaps and avoid repeating identical transient errors.

## Smoke tests (before relying on live recurring execution)

1. Parse all seed records: 68 rows and unique canonical IDs; cross-check raw original Markdown against CSV/JSON; preserve caveats and alert history.
2. Dry-run import and twice repeat it: no duplicate canonical paper IDs/notes, no existing notes overwritten, no invented metadata. Check an existing DOI with case/URL variations and an unalerted existing record (Wong & Qiu is now alerted; Wiles was unalerted in the seed).
3. Identify existing paper and idea note conventions, preview a verified note and a grounded link without changing unrelated ideas. Do not create test papers in the real literature register.
4. Test **actual scheduled background** access, not only interactive access, to selected vault and fallback; create a unique harmless diagnostic in dedicated watch folder, read back, remove or mark test-only. Test with computer availability constraints understood. Test fallback and idempotent reconciliation when one store is absent; ensure no fabricated completion date.
5. Execute one full baseline research run, verify search coverage, register write/readback and digest dedup behavior, log any partial stages. If scheduled-run verification is not possible now, report exactly what remains untested and how the first scheduled run can confirm it.
