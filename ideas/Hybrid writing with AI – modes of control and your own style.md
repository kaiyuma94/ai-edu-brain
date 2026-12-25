---
type: idea
date: 2026-12-25
date_estimated: false
language: en
project: "[[Faculty AI in education]]"
status: seed
summary: "For the PhD writing workshop: modes of hybrid writing by who is in control, linked to task offloading, and why describing your own style may beat letting an LLM learn it from your texts."
related: ["[[AI writing workshop for GSMS – plan]]", "[[Levels of human control]]", "[[Offloading regulation]]", "[[Human-AI collaboration patterns]]", "[[Writing as a process]]", "[[Hybrid intelligence]]", "[[Context engineering]]"]
tags: [topic/literacy, topic/ai-and-learning, level/higher-ed]
created: 2026-12-25
updated: 2026-12-25
---
# Hybrid writing with AI – modes of control and your own style

For the writing workshop for PhD students, prepared with a colleague. Existing plan: [[AI writing workshop for GSMS – plan]].

## The ideas (Kai, 2026-12-25)
*Kai's words, lightly edited for language.*

### 1. Hybrid writing
Talk about human-machine interaction according to Molenaar (human in the loop etc.) in the context of writing, and in relation to task offloading. Different ways of hybrid writing:

- **Human as final check:** you let the LLM write the text for you.
- **Human leading:** you write in big strokes.
- **Human writes:** you write it completely yourself and let the LLM fine-tune the text.

### 2. Teaching an LLM your style
You load different pieces of text you wrote yourself and "teach" the LLM what your style is. The downside is that you don't know which patterns the LLM will take. This is like the example of the husky in the snow. It is better to identify yourself what makes your writing unique, put that into words and prompt the LLM as such. You can let the LLM analyse.

> [!tip] Additions suggested by Claude
> - **Fourth mode (Kai agreed, 2026-12-25): AI as questioner.** AI asks questions or gives feedback but writes nothing. Kai agreed before seeing the evidence below, which is mixed.
> - **Choose a mode per writing task, not per paper.** Offloading a grammar check differs from offloading the argument.
> - **Exercise for idea 2:** describe your style yourself, let AI analyse your texts, compare the two, then write the prompt.

## What the papers say (Claude)

> [!info] Hybrid writing and offloading
> - **Molenaar's levels are about teachers.** Six levels divide control between teacher and AI: teacher only, teacher assistance, partial, conditional, high and full automation. Applying them to a writer is Kai's own step. Sources: [[Molenaar 2022 - Towards hybrid human-AI learning technologies]] (level names via a [later article](https://revistas.usal.es/tres/index.php/eks/article/download/33610/30894?inline=1)), [[Levels of human control]].
> - **Final check is not simply the weakest mode.** Students who judged AI text did better on later unaided work (d ≈ 0.35) than students whose own draft was evaluated by AI, or who used no AI. The benefit was concentrated in students with a low tendency to depend on AI; others handed the judging back to AI. Source: [[Fan & Chang 2026 - Telling students to evaluate does not make it happen]].
> - **Challenge to the fourth mode.** In the same study, the closest condition (student drafts, AI evaluates) did not come out ahead. It is not identical: AI that asks questions was not tested.
> - **What you offload matters.** Open AI use gave the best assisted drafts, but bounded use with reflection went with better writing without AI. Offloading ideas and reasoning was linked to weaker independent thinking. Six classes, not randomised. Source: [[Chen 2026 - Layer-sensitive cognitive offloading in AI-assisted writing]]. See [[Offloading regulation]].
> - **Modes can alternate.** Of 10 doctoral students, those who worked back and forth with AI tended to write better. Source: [[Nguyen et al. 2024 - Human-AI collaboration patterns in AI-assisted academic writing]].
> - **"Only fine-tuning" can change your voice.** Polishing reduced hedging and self-mention. This links idea 1 to idea 2. Source: [[McKinley 2026 - Beyond polishing]].

> [!info] Teaching an LLM your style
> - **The husky example** comes from a classifier that was trained badly on purpose, to see whether people would notice. It works as a warning, not as proof that LLMs do this with style. Source: [[Ribeiro, Singh & Guestrin 2016 - Why should I trust you]].
> - **Samples help, but imitation stays weak,** and more samples hardly help. The authors also call personal style hard to specify in a prompt, which challenges Kai's alternative. Source: [[Wang et al. 2025 - LLMs still struggle to imitate everyday authors]].
> - **Support for describing style:** style prompts beat giving the text itself, but a trained model wrote those prompts. Letting an LLM describe style freely risks bias and hallucination. Source: [[Kim & Jurgens 2026 - Style-eliciting prompts]].

> [!question] Gaps
> - No study found that tests writers describing their own style against giving samples.
> - The style papers did not test PhD students' academic writing.
> - Most papers here were read only as an abstract or summary; see each source page.
