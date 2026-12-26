---
type: log
title: "AI cognition watch log"
status: archived
created: 2026-12-25
updated: 2026-12-25
---
# AI cognition watch log

> [!warning] Archived on 26 December 2026
> Replaced by [[AI Cognition Observatory papers]]. Kept as it was, no longer updated.

Search history of Claude's daily watch. Papers are in the [[AI cognition watch register]]. ChatGPT's own search log is in `raw/my-archive/Cognition study watch/2026-12-25 ChatGPT handoff/`.

## Stage dates
A date changes only when that search was really completed.

| Search | How often | Last completed | Next window starts |
|---|---|---|---|
| Six clusters plus free exploration | daily | 2026-12-25 | 2026-12-15 |
| Citations and related work | every 7 days | 2026-12-25 | due 2027-01-01, 45 days back |
| Look back for missed papers | every 30 days | 2026-12-25 | due 2027-01-24, 90 days back |

## Extra search terms
Added on top of the fixed clusters, each from a paper in the register.

| Term | From | Added |
|---|---|---|
| answer offloading | Maier et al., arXiv:2609.20143 | ChatGPT, 2026-12-19 |
| effort regulation | Ratajczyk et al., doi 10.31234/osf.io/83jum | ChatGPT, 2026-12-19 |
| temporary upskilling | Wiles et al., doi 10.1038/s41562-026-02566-6 | ChatGPT, 2026-12-19 |
| oversight-correction gap | Kelch, ICIS 2026 | ChatGPT, 2026-12-20 |
| ground-truth feedback | Jones et al., arXiv:2611.14833 | ChatGPT, 2026-12-20 |
| tactile detection-response task | White et al., arXiv:2611.12019 | ChatGPT, 2026-12-22 |
| dialogue act prevalence | Siyan et al., arXiv:2610.09547 | ChatGPT, 2026-12-22 |
| scaffold-first, human-first | Fan et al., doi 10.21203/rs.3.rs-11417031 | Claude, 2026-12-25 |
| intrinsic / extraneous cognitive offloading | Liebenwein et al., doi 10.31234/6e2d2 | Claude, 2026-12-25 |
| productive friction, epistemic friction | Su et al., arXiv:2610.01518 | Claude, 2026-12-25 |

## Seed papers for citation tracking
Rotate 3–5 a week, mixing positive, negative and null results.
- Next: Contractor & Reyes, Barcaui, Maier (arXiv:2609.20143), Fan (human-first learning), Kewenig (arXiv:2610.30945)
- Followed 2026-12-25 (OpenAlex, citing papers since 10 November): Bastani (862), Liu (23), Wong & Qiu (11), Siyan (0), White (0)

## Candidates to look at
Not in the register yet.
- Fan et al. (human-first learning): read the full text; time between withdrawal and the final test, and the 107 students not analysed
- Bilen et al. 2026, "Critical thinking in human-AI collaborations" (SSRN): no stable link found yet
- "No AI, AI Before, AI After, or AI Throughout?" (arXiv, 23 Dec 2026; 103 workers): identifier not found yet; engagement was self-reported
- "Calibrating reliance on generative AI without feedback" (doi 10.1037/tmb0000249): still no record found

Screened out, don't look again unless something changes:
- Wu et al., logic puzzles (arXiv:2608.23543) and Zellner & Nov, disclaimers (arXiv:2612.07938): the AI was scripted or simulated, not generative
- "Miscalibrated AI improves human calibration" (arXiv:2611.23618): image classifier, not generative
- Pyelshak et al., AI tutors and metacognitive monitoring (Zenodo): self-published, not verified

## Runs
Newest at the top. Keep 30 daily entries, then one summary line per month.

### 2026-12-25 stopped
- Kai stopped the daily search after the first run. The register and notes stay as they are; the due dates above no longer apply.

### 2026-12-25 first run (daily + weekly + monthly)
- Windows: daily 25 November–25 December; citations since 10 November; look back from 26 September.
- Clusters: A–F all queried, plus one free query (task substitution, effort allocation, monitoring accuracy, decision quality, cognitive apprenticeship, reliance calibration, productive struggle, persistence).
- Routes that worked: OpenAlex (search and citing papers), arXiv API, Europe PMC, PubMed (1 combined query, 10 hits), Consensus (2 queries), web search (1), opening arXiv PDFs, Research Square and RMD Open.
- Limits: ranked automatically by title and abstract, then read by hand from the top, so a relevant paper with an unusual abstract can be missed. Look back: OpenAlex mostly on titles, arXiv without cluster F. Semantic Scholar not used. ERIC and APA databases not reached.
- Candidates: about 2,200 unique titles after merging; about 45 abstracts read.
- Result: 23 new papers in the register (12 Interesting without a note, 4 Archive, 7 with a note). Reported to Kai: 4 (Fan, Li, Kremer, Liebenwein).
- Backlog: 3 ChatGPT papers checked at the source and given a note (Liu, Maier, Siyan). 28 left unchecked.
- First scheduled run: reading, writing and pushing worked.

### 2026-12-25 setup (no search)
- 68 papers imported from the ChatGPT handoff: 37 already had a note in the vault, 31 are in the register only.
- Routes tested: PubMed connector works; Consensus works (covers Semantic Scholar, OpenAlex and PubMed); arXiv pages and web search work.
- Search APIs opened by Kai the same day and tested: OpenAlex (including who cites a paper), Crossref, Europe PMC and arXiv search work. Semantic Scholar answered "too many requests" (429); retry later, use OpenAlex for citations meanwhile.
