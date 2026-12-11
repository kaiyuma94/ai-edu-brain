---
type: draft
date: ""
date_estimated: false
language: en
project: "[[Cluster DAT AI education]]"
status: draft
summary: "90-minute workshop plan on AI's environmental impact built around the SCALE check. Project link assumed."
raw: "[[raw/my-archive/AI onderwijs/Environmental AI literacy workshop]]"
created: 2026-12-11
updated: 2026-12-11
---
# Ecological AI literacy workshop – plan

## Objectives

We should educate colleagues about AI’s environmental impact through **ecological AI literacy**, not through token policing or guilt about individual prompts.

The objective is to help people:

- Understand where AI’s environmental impacts come from.
- Distinguish relatively light uses from computationally intensive ones.
- Select an appropriate tool for the task.
- Make deliberate choices without becoming afraid to use AI productively.

This is important because both sides of the debate contain some truth. AI has a significant and rapidly growing system-level footprint: the International Energy Agency expects global data-centre electricity consumption to increase from approximately 485 TWh in 2025 to 950 TWh in 2030, with consumption from AI-focused data centres tripling. At the same time, simple text queries have become much more efficient. Video generation, advanced reasoning and agentic tasks can consume hundreds or thousands of times more energy per query than simple text generation. The educational message must therefore be: **not all AI use is equal; purpose, modality and scale matter.** See the [IEA’s updated analysis of energy and AI](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary). ([IEA](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary "Executive summary – Key Questions on Energy and AI – Analysis - IEA"))

We should not present a universal figure for “the footprint of one prompt.” Google, for example, estimated that a median Gemini text prompt used 0.24 Wh in May 2025, but it also stated that the result will change as models and user behaviour evolve and that the figures were not independently verified. Estimates also depend on what is included: chips, CPUs, idle capacity, cooling, electricity sources, water and hardware production. See Google’s [methodology for measuring AI inference](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference). ([Google Cloud](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference "Measuring the environmental impact of AI inference | Google Cloud Blog"))

Research comparing AI tasks confirms that energy use can differ by orders of magnitude. One study found that image generation used considerably more energy than the text tasks it tested, while generated text length also affected energy consumption. This means that unnecessarily long output is not free, especially in high-volume systems, but asking occasional users to minimise every token is the wrong educational priority. See [_Power Hungry Processing: Watts Driving the Cost of AI Deployment?_](https://arxiv.org/abs/2311.16863). ([arXiv](https://arxiv.org/html/2311.16863v3 "Power Hungry Processing: Watts Driving the Cost of AI Deployment?"))

---

## What we should teach

Every participant should leave the programme able to apply the following **SCALE check** before or during material AI use.

### S — Scale

Is this a one-off interaction, or will it run hundreds, thousands or millions of times?

A small action can become material when it is built into an automated workflow. Recurring document processing, customer-facing AI and autonomous agents deserve more attention than an occasional email draft.

### C — Complexity

Does the task need simple text, advanced reasoning, image generation, video generation or an agent?

Employees should understand that changing modality or enabling a long-running process can matter much more than removing a few words from an answer.

### A — Adequacy

What is the least resource-intensive option that reliably meets the quality, safety and accessibility requirements?

The right answer may be a template, a search, conventional software, a smaller specialist model or a frontier model. “Always use the smallest model” is too simplistic: a weak result that causes errors and repeated work may not be sustainable.

### L — Legitimate value

What useful outcome will this use create?

AI experimentation can have value, but recurring or intensive use should have a clear purpose. The aim is not to prevent use; it is to connect computation with a meaningful result.

### E — Existing assets

Can an existing answer, template, dataset, image or shared resource be reused?

Reusing a good result can be more meaningful than repeatedly regenerating almost identical outputs.

---

## Recommended education programme

### 1. Run a 90-minute core workshop

Use collaborative exercises rather than a lecture.

| Time          | Activity                                  | Intended outcome                                                       |
| ------------- | ----------------------------------------- | ---------------------------------------------------------------------- |
| 0–10 minutes  | Anonymous myth-and-fact quiz              | Reveal existing assumptions without judging participants               |
| 10–25 minutes | Map the AI lifecycle                      | Connect devices, models, data centres, electricity, water and hardware |
| 25–40 minutes | Compare types of AI use                   | Understand why model, modality, scale and infrastructure matter        |
| 40–65 minutes | Apply the SCALE check to scenarios        | Practise making realistic decisions                                    |
| 65–80 minutes | Identify one change in participants’ work | Translate learning into action                                         |
| 80–90 minutes | Repeat the quiz and record the action     | Measure learning and establish follow-through                          |

Useful scenarios include:

- Drafting one internal email.
- Summarising 50,000 documents every month.
- Generating 20 alternative campaign images.
- Producing several short AI videos.
- Deploying an agent that can perform up to 100 iterations.
- Repeatedly regenerating a result instead of reusing an approved version.

Ask participants to rank the cases by likely impact, identify missing information and suggest a proportionate alternative. Do not require them to calculate exact carbon emissions.


### 2. Reinforce learning after the workshop

A one-off awareness session is unlikely to produce lasting change by itself. Participants should receive:

- A one-page SCALE reference card.
- One practical AI sustainability case each month.
- A 30-day reminder about the action they selected.
- A short team discussion about what worked and what remained difficult.
- Updated facts when measurement methods or services change.


Evidence from other professional settings suggests that feedback usually produces small-to-moderate improvements and is more useful when combined with education and a concrete action plan. Although the evidence comes mainly from healthcare practice, the mechanism is relevant: people need to see their decisions, understand the desired practice and know what to do next. See the [Cochrane review of audit and feedback](https://www.cochrane.org/evidence/CD000259_audit-and-feedback-effects-professional-practice). ([Cochrane](https://www.cochrane.org/evidence/CD000259_audit-and-feedback-effects-professional-practice "Audit and feedback: effects on professional practice | Cochrane"))

Use aggregated or team-level examples. Do not introduce individual AI-use rankings or sustainability leaderboards.

---

## Existing programmes to draw from

The programme does not need to be invented from scratch.

The European Commission’s [GreenComp framework](https://joint-research-centre.ec.europa.eu/greencomp-european-sustainability-competence-framework_en) recommends developing knowledge, skills and attitudes together, with particular emphasis on systems thinking, critical thinking and agency. This is a useful basis for defining the learning outcomes. ([Joint Research Centre](https://joint-research-centre.ec.europa.eu/greencomp-european-sustainability-competence-framework_en "GreenComp: the European sustainability competence framework - Joint Research Centre"))

The [Carbon Literacy Project](https://carbonliteracy.com/) offers a model for contextual workplace education that combines climate knowledge with individual and collective action. An evaluation at ITV and Opera North found increased knowledge and evidence of more climate-conscious behaviour, while also concluding that training is constrained when people cannot change the surrounding systems or technologies. We should borrow its combination of contextual learning, discussion and action planning rather than simply reproduce generic climate content. See the [Carbon Literacy workplace evaluation](https://carbonliteracy.com/wp-content/uploads/2022/04/Evaluation-of-Carbon-Literacy_Final-1.pdf).

[Climate Fresk](https://climatefresk.org/world/) demonstrates the value of collaboratively mapping cause-and-effect relationships rather than presenting a long lecture. The [Digital Collage](https://digitalcollage.org/) applies a similar workshop format specifically to digital technology and AI. It is directly relevant for Green Teams and is available in several languages, including English and Dutch. These formats are strong sources of facilitation ideas, although participation figures should not be mistaken for proof of sustained behaviour change. ([Climate Fresk](https://climatefresk.org/world/?utm_source=chatgpt.com "Climate Fresk (world) - Climate Fresk"))

---

## Messages to use—and avoid

| Use                                                            | Avoid                                                         |
| -------------------------------------------------------------- | ------------------------------------------------------------- |
| “Not all AI use has the same impact.”                          | “Every prompt is damaging the planet.”                        |
| “Purpose, modality and scale matter.”                          | “Never thank a chatbot.”                                      |
| “Use the least intensive option that reliably meets the need.” | “Always make the output as short as possible.”                |
| “Small actions can become important when automated at scale.”  | “One prompt always equals a fixed amount of water or carbon.” |
| “Environmental figures have boundaries and uncertainties.”     | “This model is green.”                                        |
| “AI can be valuable and still require deliberate choices.”     | “Responsible use means avoiding AI.”                          |

The tone should be factual, proportionate and non-judgemental. Alarmism will reduce trust; trivial tips will reduce credibility.

---

## What we should produce in addition to the workshop

1. **A dated fact sheet** explaining the AI lifecycle, the difference between task types and the uncertainty of per-prompt estimates.
2. **A 90-minute facilitator deck** built around the SCALE check.
3. **Five scenario cards** based on actual uses within the organisation.
4. **A one-page participant reference card.**
5. **A short pre- and post-workshop assessment.**
6. **A 30-day follow-up form** asking whether participants applied their selected action and what prevented them from doing so.

Pilot the workshop with 12–20 participants. Use their questions to improve the scenarios, remove confusing statistics and identify which practices employees can realistically change.

Success should be measured through demonstrated judgment, not attendance alone. Participants should be able to rank cases, explain why estimates differ, identify the variables that matter and apply the SCALE check to their own work. The long-term objective is a workforce that can make informed ecological choices about AI—without guilt, false precision or unnecessary restrictions.



# Meeting 17 aug


---
Wiki summary: [[Kai - Ecological AI literacy workshop plan]]
Idea extracted: [[Ecological AI literacy without guilt]]
