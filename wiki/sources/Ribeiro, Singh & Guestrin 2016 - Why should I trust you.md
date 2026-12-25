---
type: source
title: "\"Why should I trust you?\": explaining the predictions of any classifier"
authors: ["Marco Tulio Ribeiro", "Sameer Singh", "Carlos Guestrin"]
year: 2016
kind: paper
language: en
venue: "KDD 2016"
url: https://arxiv.org/abs/1602.04938
doi: "10.1145/2939672.2939778"
publication_status: "peer-reviewed"
raw: "[[raw/papers/Ribeiro, Singh & Guestrin 2016 - Why should I trust you]]"
read: partial
status: ingested
tags: [topic/literacy]
created: 2026-12-25
updated: 2026-12-25
---
# Ribeiro, Singh & Guestrin 2016 - Why should I trust you

> [!summary]
> Introduces LIME, a method that explains individual predictions of a model. Source of the husky and wolf example: a classifier that seemed to recognise wolves was in fact using snow in the background. The authors trained this bad classifier on purpose, to test whether people would notice.

**Partly read** (only the husky experiment, via an automated summary of the full text).

## Key claims
- The classifier was trained on 20 images picked so that wolves had snow behind them and huskies did not
- Of 27 graduate students with machine learning training, 10 trusted the bad model before seeing explanations and 3 after; 12 named snow or background as a feature before, 25 after → [[Automation bias]]
- Vault note: it shows that a model can be right for the wrong reason and that people may miss it. It is not evidence about writing style

## Concepts and entities
[[Automation bias]] · [[Critical evaluation of AI output]]

## Used in
- [[Hybrid writing with AI – modes of control and your own style]]
