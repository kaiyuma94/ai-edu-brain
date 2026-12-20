---
type: idea
date: 2026-12-19
date_estimated: false
language: en
project: ""
status: seed
summary: "A set of agents that keeps a live database of peer-reviewed med ed papers on a topic up to date, built as a Claude skill plus a scheduled task."
related: ["[[ASReview]]", "[[Automation bias]]"]
tags: [topic/agents, level/medical-education]
created: 2026-12-19
updated: 2026-12-19
raw: ""
---
# Agent-curated living literature database for medical education

> [!note] Captured by Claude from a chat with Kai on 2026-12-19, at Kai's request. The idea is Kai's; the research notes below are Claude's and are not yet ingested as wiki sources.

## The idea
An automated way to retrieve papers on a particular subject, with a set of agents curating a **live database of peer-reviewed papers** on that topic. New papers come in on a schedule, get screened against fixed criteria, have their key data extracted, and are stored as queryable records.

Sources Kai wants: **PubMed**, **preprint servers (medRxiv/bioRxiv)**, ideally **ERIC**, and possibly **Consensus**.

## Is STORM useful? Mostly not
STORM (Stanford OVAL, Shao et al. 2024) writes a single Wikipedia-style article from scratch: it simulates writer–expert conversations from several perspectives, builds an outline, then writes. Co-STORM (EMNLP 2024) adds a human in the loop and a live mind map.

It doesn't fit the core of this idea:
- it produces one article, not an ongoing pipeline with records
- it searches the general web, not PubMed, and doesn't know what "peer-reviewed" means
- it doesn't run on a schedule or track what's new
- its agents look for interesting angles; screening has to apply fixed criteria consistently, with an audit trail

What carries over: **multi-perspective questioning** is useful when *designing* the search (finding terms and sub-topics), not in the ongoing curation. For a synthesis layer on top of the database, [PaperQA2](https://github.com/Future-House/paper-qa) or [OpenScholar](https://openscholar.allen.ai/) fit better than STORM.

## What the evidence says about the method
> [!info] Claude's research notes (web search, 2026-12-19)
> **The consensus:** a pipeline that runs stage by stage and keeps humans involved, not an autonomous multi-agent swarm.
>
> 1. **Search: don't let an agent write the Boolean query on its own.** Prompt-based LLM queries find roughly 10–40% of the relevant studies, against the 80–90% a review needs ([AutoBool, Wang et al. 2026](https://arxiv.org/abs/2602.00005)). Let an agent brainstorm terms and MeSH headings, then test the query against 10–20 known "seed" papers, freeze it and version it.
> 2. **Screening is where LLMs are strongest.** Sensitivity is high but precision low ([Sciurti et al. 2025, RSM](https://doi.org/10.1017/rsm.2025.10044)). otto-SR reached 96.7% sensitivity vs 81.7% for humans, with similar specificity ([Cao et al. 2025](https://www.medrxiv.org/content/10.1101/2025.06.13.25329541)). LLM–LLM ensembles (include if either says include) reached perfect sensitivity with 37–99% less workload ([Sanghera et al.](https://www.phc.ox.ac.uk/publications/publication_modal/2093498)). → Use two passes with an asymmetric rule (exclude only when confident), send uncertain papers to Kai, and calibrate against a gold set Kai labelled himself.
> 3. **Extraction is the weakest link.** otto-SR reported 93% accuracy, but AgentSLR found no model above 0.67 field-level F1, and its authors call the output a "correctable starting point" ([AgentSLR 2026](https://arxiv.org/abs/2603.22327)). → Force extraction into a fixed schema and mark records "unverified" until checked.
> 4. **Separate stages beat end-to-end automation.** Errors pile up across stages, so design and evaluate each stage separately. Cost doesn't predict quality: an open model performed about as well as GPT-5.2 at around 1% of the cost (AgentSLR). The closest existing example is an [AI-assisted living evidence database for conservation science](https://www.cambridge.org/engage/coe/article-details/68e52a47bc2ac3a0e0c0eda8), with 97% recall against a prior manual review.
> 5. **Governance.** RAISE, endorsed since Nov 2025 by Cochrane, Campbell, JBI and CEE ([position statement](https://pmc.ncbi.nlm.nih.gov/articles/PMC12594113/)): the people doing the synthesis stay responsible, report which parts used AI, and validate each automated step. Reporting follows [PRISMA-LSR](https://pmc.ncbi.nlm.nih.gov/articles/PMC12036629). (Not the same RAISE as [[Npuls 2026 - RAISE raamwerk risicobeoordeling AI]].)

## Proposed pipeline
1. A human-validated, frozen Boolean query per source, run on a schedule
2. Deduplication against the database's "seen" list (DOI first, then normalised title)
3. Dual-pass LLM screening with an asymmetric rule; uncertain papers go to Kai
4. Schema-constrained extraction (design, population, intervention, outcomes, setting), flagged "unverified"
5. Retraction and update checks (Crossref / Retraction Watch); preprint → published tracking
6. Monthly quality control: Kai re-screens a random 5–10% of exclusions, especially after a model changes
7. Everything logged: query version, criteria version, model, each decision

## Sources and access (checked 2026-12-19)
| Source | Role | Access from Claude | Watch out for |
|---|---|---|---|
| PubMed | Backbone (Boolean + MeSH, filtered on date added) | Connector works | Covers the core med ed journals |
| medRxiv / bioRxiv | Separate preprint watch list | Connector, but date + category filters only, no keyword search | Europe PMC indexes preprints *with* keyword search; preprints aren't peer-reviewed, so keep them in their own tier and promote them once published |
| ERIC | Education-side coverage | No connector; free API (`api.ies.ed.gov/eric`) blocked by network settings | Peer-review flag is per journal, not per article |
| Consensus | Check for gaps, not primary surveillance | Connector works | Relevance-ranked, so not reproducible; papers only Consensus finds point to gaps in the query. Plan limits apply |

To unlock ERIC and Europe PMC: allow `api.ies.ed.gov` and `www.ebi.ac.uk` under Settings > Capabilities on claude.ai. For a publishable review, BEME-style guidance also expects Embase, PsycINFO and/or Scopus or Web of Science (via the UMCG library).

## How to build it in Claude
- **Skill** = the protocol: queries, inclusion/exclusion criteria word for word, screening rules, extraction fields, integrity checks, logging. Versionable.
- **Scheduled task** = the rhythm: "every Monday, run the skill for topic X, add new papers, notify me if anything is in 'unsure'". Each run starts fresh, so the database itself holds the state (seen IDs, date of the last run).
- Database: a Claude spreadsheet artifact (exports to Excel), or a file in a local folder (Mac must be on).
- **Calibrate first:** one or two runs by hand, with Kai checking 30–50 screening decisions, before freezing the criteria into the skill.

## Open questions
- Which topic, and what makes a paper in or out?
- Where should the database live?
- How often to run it: weekly or monthly?
- Do the PubMed and other connectors work inside scheduled runs? (Test before relying on it.)
