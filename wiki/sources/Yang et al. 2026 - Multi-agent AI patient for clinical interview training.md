---
type: source
title: "Evaluating scaffolding-oriented multi-agent large language model system for clinical interview training"
authors: ["Luming Yang", "Haoxian Liu", "Siqing Li", "Rong Jia", "Yue Xiao", "Guanhua Chen", "Li Lu"]
year: 2026
kind: paper
language: en
venue: "npj Digital Medicine, 20 Dec 2026"
url: https://doi.org/10.1038/s41746-026-03083-6
doi: "10.1038/s41746-026-03083-6"
publication_status: "peer-reviewed"
evidence: empirical
design: "randomised controlled study, AI patient with tutor agents versus structured practice without an LLM"
sample: "100 medical students"
verified: true
raw: "[[raw/papers/Yang et al. 2026 - Multi-agent AI patient for clinical interview training]]"
read: abstract
status: ingested
found_via: "[[AI Cognition Observatory papers]]"
observatory_id: "doi:10.1038/s41746-026-03083-6"
tags: [topic/ai-and-learning, method/rct, level/medical-education, topic/tutoring]
created: 2026-12-26
updated: 2026-12-27
---
# Yang et al. 2026 - Multi-agent AI patient for clinical interview training

> [!summary]
> Medical students practised with an AI patient and an AI tutor that asked Socratic questions. They then did better in an exam with an AI patient only, mostly in communication, empathy and history taking. Diagnostic accuracy did not differ.

> [!note] Read from: abstract
> Checked on 2026-12-26. The observatory agent read the full text; this note was written from the abstract and the observatory record.

> [!note] Added 2026-12-27 from the AI Cognition Observatory (which read the full text)
> - The control group only read cases and never practised with a simulated patient, so the AI group had also practised the exam format.
> - The platform's own AI scored the exam, which had one case.

## Key claims
- An AI patient with a questioning tutor improved interview skills in a later exam without the tutor, not diagnostic accuracy → [[LLM virtual patients]] · [[Socratic questioning]]
- Caveats: The exam was also with an AI patient, not a human, and there was no later test. According to the observatory, 95 students finished.

## Concepts and entities
[[LLM virtual patients]] · [[Socratic questioning]]

## Connection to Kai's work
Claude's reading, not Kai's: A design close to [[LEAP troubleshooting chatbots]] (simulation plus Socratic prompts), and a possible example for communication teaching in medicine.

## Found via
[[AI Cognition Observatory papers]]
