---
type: project
status: active
area: "[[AI coordination - medical faculty]]"
deadline:
collaborators: ["Bachelor project coordinators (two teachers)"]
tags: [topic/assessment, topic/agents, level/medical-education]
created: 2026-12-16
updated: 2026-12-16
---
# Bachelor thesis proposal screener

**Goal.** A Microsoft Copilot agent ("Proposal Screener") that helps teachers screen students' bachelor project proposals. The teacher uploads the student's PDF or Word file; the agent checks four criteria set by the coordinators (explicit research question; power or sample-size calculation with a result; Background and Methods each under 510 words, counted exactly with a code skill; status of ethical review), each as YES, NO or UNSURE with a literal quote and its location. It never gives a GO/NO-GO decision. Kai built it and two teachers are piloting it (Dec 2026). Prompt and instructions: [[Proposal Screener – instructions, pilot questions and prompt]].

**Next step if it works:** have [[Eduface]] develop it further for the medicine master thesis together with the master thesis lead, or build it in-house.

**Pilot questions for the teachers**
1. Is the AI outcome comparable to their own judgements, and to what extent?
2. Does it save time or effort, and how much?
3. What would they improve?

**Design choices (from Kai's instructions):** runs in the UMCG Copilot environment, all prompting sits in the agent settings, output is limited to answers plus quote plus location so the teacher can check each answer against the source ([[Human in the loop]]).

## Related
- [[AI-assisted grading]] · [[Custom AI tool development considerations]] · [[Automation bias]]
- Comparable faculty work: [[Kai - UG AI grader project meeting (Nov 2026)]]; lessons from [[2026-12 Scorion and Eduface – closing the AI feedback tool pilot]] (teacher demand and workflow fit matter)

## Notes
![[My notes.base#By project]]
