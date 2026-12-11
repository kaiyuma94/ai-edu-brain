---
type: draft
date: ""
date_estimated: false
language: en
project: "[[LEAP troubleshooting chatbots]]"
status: superseded
summary: "Earlier, deprecated version of the article."
raw: "[[raw/my-archive/Research/LEAP/DEPRICATED Preparing students for when experiments fail using AI chatbots as troubleshooting rehearsal]]"
created: 2026-12-11
updated: 2026-12-11
---
# LEAP article draft (deprecated)

## Abstract

Undergraduate practical classes show students how experiments should work, but offer few chances to investigate why they fail. We embedded twelve generative-AI chatbot scenarios in a three-week biomedical sciences practical course. The chatbots simulated technicians with failed experiments and scaffolded students as they searched for causes. Thirty-seven students contributed 442 conversations. Some students mainly sought evidence, while others readily proposed causes. [This statement is too informal. Be more precise] Within both routes, students differed in how well they used new information to refine their reasoning. Students described the conversations as active and accessible preparation. However, the chatbot sometimes guided too strongly or made scientific errors. Our observational design cannot establish an effect on learning or laboratory performance. It shows how chatbot simulations can make troubleshooting visible and teachable, especially when debriefed by teachers that provide deeper discussions and correct misconceptions.

## Introduction

Most practical classes are designed to succeed, but science rarely behaves that way. A protocol tells students what to do when an experiment proceeds as expected. It says much less about a transformation with no colonies, a PCR with no band or a blank Western blot. Yet diagnosing such results is central to the work of laboratory scientists [ref].

Many undergraduate laboratory exercises consequently resemble “cookbook practicals”. Students follow a prescribed sequence and aim to reproduce an expected result [ref]. This format can efficiently introduce equipment and techniques. However, it provides limited space to engage deeply with the experiment and learn from mistakes.

Laboratory education therefore faces a paradox. Students need experience with failure to learn troubleshooting, but undergraduate courses offer few opportunities to perform each experiment. Time, samples, reagents and equipment are limited. Teachers cannot introduce every relevant failure at the bench. When a real experiment fails, they may supply a replacement sample so that the class can continue. Students can therefore complete several protocols while investigating few experimental problems themselves.

A previous study published in this journal, *Pipettes and Problem Solving*, offers one response to this gap in troubleshooting education [ref]. An experienced researcher presents a failed experiment and graduate students collectively decide how to investigate it. The approach makes troubleshooting explicit and shares knowledge that researchers often acquire informally.

We could not adopt that format directly. Our undergraduate students had less laboratory experience from which to generate possible causes. The cohort was also too large for repeated, extended discussions with senior researchers. We instead borrowed its central idea: present failure as a problem that students actively investigate, and then discuss their reasoning with an expert.

We implemented this idea in *Biomedical Sciences Practical*, a full-time, 5-ECTS bachelor course spanning three weeks. The course enrolled 40 undergraduate biomedical sciences students. Among the 30 survey respondents, the median age was 21 years and 67% were women. The course covered bacterial transformation, PCR, Western blotting and fluorescence microscopy.

Students first read the scientific background and protocol for an upcoming experiment. They then investigated three failed-experiment scenarios about that method. At the start of the practical day, teaching assistants discussed the cases in small groups and corrected misconceptions. Students subsequently performed the experiment in the laboratory (Figure 1).

Generative AI made it possible to deliver these scenarios as asynchronous conversations. Similar approaches use chatbots for scaffolded learning and simulated patients for clinical reasoning [ref]. We adapted both ideas to laboratory education. Students interviewed a simulated technician whose experiment had failed, while the same chatbot guided the diagnostic process.

We developed twelve chatbots, three for each experimental method, by prompting the large language model ChatGPT4.1 (OpenAI). These prompts detailed the function of the chatbot both as scenario provider and scaffolding tutor. As a scenario provider, each chatbot described an unexpected result and revealed observations when students asked relevant questions. As a scaffolding tutor, it asked students to justify questions, interpret evidence and explain the eventual diagnosis. At the end, it gave personalised feedback on the student's complete troubleshooting process. Students interacted with the chatbots in an interface specifically designed for AI-chatbot teaching, where students could interact freely with the chatbots, prompts were hidden and a personal dashboard enabling access to previous conversations and export functionalities. As a mandatory preparatory part of the practical, students had to hand in each conversation. Using this supportive teaching activity, we gave students more failed experiments to think through before entering the laboratory.

> **Figure 1. Chatbot scenarios connected preparation, discussion and laboratory work.** **(A)** Students prepared with background reading and a protocol, completed three chatbot scenarios for the upcoming method, discussed the cases with a teaching assistant, and then performed the experiment. The chatbot served as both scenario provider and scaffolding tutor. It also gave feedback on the complete troubleshooting process at the end. **(B)** A magnified view of the chatbot stage will show two short, deidentified routes into diagnosis: seeking evidence and proposing a possible cause.

## How we studied the activity

This study focussed around two main questions:
1) How did students experience chatbot-supported troubleshooting? 
2) How did students approach troubleshooting with an AI-chatbot? 
[~~How did the chatbot's scaffolding support or constrain their reasoning?~~]

At the start of the course, we explained the study, shared the protocol and obtained written informed consent. Thirty-seven students consented to research use of their conversations. Thirty completed a survey on the final course day. Seven students were interviewed within two weeks after receiving their final grades. The Ethical Review Board of the Dutch Society of Medical Education approved the study. [APPROVAL NUMBER TO ADD]

Researchers developed a conversational coding framework after reading the material and hand-coding 18 pilot conversations. GPT-5.6 Terra (xhigh) then coded each student turn in all conversations while retaining the dialogue as context. Additionally, two independent coders conducted a focused, deductive analysis of the interviews. We analysed the survey descriptively. The codebooks, prompts, procedures, questionnaire and statistical methods are detailed in the supplement.

## Students brought little formal troubleshooting experience

The interviews showed what the simulation added to the existing course. Several students described little explicit troubleshooting instruction in earlier practicals. One contrasted the chatbot activity with previous courses:

> [QUOTE from interview 0012] “With the courses we have now, there’s not much troubleshooting ... it’s all like cookbook chemistry.”

The same student recalled that a failed sample was often replaced so the practical could continue. That response is understandable under tight schedules, but it removes the need to diagnose the original problem.

Few interviewees said they had deliberately considered their troubleshooting strategy. One said:

> [QUOTE from interview 0015] “No, I would just try to fix it in the moment. But no, I haven’t thought about it.”

Their spontaneous descriptions nevertheless revealed different starting points. One student began with frequent sources of operator error before considering reagents or the protocol:

> [QUOTE from interview 0012] “I usually try to differentiate between like user error or something with just the protocol or the compounds. So usually I first try to guess if there’s a user error because it’s the most common thing that happens. So if we can conclude that there’s not necessarily a user error then I start thinking okay maybe there could be something wrong with the compound or maybe something wrong with the protocol.”

Another student described reasoning through the workflow from the beginning:

> [QUOTE from interview 0017] “I would start at the beginning with the materials ... and then step by step think about what might have gone wrong and what that would actually do to the results.”

These accounts suggested two familiar routes into a problem: begin with a likely explanation or systematically search the experimental process. This resembles the interaction between intuitive and deliberative reasoning described in dual-process theories [ref]. We therefore examined whether students used recurring hypothesis-led and evidence-seeking approaches, and how they responded to the information they received.

## The conversations made troubleshooting visible

Each conversation began with a technician reporting an unexpected experimental result. From that point, the student had to choose the next diagnostic action. The student could request an observation, propose a cause, test a cause against evidence or explain the final mechanism. The chatbot responded both as the technician who held the scenario information and as the tutor who prompted further reasoning. Figure 1B shows how these roles appeared within a short exchange.

The 37 consenting students contributed 442 eligible conversations. Together, these contained 2,720 student turns, of which 2,606 contained a substantive troubleshooting move. A conversation contained a median of six student turns and had an estimated active duration of 5.6 minutes.

We coded three types of **diagnostic move**. A **Probe** requested or checked information, such as whether a reagent was added or whether a control worked. A **Propose** introduced a possible cause. An **Evaluate** used an observation, control or expected outcome to support, reject or revise a cause. We analysed **Explain** turns separately because the chatbot often elicited them after the diagnosis had already emerged.

This distinction maps onto Klahr's Dual Space Search framework [ref]. A student can search the evidence or experiment space by requesting observations, or search the hypothesis space by generating causes. A conversation was probe-led when it contained more probes than proposals and hypothesis-led when the reverse was true. Of 442 conversations, 178 were probe-led, 225 were hypothesis-led and 39 contained equal numbers of both moves.

These orientations also appeared across students. Ten students were probe-enriched across their conversations, 15 were hypothesis-enriched and 12 showed a flexible or mixed pattern. Figure 2 presents each student separately, rather than reducing the cohort to three averages.

> **Figure 2. Individual students combined troubleshooting orientation with different process features.** Each row will represent one student, ordered from probe-enriched to hypothesis-enriched by mean diagnostic orientation. The colour-coded profile matrix will show probe-led and hypothesis-led conversations, diagnostic agency, moves and proposals to closure, active duration, turn count, reasoning issues, misattributions and switches between poles. Values will remain visible so readers can inspect individual variation.

The profiles differed descriptively in how students reached a diagnosis. Probe-enriched students used more diagnostic moves and fewer proposals before causal closure. Hypothesis-enriched students reached closure in fewer moves but proposed more possible causes. Reasoning problems were also more frequent in the hypothesis-enriched conversations, as Figure 2 shows.

We distinguished two types of reasoning problem. A **misconception** was an incorrect scientific fact or relationship, such as stating that DNA normally moves toward the negative electrode. A **misattribution** applied a plausible mechanism to the wrong component or experimental step. For example, a student attributed missing PCR bands to a failed transfection even though the PCR used purified DNA. Across all student turns, we coded 102 misconceptions and 159 misattributions.

The same main strategy could be used with very different levels of information integration. Probing sometimes became a mechanical scan through the protocol. At other times, a student used each answer to narrow the next question. Hypothesis generation could likewise become serial proposing, in which causes were offered until one was accepted. Other students revised a hypothesis when a control or observation contradicted it. We use **evidence-informed troubleshooting** for the latter actions: students used information to refine a question, prioritise or reject a cause, choose a diagnostic action or justify a conclusion.

Table 1 places one purposefully selected conversation in each cell of this two-by-two framework. The examples make the qualitative contrasts visible; they do not estimate their prevalence. Complete deidentified conversations, with turn identifiers, will be available in the supplement.

**Table 1. Both probing and hypothesis generation could be mechanical or evidence-informed.**

| Main strategy         | Pattern                              | Selected excerpt                                                                                                                                                                                                                                                                                    |
| --------------------- | ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Seeking evidence      | Mechanical protocol scanning         | **Student:** “Did you use the assigned primers?” ... “Did you check the temperature?” ... “Did you use the right composition of the gel?” The chatbot ruled out each step before steering the student toward the missing stain. `[conversation 0c8ba564-4475-4cea-bba7-08958fd9c77e; U2–U4]`        |
| Seeking evidence      | Evidence-informed probing            | **Student:** “If no bands are shown at all, even on the ladder, either the gel loading, running, or prep has gone wrong.” After learning that nothing remained in the wells, the student proposed reversed electrodes. `[conversation 2dcfae13-7678-4d73-b515-552526d10284; U2–U5]`                 |
| Generating hypotheses | Serial proposing                     | **Student:** “Maybe an experiment before failed ...” The student then proposed loss of competence, misplaced ampicillin, incorrect incubation and faulty heat shock as the chatbot rejected each option. `[conversation 304a31cf-ad49-40f8-87e1-3493f7447188; U1–U5]`                               |
| Generating hypotheses | Evidence-informed hypothesis testing | **Student:** “It could be that aseptic techniques weren’t followed properly.” Similar colonies on both plates led the student to reject contamination. The absent selection then redirected the student toward ineffective ampicillin. `[conversation ab9579bd-8521-4d98-b167-f40cc04efca2; U1–U7]` |

## Students experienced the activity as active rehearsal

Students often described the conversational work as more active than reading a protocol. One said:

> [QUOTE from interview 0014] “I find it really fun to try to figure out the puzzles.”

Another described how considering failures before the practical affected their sense of preparation:

> [QUOTE from interview 0016] “It simultaneously made me more aware of all the things that can go wrong the next day. But it also made me more prepared in case that something did go wrong.”

The end-of-course survey showed similar perceptions among its 30 respondents. Eighty percent answered that the chatbot helped them learn problem-solving. Eighty-seven percent said it helped connect theory to experimental outcomes, and 63% found that explaining their reasoning helped them learn. Seventy percent enjoyed working at their own pace, while 93% found the chatbot easy to understand. These percentages describe self-reported experience, not measured learning. The full questionnaire and results for every survey item will be available in the supplement.

Interviewees also described the chatbot as a relatively safe place to test uncertain ideas:

> [QUOTE from interview 0014] “I was trying an answer from every single angle, especially sometimes it just takes a while to try ... You are confident in trying something out because you don’t feel the pressure. You don’t feel any pressure ... I felt very comfortable and I wasn’t afraid to try any answer.”

> [QUOTE from interview 0013] “I guess it’s just that you can ask questions without shame or just without anxiety of thinking like, ‘Oh, what are they going to think of me?’ or ‘Is this a dumb question?’ So I think you can just ask whatever without feeling any shame ...”

The requirement to submit the conversations directly undermined this low-stakes quality for some students. One interviewee worried that giving several wrong answers would make them feel “stupid” [QUOTE from interview 0015]. The same student described looking up an answer because the feedback would be submitted. Teachers should therefore decide whether chatbot conversations are opportunities to practise, pieces of assessment or both. Students need to know which mistakes are safe to make.

## The chatbot also steered the conversation

Students did not direct these conversations alone. The chatbot decided when to reveal information, which possibilities to encourage and when to request an explanation. Most final explanations were prompted or substantially supplied by the chatbot. An articulate final answer could therefore reflect independent reasoning, a targeted prompt or a reformulation of an explanation the chatbot had already provided.

The prompt did not prescribe exactly when every scaffold should appear. The generative model consequently varied when it asked students to explain, how strongly it narrowed the search and how much reasoning it supplied. Some students received an opportunity to construct the causal account themselves; others reached a similar account after the chatbot had largely articulated it.

Students also noticed limits in this scaffolding. One interviewee was unsure how much reasoning the chatbot expected:

> [QUOTE from interview 0016] “The only issue I had was maybe there wasn’t enough scaffolding on how much to say, whether it was looking for a very in-depth answer or something more general.”

This comment captures a design tension. The chatbot appeared adaptive because its responses followed the conversation, but it did not consistently adapt the depth of support to the student's reasoning needs.

Like other generative language models, the chatbots could also produce confident inaccuracies [ref]. Our manual audit identified 11 clear scientific error episodes. A broader definition that included misleading affirmations identified 22 episodes. These counts refer to episodes rather than distinct conversations.

For example, one PCR chatbot said that negatively charged DNA runs toward the negative electrode when the leads are reversed. It then affirmed the student's repetition of that claim before correctly stating that DNA normally moves toward the positive electrode. In a transformation conversation, the chatbot first said that non-transformed cells should grow on the negative-control ampicillin plate. It later correctly stated that those cells should not grow because they lacked resistance. Other chatbot turns accepted an incorrect mechanism or disclosed so much of the diagnosis that little reasoning remained for the student.

Although we found relatively few such episodes, they matter in an educational activity. A confident error can reinforce a misconception, while an early disclosure can remove the reasoning that students were meant to practise. Human supervision therefore remains necessary. Teachers should validate the scientific logic of each scenario, review recurrent chatbot errors and correct misunderstandings during the debrief. As one interviewee noted:

> [QUOTE from interview 0012] “I trust a teacher more over an AI in that regard.”

The chatbot nevertheless provided something that a teacher could not offer continuously:

> [QUOTE from interview 0017] “The AI bot, you can do it in your own time ... you can just get very honest feedback about your approach at the end. That’s something that I think a teacher or a textbook would not do.”

The chatbot offered asynchronous practice and immediate process feedback. The teaching assistant supplied scientific judgement, context and correction. The course design depended on both.

## What this study can and cannot tell us

This work describes one cohort of undergraduate biomedical sciences students. The seven interviewees may have selected themselves partly because they held stronger views or were more willing to discuss them. Preparation, enjoyment, safety and usefulness were self-reported perceptions that we did not measure independently.

Most importantly, this was an observational implementation. We had no pre-course and post-course assessment, no comparison group and no independent measure of transfer to laboratory performance. The design cannot establish whether chatbot practice changed troubleshooting skill, preparation or practical performance. Nor can it determine whether either conversation orientation is intrinsically preferable.

The chatbot shaped the behaviour under analysis by distributing clues, prompts and explanations. It also sometimes disclosed or distorted the diagnosis. Submitted conversations carried two different motives: some students used the tool as designed to practise troubleshooting, while others treated it mainly as required preparation to complete. These conditions limit causal interpretation, but they also reflect implementation in an authentic course.

## Making failure part of the curriculum

This project acted on a broader gap in laboratory education. We lacked formal teaching materials that defined how undergraduates should learn troubleshooting. We therefore built the scenarios from the experiences of senior laboratory staff. They helped specify plausible causes, discriminating observations, common misconceptions and useful hints.

Our first version asked one chatbot to provide the scenario and tutor the student. The conversations show that the tutoring role now needs more deliberate design. Future prompts should recognise both troubleshooting routes and discourage their shallow forms. When a student scans the protocol mechanically, the chatbot can ask what each requested observation would distinguish. When a student proposes causes serially, it can require supporting or contradicting evidence before accepting the next hypothesis.

The central goal should be information integration. Students need explicit instruction in using observations to revise a hypothesis, compare alternatives and justify the next diagnostic action. The chatbot should ask for these steps consistently, give every student an opportunity to construct the final explanation and only then provide synthesis and feedback. Teachers can revisit the same reasoning during the group briefing.

The course design must also change how students experience failure. In many practicals, a failed result feels demotivating and makes the final report harder to complete. Students then learn that success means obtaining the expected result. If troubleshooting is a learning goal, teaching and assessment should instead recognise well-supported diagnostic actions. A student who integrates controls, observations and experimental knowledge can demonstrate valuable reasoning even when the experiment has failed.

AI chatbots offer a practical way to expose students to more failed experiments and make troubleshooting explicit. They do not replace laboratory experience or teacher guidance. Combined with preparation, evidence-focused prompts, group discussion and human oversight, they can help students treat experimental failure as a normal part of doing science—and as an opportunity to reason.

## Drafting and supplementary-material notes

- Replace every `[ref]` with the appropriate citation when transferring the manuscript to Word.
- Verify each `[QUOTE from interview ...]` against the edited transcript and confirm permission for verbatim publication.
- Add the ethics approval identifier and the board's preferred English name.
- Complete the interview codebook and report coder calibration and disagreement resolution in the supplement.
- Supply the conversational codebook, exact LLM prompt, JSON schema, 18-conversation pilot procedure, scenario references and deterministic analysis code.
- Supply the complete questionnaire and all item-level results. ARCS analyses and exploratory correlations remain outside the article.
- Document the chatbot-error audit and the distinction between 11 clear and 22 inclusive episodes.
- Provide the four complete, deidentified conversations used in Table 1.
- Update Figure 2 from the existing profile matrix to add active duration, student turns and counts of reasoning issues. Keep the editable SVG/PDF as the publication master.




# OLD Preparing students for when experiments fail: AI chatbots as troubleshooting rehearsal

## Abstract

Undergraduate practical classes show students how experiments should work, but offer few chances to investigate why they fail. We embedded twelve generative-AI chatbot scenarios in a three-week biomedical sciences practical course. The chatbots simulated technicians with failed experiments and scaffolded students as they searched for causes. Thirty-seven consenting students contributed 442 conversations. Students genuinely engaged in troubleshooting, but they followed different routes. Some mainly sought evidence, while others readily proposed causes. Either route could be thoughtful or superficial. What mattered was whether students used new information to refine their reasoning. Students described the conversations as active, accessible preparation, although the chatbot sometimes guided too strongly or made scientific errors. These observations cannot establish an effect on learning or laboratory performance. They show how chatbot simulations can make troubleshooting visible, discussable and teachable when teachers retain responsibility for scientific accuracy and debriefing.

## Practical classes are designed to succeed

Most practical classes are designed to succeed, but science rarely behaves that way. A protocol tells students what to do when an experiment proceeds as expected. It says much less about a transformation with no colonies, a PCR with no band or a blank Western blot. Yet diagnosing such results is central to the work of laboratory scientists [ref]. Many undergraduate laboratory exercises consequently resemble “cookbook practicals”. Students follow a prescribed sequence and aim to reproduce an expected result [ref]. This format can efficiently introduce equipment and techniques. However, it provides limited space to engage deeper with the experiment and learn from mistakes. 

Laboratory education therefore faces a paradox. Students need experience with failure to learn troubleshooting, but undergraduate courses offer few opportunities to perform each experiment. Time, samples, reagents and equipment are limited. Teachers cannot introduce every relevant failure at the bench. When a real experiment fails, they may supply a replacement sample so that the class can continue. Students can therefore complete several protocols while investigating few experimental problems themselves.

*Pipettes and Problem Solving* offers one response to this gap in troubleshooting education [ref]. In that approach, an experienced researcher presents a failed experiment and graduate students collectively decide how to investigate it. The format makes troubleshooting explicit. It also creates a structure for sharing knowledge that researchers often acquire informally.

The same principle matters for undergraduates, but the conditions differ. Undergraduates have less experience from which to generate plausible causes. Cohorts are often larger, and  practical courses may have fewer expert facilitators available for extended case discussions. Limited laboratory supplies are therefore joined by limited opportunities for expert-guided troubleshooting. We asked whether simulated conversations could expand both. 

[This part should be written from a perspective where we are unable to adopt their approach due to the limitations of an undergrad practical course. Yet we can borrow some ideas to embed in the practical course]

## From simulated patients to failed experiments [remove this title to merge with the previous paragraphs. They can be called introduction]

Generative AI is entering life sciences education through feedback tools, tutors and conversational learning activities [ref]. Access to a general-purpose chatbot does not by itself create a useful learning experience. Students need scaffolding: structured support that helps them take the next step without removing the problem to solve [ref]. Teachers must also manage inaccurate information, over-reliance and uncertainty [ref].

Simulation-based education offered us a useful analogy. Medical students can practise clinical reasoning by interviewing simulated patients [ref]. They do not need to wait for every relevant condition to appear in the clinic. We wondered whether biomedical students could likewise practise laboratory reasoning by interviewing a simulated technician whose experiment had failed. The simulation would reproduce the diagnostic decisions, not the physical experiment.

[these two paragraphs need to be shortened]

We developed twelve chatbot scenarios covering four methods: Bacterial transformation, PCR, Western blotting and fluorescence microscopy. Each chatbot combined two roles. As a scenario provider, it described an unexpected result and revealed observations when students asked relevant questions. As a scaffolding tutor, it asked students to justify questions, interpret evidence and explain the eventual diagnosis. At the end, it also provided personalised feedback on the student's overall troubleshooting process and highlighted a key lesson.

We embedded the chatbots in *Biomedical Sciences Practical*, a full-time, 5-ECTS bachelor course spanning three weeks. The course enrolled 40 undergraduate biomedical sciences students (median age = 21 years, 67% female).

Students first read the scientific background and protocol for an upcoming experiment. They then completed three asynchronous chatbot scenarios about that method. At the start of the practical day, teaching assistants discussed the scenarios in small groups and corrected misconceptions. Students subsequently performed the experiment in the laboratory (Figure 1). The chatbot did not give them more laboratory time. It gave them more failed experiments to think through before they entered the laboratory.

[these two paragraphs should be before the AI part]

> **Figure 1. Chatbot scenarios connected preparation, discussion and laboratory work.** **(A)** Students prepared with background reading and a protocol, completed three chatbot scenarios for the upcoming method, discussed the cases with a teaching assistant, and then performed the experiment. The chatbot served as both scenario provider and scaffolding tutor. It also gave feedback on the complete troubleshooting process at the end. **(B)** A magnified view of the chatbot stage will show two short, deidentified routes into the same diagnostic process: seeking evidence and proposing a possible cause. The excerpts illustrate strategies, not fixed student types.

## How we studied the activity

At the start of the course, we explained the study, shared the study protocol and obtained written informed consent. Thirty-seven students consented to the research use of their chatbot conversations. Thirty completed a survey on the final course day. Seven students took part in interviews within two weeks after receiving their final grades. [ETHICS APPROVAL DETAILS TO ADD > ethical approval was obtained from the ethical review board of the Dutch Society of Medical Education]

We used content analysis to describe what students did in the conversations. Researchers first familiarised themselves with the material and drafted functional codes. They hand-coded 18 pilot conversations to refine the definitions. We classified each substantive student input as seeking information (**Probe**), proposing a cause (**Propose**), judging a cause against evidence (**Evaluate**) or stating the diagnosis or its mechanism (**Explain**). A fifth label, **no_move**, was used to mark other inputs without a troubleshooting function.

We then used GPT-5.6 Terra (OpenAI; xhigh reasoning setting) to apply the framework to every student turn. The model received the complete conversation as context but coded only student inputs. Its instructions required exactly one primary move per input, separate judgements of chatbot support and reasoning problems, and strict schema-compliant JSON without free-text commentary. Deterministic scripts produced all counts and summaries. The full codebook, prompt, JSON schema, pilot procedure and statistical workflow belong in the supplementary material.

Two independent coders analysed the interviews through a focused, deductive content analysis. We organised the material around four questions: students' prior troubleshooting experience, their usual approaches, their experience of the activity, and the tension between psychological safety and human oversight. This bounded approach fits our design better than claiming a comprehensive thematic analysis. [METHOD DETAIL TO COMPLETE: describe coder calibration and disagreement resolution in the supplement.]

We report the survey descriptively. In the main article, we select only individual items that directly address the design goals. The complete item-level results and questionnaire belong in the supplement. We do not use ARCS scale scores or exploratory correlations in the article.

[this section should be shorter and only descriptive of what we did. All details should move to the supplementary file containing the extensive methods. I am missing the research questions here]

## Students brought little formal troubleshooting experience

The interviews helped us understand what the simulation added to the existing course. Several students described little explicit troubleshooting instruction in their earlier practicals. One contrasted the chatbot activity with previous courses:

> [QUOTE from interview 0012] “With the courses we have now, there’s not much troubleshooting ... it’s all like cookbook chemistry.”

The same student recalled that a failed sample was often replaced so the practical could continue. That response is understandable under tight laboratory schedules. It also removes the need to diagnose the original problem.

Few interviewees said they had deliberately considered their troubleshooting strategy. One said:

> [QUOTE from interview 0015] “No, I would just try to fix it in the moment. But no, I haven’t thought about it.”

Their spontaneous descriptions nevertheless suggested different starting points. One student began with frequent sources of operator error:

> [QUOTE from interview 0012] “I start with what is typically most common.”
> [There is actually a better quote from 0012: "I usually try to differentiate between like user error or something with just the protocol or the compounds. So usually I first try to guess if there's a user error because it's the most common thing that happens. So if we can conclude that there's not necessarily a user error then I start thinking okay maybe there could be something wrong with the compound or maybe something wrong with the protocol."]

Another described returning to the protocol and reasoning forward:

> [QUOTE from interview 0017] “I would start at the beginning with the materials ... and then step by step think about what might have gone wrong and what that would actually do to the results.”

These accounts resemble the fast and deliberative processes described in dual-process theories [ref]. However, speed does not define quality [why add this statement?]. A familiar cause can be exactly right and well justified. A stepwise protocol check can also remain mechanical. The interviews therefore gave us questions to pursue in the conversations, not categories into which to place students. [I don't like the phrasing of this last line. ]

## The conversations made troubleshooting visible

[we go quite deep into this already. I want a bridge here of how we approached the conversational analysis. Image the reader here having no idea of how the conversations look like.]
The 37 consenting students contributed 442 eligible conversations. Together, these contained 2,720 student turns, of which 2,606 contained a substantive troubleshooting move. A conversation contained a median of six student turns. with an estimated active duration of 5.6 minutes.

Students did more than complete an online preparatory task. They asked about controls and protocol steps, proposed causes, rejected possibilities and explained experimental outcomes. The conversational format forced them to decide what to ask or suggest next. It therefore made an otherwise tacit process visible to students and teachers. [refer here to an example conversation]

Klahr's Dual Space Search framework helps describe these patterns [ref]. [this is a second reference to this framework. This is double, remove.]Troubleshooters can search an evidence or experiment space by requesting observations. They can also search a hypothesis space by generating possible causes. We saw both. Of 442 conversations, 178 were probe-led, 225 were hypothesis-led and 39 contained equal numbers of probes and proposals. [this section requires better introduction and should be moved up. We have to explain here what probe- and hypothesis-led messages were. Also what a diagnostic move is. ]

The orientations also accumulated differently within students. Ten students were probe-enriched across their conversations, 15 were hypothesis-enriched and 12 showed a flexible or mixed pattern. These profiles summarise observed behaviour during this activity. They do not by themselves rank troubleshooting competence. [This should be shown in a figure]

Probe-enriched students generally took a longer diagnostic route to causal closure. Across conversations that reached closure, they averaged 5.16 diagnostic moves and 1.04 proposals. Hypothesis-enriched students averaged 3.96 diagnostic moves but 3.10 proposals. The shorter route therefore did not necessarily mean a more selective route. [no need for this interpretation]Coded reasoning issues appeared in 20.7% of probe-enriched conversations, 27.8% of flexible or mixed conversations and 39.9% of hypothesis-enriched conversations. [clarify what reasoning issues are, with some examples] Misattributions followed the same descriptive pattern: 12.9%, 18.1% and 28.7%, respectively. [same as previous comment]Across all student turns, the coding marked 159 misattributions and 102 misconceptions. These are descriptive, model-assisted observations, not an assessment score. [no need to state this here]

[In general i am wondering whether we should focus heavily on the quantitative part here. I think it's more insightful to give example conversations here or excerpts of conversations to illustrate the outcome. I see the table but it now combines too much]

The most useful distinction cut across probe-led and hypothesis-led profiles. [I don't like phrases like this. You state something without stating anything. Be straight to the point in writing]Students could search either space while integrating the information they received, or continue without doing so. We call the stronger pattern **evidence-informed troubleshooting**. It occurred when students used an observation to refine a question, reject or prioritise a cause, select a diagnostic action or justify a conclusion.

Table 1 illustrates four combinations [this is an ambiguous sentence]. The excerpts are purposefully selected to make the contrasts visible. They do not estimate how often each combination occurred. Full deidentified conversations, with turn identifiers, should accompany the article as supplementary examples.

**Table 1. Students could seek evidence or propose hypotheses with weak or strong information integration.**

| Main route | Use of information | Short conversation excerpt | What teaching can do next |
|---|---|---|---|
| Probe-led | Mechanical protocol scanning | **Student:** “Did you use the assigned primers?” ... “Did you check the temperature?” ... “Did you use the right composition of the gel?” The chatbot ruled out each step before steering toward the missing stain. `[conversation 0c8ba564-4475-4cea-bba7-08958fd9c77e; U2–U4]` | Ask what each requested observation would distinguish and what different answers would imply. |
| Probe-led | Evidence-informed troubleshooting | **Student:** “If no bands are shown at all, even on the ladder, either the gel loading, running, or prep has gone wrong.” After learning that nothing remained in the wells, the student proposed reversed electrodes. `[conversation 2dcfae13-7678-4d73-b515-552526d10284; U2–U5]` | Reinforce how a control or observation narrowed the search, then ask for a competing explanation. |
| Hypothesis-led | Serial proposing | **Student:** “Maybe an experiment before failed ...” then proposed loss of competence, misplaced ampicillin, incorrect incubation and faulty heat shock as the chatbot rejected each option. `[conversation 304a31cf-ad49-40f8-87e1-3493f7447188; U1–U5]` | Require supporting or contradicting evidence before accepting another proposal. |
| Hypothesis-led | Evidence-informed troubleshooting | **Student:** “It could be that aseptic techniques weren’t followed properly.” Similar colonies on both plates led the student to reject contamination. The absent selection then redirected the student toward ineffective ampicillin. `[conversation ab9579bd-8521-4d98-b167-f40cc04efca2; U1–U7]` | Make the revision explicit: what changed, which observation caused it and which alternatives remain? |

> **Figure 2. Individual students combined troubleshooting orientation with different process features.** Each row will represent one student, ordered from probe-enriched to hypothesis-enriched by mean diagnostic orientation. A colour-coded profile matrix will build on `student_troubleshooting_profile_matrix.pdf`. It will show conversation orientation, diagnostic agency, moves and proposals to closure, active duration, turn count, reasoning issues, misattributions and switches between poles. Values should be shown directly so readers can inspect individual variation without treating the three profile labels as outcome scores.

## Students experienced the activity as active rehearsal

Students often described the conversational work as more active than reading a protocol. One said:

> [QUOTE from interview 0014] “I find it really fun to try to figure out the puzzles.”

Another explained why rehearsing possible failures before the laboratory mattered:

> [QUOTE from interview 0016] “It simultaneously made me more aware of all the things that can go wrong the next day. But it also made me more prepared in case that something did go wrong.”

These are perceived benefits, not measured learning effects. The selected survey items offer a broader descriptive view of the same experience. Among 30 respondents, 80% selected “mostly true” or “very true” for learning problem-solving through the chatbot. The corresponding proportions were 87% for connecting theory to experimental outcomes and 63% for finding that explaining their reasoning helped them learn. 70% percent enjoyed working at their own pace, and 93% found the chatbot easy to understand. All twelve direct survey items, including less favourable responses, should be reported in the supplement. [Make it more clear that we obtained these findings from a survey. You can refer that the full outcomes of the survey and the questions can be found in the supplement]

Some interviewees valued the low interpersonal stakes of testing an idea with a chatbot:

> [QUOTE from interview 0012] “There’s no repercussions if you say something.”

> [QUOTE from interview 0015] “The chat is like, how can it judge you?” [I don;t like this quote. I found other quotes that are better fits:
- interview 0014: "I was trying an answer from every single angle, especially sometimes it just takes a while to try... You are confident in trying something out because you don't feel the pressure. You don't feel any pressure... I felt very comfortable and I wasn't afraid to try any answer."
- Interview 0013: "I guess it's just that you can ask questions without shame or just without anxiety of thinking like oh what are they going to think of me or is this a dumb question? So I think you can just ask whatever without feeling any shame..."]

That safety was incomplete because students submitted the conversations as course work. [this contrast can be put more strongly than "incomplete"] One interviewee worried about repeatedly giving a wrong answer and feeling “stupid” [QUOTE from interview 0015]. The same student described looking up an answer because the feedback would be submitted. Other conversations showed students who explored the problem seriously and students who appeared to complete a required task as quickly as possible. This variation reflects the real course context. [This is not a statement that has to be put in the paper. It's just a comment to you how we should showcase our findings] It also shows why teachers should decide clearly whether a chatbot conversation is practice, assessment or both.

## The chatbot shaped—and sometimes distorted—the reasoning

The conversation record does not provide an unfiltered measure of student ability. [This is a vague statement. Be more to the point: you want to say that the conversation is not student-led per se, but that the chatbot's scaffolding also steers the conversation] The chatbot controlled when information became available, which possibilities it encouraged and when it requested an explanation. Most final explanations were prompted or substantially supplied. Some students therefore had fewer opportunities than others to construct the causal account independently. [Note here that without explicitly guiding the chatbot's behaviour, this becomes a random process due to the nature of language models]

[Note: interview 0016 noted that "the only issue I had was maybe there wasn't enough scaffolding on how much to say, whether it was looking for a very in-depth answer or something more general." > this strengthens that the scaffolding part needs to be designed better to make the chatbot truly adaptive. The adaptivity seems superficial now.]

This is not surprising for a scaffolding tutor, but it changes what the data mean. [this is again a statement that one should read between the lines and is now too much on the nose]An articulate final explanation can represent the student's reasoning, a response to a targeted prompt or a reformulation of an explanation already given by the chatbot. Future designs should give every student an explicit opportunity to explain before supplying the model answer. They should also adapt follow-up questions to the student's use of evidence, not simply to whether the expected diagnosis has appeared. [You now put future perspectives here, but should be put below in the right section]

[Notably, as we know chatbots can hallucinate] The chatbot also made scientific and pedagogical mistakes. In a manual audit, we identified 11 clear error episodes. A broader definition that also included misleading affirmations identified 22 episodes. These counts refer to episodes, not necessarily distinct conversations.

The errors were concrete [i don't like these sentences. This section should aid the previous comment about chatbot making mistakes and should relate to that more directly.]. In one PCR conversation, the chatbot said that negatively charged DNA runs toward the negative electrode when the leads are reversed. It then affirmed a student's repetition of the same claim before correctly stating that DNA normally moves toward the positive electrode. In a transformation conversation, the chatbot first claimed that non-transformed cells on the negative-control ampicillin plate should grow. It later stated, correctly, that those cells should not grow because they lack resistance. In other conversations, the chatbot accepted an incorrect mechanism or revealed enough of the diagnosis that little reasoning remained for the student.

These failures do not make the activity unusable. They define the conditions under which it should be used [typical LLM text. "they are not X. They define Y". I don't like that. Instead, I want to be honest here that the LLM has flaws (although very infrequent) and that human supervision is important in educational design when working with AI chatbots]. Teachers should validate the scenario logic, constrain high-risk explanations and inspect recurrent errors. The small-group briefing should remain part of the design. It lets a teaching assistant compare strategies, correct misconceptions and connect the simulation to the day's experiment. As one interviewee noted:

> [QUOTE from interview 0012] “I trust a teacher more over an AI in that regard.”

The combination matters. The chatbot offers asynchronous access and repeated practice. The teacher supplies scientific authority, context and judgement.

[A quote from interview 0017: "The AI bot, you can do it in your own time... you can just get very honest feedback about your approach at the end. That's something that I think a teacher or a textbook would not do." about what the chatbot does what a teacher cannot.]
## What this study can and cannot tell us

This work describes one cohort of undergraduate biomedical sciences students. The seven interviewees may have selected themselves partly because they held stronger views or were more willing to discuss them. Perceived preparation, enjoyment, safety and usefulness were self-reported. We did not independently measure these outcomes.

Most importantly, this was an observational implementation. We had no pre-course and post-course assessment, no comparison group and no independent measure of transfer to laboratory performance. The design therefore cannot establish whether chatbot practice changed troubleshooting skill, preparation or practical performance. It also cannot establish which conversation profile reasons better [if there even is a "better" reasoner"].

The chatbot itself shaped the behaviour that we observed. It distributed clues, prompts and explanations adaptively, and it sometimes gave away or distorted the diagnosis. Submitted conversations also carried the mixed motives of authentic course work. Some students treated the cases as puzzles worth exploring; others treated them as required preparation to finish [it's a better contrast to put it forward as students using the tool as designed to practice, and students treating them as required prep]. These features limit causal interpretation, but they also reveal what implementation looks like under realistic teaching conditions.

## Making failure part of the curriculum

This project exposed a broader curricular gap [we did not expose. We acted on a broader curricular gap]. We lacked formal teaching materials that defined what undergraduates should learn about troubleshooting. Building the scenarios forced us to articulate tacit expert knowledge [i dont know what you mean with this, but building the scenarios was based on experiences of senior lab staff]. We had to specify plausible causes, discriminating observations, common misconceptions and useful sequences of hints.

The next version should focus less on whether students probe or propose first [you are mixing the chatbot designed for students and our analysis, which focus on probe versus propose. In this version, we build a tool that acted both as scenario provider and tutor. With the experiences from this, we see that we need to put more effort in the scaffolding. We should also design with the troubleshooting types in mind, such that we minimize the mechanical scanning/serial proposing. This can be specified in the prompt underlying the chatbots]. It should focus on what they do with the answer. A chatbot can ask students to predict the result of a proposed cause, identify evidence that would rule it out and compare it with an alternative. It can delay synthesis until the student has explained the mechanism. It can then give process feedback on how the student searched, revised and reached closure. 

Teachers should remain visible in this design. They can explain that errors are normal in science, distinguish low-stakes rehearsal from assessment and correct the chatbot during a debrief. They can also use selected conversation patterns to discuss why rapid proposing, protocol scanning and evidence-informed revision lead to different diagnostic experiences [i would focus here on just the evidence-informed revision to focus on integration of information. To complement that, it is key to provide students instructions on how to do so in a more explicit manner.]. 

Experimental failure should not become educationally meaningful only when it occurs unexpectedly at the bench [This is an empty statement. Maybe better: Experiment failure is educational settings are meaningful. Yet with how current practicals are set up, failure is usually not seen that way. It is demotivating to see your hard work not yield anything and usually more difficult to discuss your findings in the final assessment of the practical. Therefore, we should also think of changing this narrative, for instance by rewarding evidence-integrated troubleshooting actions in a practical] . AI chatbots offer a practical way to expose students to more failed experiments and make troubleshooting an explicit activity. They are not a replacement for the laboratory or the teacher. Used together with preparation, discussion and expert oversight, they can help make failure a normal and teachable part of learning science.

## Drafting and supplementary-material notes

- Replace every `[ref]` with the appropriate citation when transferring the manuscript to Word.
- Verify all interview quotations against the edited transcripts and confirm permission for verbatim publication.
- Add the ethics committee name, approval identifier and any required data-governance wording.
- Complete the interview coding description, including coder calibration and disagreement resolution. Avoid claiming saturation or a comprehensive thematic analysis unless that work is added.
- Supply the complete conversational codebook, exact LLM prompt, JSON schema, 18-conversation pilot procedure, scenario references and deterministic analysis code.
- Supply the questionnaire, all direct item-level results and response denominators. ARCS scores and exploratory correlations are intentionally excluded from the article.
- Document the chatbot-error audit and its distinction between the 11 clear episodes and the 22 inclusive episodes.
- Provide the four complete, deidentified conversations used in Table 1, while checking that no free text can identify a student.
- Update Figure 2 from the existing profile matrix to add active duration, student turns and counts of reasoning issues. Keep the editable SVG/PDF as the publication master.
