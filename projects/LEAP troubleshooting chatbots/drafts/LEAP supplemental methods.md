---
type: draft
date: ""
date_estimated: false
language: en
project: "[[LEAP troubleshooting chatbots]]"
status: draft
summary: "Current supplemental methods: design, chatbot prompts, questionnaire, interviews, coding."
raw: "[[raw/my-archive/Research/LEAP/Supplemental Methods]]"
created: 2026-12-11
updated: 2026-12-11
---
# LEAP supplemental methods

## Study design and educational setting
We conducted an observational mixed-methods study focussing on the use of AI chatbots used to practice laboratory troubleshooting. The study ran in the context of a full-time bachelor practical course for second year biomedical sciences students. The activity formed part of the course, but participation in the research was voluntary. The study did not include a comparison group, pre-test or post-test and was not designed to estimate an effect on troubleshooting ability or laboratory performance.

## Participants, recruitment and consent
At the start of the course, the researchers explained the study, distributed the study information and protocol, and obtained written informed consent. Students completed the educational activity irrespective of whether they permitted their data to be used for research. Of the 40 enrolled students, 37 consented to the use of their chatbot conversations, 30 completed the end-of-course questionnaire and seven participated in an interview.

## Chatbot design
Each of the twelve chatbots was implemented using GPT-4.1 (OpenAI) and configured with a scenario-specific system prompt. The prompt defined a laboratory persona, the experimental procedure, the unexpected result and a fixed underlying cause that remained hidden from the student. The chatbot responded as the technician who had performed the experiment: questions about what happened were answered according to the scenario, whereas questions about correct practice were answered using the reference protocol. It was instructed to behave as though it did not initially know the cause and to let the student direct the investigation. Scaffolding followed an adaptive sequence of open questioning, support for hypothesis formation, a targeted hint if needed and explicit disclosure only as a last resort. Once the cause had been identified or disclosed, the chatbot asked the student to explain how it produced the observed result. It then concluded the interaction and offered feedback on the student’s troubleshooting process. Responses were intended to remain brief, address one possibility at a time and return the focus to the student’s reasoning. The full system prompts for all chatbots used in our study can be found in the following online repository: https://github.com/kaiyuma94/LEAP_paper_repository/tree/main/prompts_chatbots-for-students

### End-of-course questionnaire
**Data collection**
Students completed an online questionnaire on the final day of the course, after they had been given the opportunity to work with all four sets of chatbot scenarios. Study data were collected and managed using REDCap electronic data-capture tools hosted at University Medical Center Groningen [Harris 1,2].

The questionnaire contained demographic and prior-use questions, twelve study-specific items and twelve items organised according to the Attention, Relevance, Confidence and Satisfaction (ARCS) model of motivational design [Loorbach 2015]. The ARCS items were adapted to chatbot-supported laboratory troubleshooting and derived from the Instructional Materials Motivation Survey [Keller 2010]. The twelve ARCS items used a five-point response scale from 1, *not true*, to 5, *very true*. Each domain comprised three items, and its score was calculated as their arithmetic mean on the original 1–5 scale. The complete questionnaire is included in Supplementary Appendix 1. 

**Questionnaire analysis**
All 30 respondents answered all twelve ARCS items. Individual items were summarised using response frequencies, the proportion selecting 4 or 5, and means with respondent-bootstrap 95% confidence intervals based on 5,000 resamples. Domain scores were summarised using means and the same bootstrap procedure. Internal consistency was assessed with Cronbach’s alpha. Each domain score was compared with the neutral midpoint of 3 using a two-sided Wilcoxon signed-rank test. Holm’s method corrected the four domain tests.
### Semi-structured interviews
**Data collection**
Semi-structured interviews were held within two weeks after students received their final course grade. All students were invited to volunteer by contacting the lead researcher. Eight students responded and seven completed an interview. Two researchers (JL and SM) conducted the interviews, which lasted approximately 35 minutes.

The interviews addressed previous experience of troubleshooting, experience of using the chatbots, perceived learning and preparation for laboratory work, limitations of the interaction and the approaches students used in the scenarios. Follow-up questions requested examples, clarification or further reflection. The guide was used flexibly to explore relevant issues raised by each participant. Interviews were audio-recorded, transcribed verbatim and deidentified. The interview guide is provided in Supplementary Appendix 2.

**Interview analysis**
We used a focused deductive descriptive analysis rather than a full thematic analysis. The researchers (JL, SM, HW, KYM) read all transcripts and summarised relevant passages in a case-based matrix organised around the topics in the interview guide. Two researchers independently reviewed the summaries (HW, KYM) and supporting passages and resolved differences through discussion. Interview findings were used to contextualise the ARCS results and to identify students’ stated approaches to troubleshooting. Quotations were selected by agreement to illustrate these findings.

### Student–chatbot transcripts
**Data collection**
The educational platform recorded every message exchanged during a chatbot conversation together with the sender role, conversation and student identifiers, scenario and timestamp. Only conversations from students who had consented to research use were included. The data was anonymous and was not linked to students. The source corpus contained 444 recorded sessions from 37 students. Two sessions were excluded during quality control, leaving 442 conversations: 111 Transformation, 111 PCR, 111 Western blot and 109 fluorescence-microscopy conversations.

**Descriptive conversation metadata**
We calculated the number of student messages per conversation and the number of words in each substantive student message. Words were counted by splitting the message text at whitespace. Conversation duration was reconstructed from all message timestamps. To reduce inflation from conversations left open or resumed later, a gap longer than 30 minutes was treated as a break; estimated active duration was calculated by summing message-to-message intervals of 30 minutes or less.

**Preparation and coding of the conversation corpus**
Conversation and student identifiers were used to join records, and messages were ordered by timestamp. A bare start command or greeting before the chatbot presented the scenario was removed because it did not represent troubleshooting. Each retained student message constituted one coding unit. Chatbot messages were retained as context but were not coded as student behaviour. The final corpus contained 2,720 student messages.

**Conversation codebooks**
Two researchers (JL and KYM) read conversations from all four experiments and developed a functional codebook describing the main action performed in each student message. Every student message received one primary code:

| Code       | Operational definition                                                                                                                                                             |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `PROBE`    | Requests, seeks or checks information relevant to the experiment.                                                                                                                  |
| `PROPOSE`  | Introduces a possible causal explanation while the cause remains unresolved, without explicitly judging it against the available evidence.                                         |
| `EVALUATE` | Uses an observation, control, expected outcome, comparison, contradiction or previous information to support, reject, compare or revise explanations.                              |
| `EXPLAIN`  | States or summarises the established diagnosis, explains how an identified cause produces the observed result, or responds to a request from the chatbot to explain the reasoning. |
| `NO_MOVE`  | Contains no substantive troubleshooting contribution, such as an acknowledgement, thanks or administrative request.                                                                |

The troubleshooting orientations described in the article were based on `PROBE` and `PROPOSE`. `EVALUATE` and `EXPLAIN` were retained to prevent explicit evaluation of evidence and responses to the chatbot’s tutoring questions from being counted as information-seeking or hypothesis generation. `NO_MOVE` captured messages without a substantive troubleshooting action. The primary coding task also recorded the degree of chatbot support associated with each student move. A move was coded as `independent` when the student introduced it without corresponding guidance from the chatbot, `prompted` when the chatbot narrowed the investigation or provided a relevant clue but left the student to formulate the move, and `supplied` when the chatbot had effectively provided the substantive content of the student’s response. The codebook was refined through manual coding of a prespecified set of 22 conversations. These covered all twelve scenarios and varied in length, position in the course and student identifier. Recurrent boundary cases included questions that contained a tentative hypothesis, the distinction between a proposed cause and an established diagnosis, and brief or chatbot-prompted explanations.

A second codebook examined whether students integrated information supplied during the conversation to guide their subsequent troubleshooting. The first step was to determine whether a message represented a diagnostic opportunity: the cause remained unresolved and the student could use an earlier observation, comparison, confirmation, disconfirmation or hint to decide what to consider or investigate next. Greetings, administrative requests, requests for feedback, post-diagnosis summaries and messages written after the diagnosis had been confirmed or disclosed were marked `not_applicable`.

Within diagnostic opportunities, evidence integration was coded `yes` when the student explicitly or unambiguously used an earlier scenario-specific observation to reject, weaken, support, prioritise or revise a possible cause. Introducing another plausible cause, progressing sequentially through the protocol, acknowledging an answer or repeating information was coded `no` unless the earlier evidence clearly shaped the diagnostic step. Cases in which such a connection was possible but insufficiently clear were coded `unclear`. For every `yes` classification, the code also identified the preceding chatbot message or messages containing the evidence used. 

This second analysis was applied to messages whose primary code was `PROBE` or `PROPOSE`. It therefore examined whether information-seeking and hypothesis-generation moves were shaped by earlier evidence, even when explicit evaluation was not the main function of the message. Messages coded `EVALUATE` were not included because their primary function already involved judging an explanation against evidence. `EXPLAIN`, `NO_MOVE`, messages without a diagnostic opportunity and `unclear` classifications were also excluded. The first coding run produced 1,787 eligible `PROBE` or `PROPOSE` messages with a definite `yes` or `no` evidence-integration classification.

**LLM-assisted coding and coding checks**
GPT-5.6 Terra (OpenAI), with reasoning effort set to `xhigh`, applied the two codebooks in separate semantic coding tasks. Each conversation was submitted as an individual request through the OpenAI Responses API, with the complete ordered dialogue included as context. The model assigned codes only to student messages. Chatbot messages remained available as contextual information and, in the evidence-integration task, as the source of the scenario-specific evidence cited by the student. Each task returned structured JSON conforming to a strict task-specific schema. The evidence-integration task used a separate prompt and classified all student messages without access to the primary-move classifications. After both coding tasks had been completed, their outputs were linked by conversation and turn identifier. The evidence-integration analysis was then restricted to messages classified as `PROBE` or `PROPOSE` in the primary-move task.

We compared the primary-move classifications with all available manual classifications: 140 student messages from 22 conversations, including the prespecified conversations used to develop the codebook. The classifications agreed for 130 messages (92.9%). Four of the ten disagreements concerned the boundary between `PROBE` and `PROPOSE`.

We also repeated both coding tasks using the same model, prompts, schemas and reasoning setting. The two primary-move runs agreed for 92.8% of the 2,720 student messages. Across the fixed set of 1,825 messages classified as `PROBE` or `PROPOSE` in the first primary-move run, the two evidence-integration runs agreed on whether evidence integration was present for 90.5% of messages. When both runs identified evidence integration, they cited exactly the same preceding chatbot messages in 94.4% of cases and shared at least one cited message in all cases. The first run of each task supplied the classifications used in the analyses, while the repeat runs were used only to assess coding stability.

The language model performed only the semantic classifications. Message ordering, word and turn counts, eligibility filtering, linkage of the two coding tasks, derivation of conversation orientations and student profiles, statistical analyses and figure production were performed deterministically in Python. Analysis code, codebooks, LLM prompts, JSON schemas, scenario references and software requirements will be made available at https://github.com/kaiyuma94/LEAP_paper_repository/.

#### Derived measures and statistical analyses of chatbot conversations

**Troubleshooting orientation and student profiles**
For each conversation, troubleshooting orientation was calculated as:

```
(number of PROPOSE messages − number of PROBE messages)
-------------------------------------------------------
(number of PROPOSE messages + number of PROBE messages)
```

The score ranged from −1, indicating exclusively probe-led troubleshooting, to +1, indicating exclusively hypothesis-led troubleshooting. A conversation was classified as probe-led when it contained more `PROBE` than `PROPOSE` messages, hypothesis-led when the reverse was true and balanced when the counts were equal.

Student-level profiles summarised the conversation classifications observed during the course. A student was classified as probe-enriched when at least two-thirds of their conversations were probe-led and hypothesis-enriched when at least two-thirds were hypothesis-led. Students who met neither threshold were classified as flexible. Balanced conversations were included in the denominator but did not contribute to either orientation. These profiles were treated as course-specific behavioural summaries rather than stable psychological types.

**Statistical analysis of evidence integration**
Evidence integration was analysed as a binary message-level outcome using binomial generalised estimating equations with a logit link, robust standard errors and clustering by student. Differences among student profiles were tested while adjusting for scenario, primary move and chatbot support (`evidence integration (yes/no) ~ student profile + scenario + primary move + chatbot support`). Change over the course was tested in a separate model using conversation order, adjusted for experiment, primary move and chatbot support (`evidence integration (yes/no) ~ conversation order + experiment + primary move + chatbot support`). The association between prompting and evidence integration was estimated by comparing prompted with independently initiated moves. All tests were two-sided, without multiplicity correction.

## Software

All tests were two-sided. Effect estimates and 95% confidence intervals were considered alongside *p* values, with a threshold of 0.05 where statistical significance was reported. Holm’s method controlled family-wise error for the four ARCS domain tests. Analyses were performed in Python 3.11.9 using pandas 2.1.1, NumPy 1.26.4, SciPy 1.15.1, statsmodels 0.14.5, matplotlib 3.8.0 and seaborn 0.13.0.


## Supplementary Materials 1: Complete end-of-course questionnaire

Question numbering below is added for reporting. REDCap variable names are shown in parentheses. Blank responses were treated as missing rather than zero.

### Background and chatbot experience

1. **Enter your anonymous account name for eduscenar.io** (`account`)  
   Free-text response. Students who did not wish to provide the account name could enter `no`.

2. **What is your age?** (`age`)  
   18; 19; 20; 21; 22; 23; 24; 25+.

3. **What is your gender?** (`gender`)  
   Female; Male; Non-binary; Prefer not to say.

4. **How often do you individually use an AI chatbot for your studies?** (`chatbot_frequency`)  
   Never; less than once a month; approximately every month; approximately every week; multiple times a week; daily.

5. **How much mental effort did it take for you to engage with the chatbot?** (`mental_effort`)  
   1, very, very low mental effort; 2, very low mental effort; 3, low mental effort; 4, somewhat low mental effort; 5, average mental effort; 6, somewhat high mental effort; 7, high mental effort; 8, very high mental effort; 9, very, very high mental effort.

### Chatbot use for learning laboratory troubleshooting

Items 6–17 used the following response scale: 1, *not true*; 2, *slightly true*; 3, *moderately true*; 4, *mostly true*; 5, *very true*.

6. **The chatbot helped me in learning problem-solving skills in the lab.** (`g1_learning`)

7. **Explaining my reasoning to the chatbot helped me in solving the simulated lab problem.** (`g2_reasoning`)

8. **Conversing with chatbot helped me structure problem solving.** (`g3_structuring`)

9. **The chatbot helped me in forming hypotheses to solve the problem.** (`g4_hypotheses`)

10. **The chatbot improved my ability to connect theoretical knowledge to experimental outcomes.** (`g5_theory`)

11. **I enjoyed working at my own pace with the chatbot.** (`g6_pace`)

12. **I enjoyed the personalized interactions with the chatbot.** (`g7_personal`)

13. **The chatbot was well-designed.** (`g8_design`)

14. **I trust this chatbot as a study aid for biomedical education.** (`g9_studyaid`)

15. **I would recommend this chatbot to other students.** (`g10_recommend`)

16. **Working with the chatbot was boring.** (`g11_boring`)

17. **I found it difficult to understand the chatbot's questions and responses.** (`g12_difficult`)

### Attention, Relevance, Confidence and Satisfaction

Items 18–29 used the following response scale: 1, *not true*; 2, *slightly true*; 3, *moderately true*; 4, *mostly true*; 5, *very true*.

#### Attention

18. **The quality of the chatbot's responses helped to hold my attention.** (`arcs1`)

19. **The way the information is arranged in the chatbot's responses helped keep my attention.** (`arcs2`)

20. **The variety of troubleshooting scenarios helped keep my attention on the chatbot.** (`arcs3`)

#### Relevance

21. **It is clear to me how the content of the chatbot conversation is related to things I already know.** (`arcs4`)

22. **The content and style of the chatbot's responses convey the impression that learning to troubleshoot is an important skill.** (`arcs5`)

23. **The conversations with the chatbot will be useful to me during real lab work.** (`arcs6`)

#### Confidence

24. **As I worked with the chatbot, I was confident that I could learn how to troubleshoot lab experiments effectively.** (`arcs7`)

25. **After working with the chatbot for a while, I was confident that I would be able to handle unexpected results in the lab.** (`arcs8`)

26. **The good organization of the chat conversations helped me feel confident that I would improve my troubleshooting skills.** (`arcs9`)

#### Satisfaction

27. **I really enjoyed working with the chatbot.** (`arcs10`)

28. **I wanted to keep on working with the chatbot.** (`arcs11`)

29. **It felt good to successfully complete the scenarios.** (`arcs12`)

## Supplementary Appendix 2: Semi-structured interview guide

### Interview guideline for individual interviews with students

### A. Opening (± 5 minutes)

**Introduction**

> “Today we would like to talk with you about your experience of using the Chatbot. We are mainly interested in your experience of interacting with the Chatbot and how it influenced your thinking and learning regarding troubleshooting in the lab. This interview is not about the other aspects of the biomedical sciences practical course, unless directly related to the use of the AI chatbots.  
> The interview will take about 40 minutes. If you’re comfortable and we’re still discussing relevant experiences, it may take a bit longer, but it won’t exceed 60 minutes.”

**Procedural points**
- Confirm informed consent and permission to audio-record.
- Emphasize that participation is voluntary.
- Explicitly state that students may skip any question or stop at any time.

---

### B. Overall Feeling & Experience (± 5 minutes)

1. **Overall experience of interacting with the chatbot**
    - How would you describe your overall experience of interacting with the chatbot during the troubleshooting exercise?
        - (Overall, how did you feel about using the chatbot? Could you elaborate in more detail?)
    - Thinking back to the lab session where you used the AI chatbots to troubleshoot the failed experiments – what are the first things that come to mind?
    - What specific moment in the interaction stands out most in your memory?
2. **Perception of AI in science education**
    - How did you feel about using AI tools in science education before and after this practical?
    - Did your view on AI chatbots in your studies change due to this practical?
        - If yes: In what way?

---

### C. Understanding of the Main Strategy of the Intervention: Troubleshooting (± 10 minutes)

1. **Definition and examples of troubleshooting**
    - How would you describe troubleshooting in general in your own words?
    - Could you give an example of troubleshooting that you did (inside or outside this practical)?
2. **Importance of troubleshooting as a skill**
    - Do you think troubleshooting is an important skill to have as a biomedical student? Why or why not?
    - (Probe for understanding of the main goal of the intervention: troubleshooting lab experiments.)
3. **Student’s own troubleshooting approach**
    - How would you describe your troubleshooting approach?
    - Can you reflect on previous experiences in the lab when you had to troubleshoot? How did you do that?
    - How did the interaction with the chatbot change your definition of what “troubleshooting” looks like in a lab?
    - Are you more aware of the process of troubleshooting now?
    - Is it clearer to you how to approach this process?
    - Have you ever deliberately thought about _how_ you troubleshoot?
        - e.g. random guessing, forming deliberate hypotheses, obtaining more context, asking for clarification.
    - What would be the first thing you would do when faced with an experiment that requires troubleshooting?
        - Where would you start?
4. **Development of interaction during the practical**
    - Did your interaction with the chatbot change throughout the practical?
        - In which way?
5. **Perceived learning effects**
    - How did the interaction with the chatbot affect your learning during the practical?
    - What role do you think the chatbot played in helping you in this practical? How?
    - What role did the chatbot play in:
        - your understanding of the steps in the protocol,
        - understanding underlying mechanisms,
        - linking mechanisms with lab outcomes?

---

### D. Comparison to Other Experiences (± 5 minutes)

1. **Comparison with regular AI use**
    - Do you use AI, such as ChatGPT, regularly?
    - How did these AI chatbots compare to your regular AI use?
        - How was it different?
        - How was it similar?
2. **Comparison with previous learning experiences**
    - How did the experience of troubleshooting with AI chatbots differ from your previous learning experiences?
        - How was it different?
        - How was it similar?
    - How did it compare to previous practicals without chatbots?
3. **Comparison with human interaction (teacher/peer)**
    - How did interacting with the chatbot compare to interacting with a teacher or a peer?
        - How was it different?
        - How was it similar?
    - Could AI provide something that a teacher/peer cannot, and vice versa?
    - Were there moments where you felt the AI was less helpful than a human? Why?
    - Did the absence of a teacher/peer affect your willingness to try risky or “wrong” solutions?

---

### E. Skill Transfer and Self-Confidence (± 5 minutes)

1. **Anticipated impact on future performance**
    - How do you anticipate this experience will affect your performance in future courses and projects?
    - How will you apply this experience/knowledge in future situations? Why (or why not)?
2. **Confidence and perception of failure**
    - Does this experience make you more comfortable if you need to troubleshoot on your own?
    - Did this exercise change your perception of “failure” in a scientific context?
        - If yes: How?

---

### F. Improvement and Future Design (± 10 minutes)

1. **Perceived value of AI chatbots in biomedical education**
    - Do you think AI chatbots are beneficial in biomedical education?
    - Would you like to use AI chatbots more in biomedical education?
        - Why or why not?
2. **Design ideas and suggested changes**
    - If you could design such a chatbot for fellow biomedical students, what would you add or change?
    - Based on your experience, if you were to redesign this learning activity yourself, what kind of learning setting would you choose, and why?
    - Are there any features that were missing that would have made the troubleshooting feel more “real”?
    - At what point in the curriculum (e.g., first year vs. final year) do you think this tool is most valuable?
    - What advice would you give to a student using this chatbot for the first time?

---

### G. Closing (± 5 minutes)

1. **Final remarks**
    - Is there anything else you would like to share about your experience with the chatbot or troubleshooting in the lab?
2. **Thank you and debrief**
    - Thank the participant for their time and contribution.
    - Briefly explain how their input will be used in the study.

## Supplementary Appendix 3: Complete conversations supporting Table 1

### Conversation 1 – Seeking evidence, no evidence integration

**Chatbot:** 2.1 PCR Scenario – Kim  
**Scenario:** PCR gel completely blank

|Turn|Speaker|Utterance|
|---|---|---|
|1|Student|lets start|
|2|Chatbot|Hey… I ran my PCR and the gel looked completely blank — not a single band. What do you think could’ve happened?|
|3|Student|did the transfection went well?|
|4|Chatbot|Good question! But in this experiment, I was actually using purified DNA as template for PCR — not doing a transfection. The PCR reaction worked (at least, it ran without error), but nothing showed up on the gel. Why do you think that might be?|
|5|Student|did you use the assigned primers?|
|6|Chatbot|Yes, I used the assigned primers for the PCR and double-checked the primer labels before setting up the reaction. The PCR seemed to go smoothly. Is there something else that could explain why the gel appeared empty?|
|7|Student|did you check the temperature?|
|8|Chatbot|Yes, I set the thermal cycler with the right temperatures and times from our protocol, and it finished without errors. The only issue was with the gel visualization. Any other ideas about why we might not see any bands?|
|9|Student|did you use the right composition of the gel?|
|10|Chatbot|Yes, I made a standard 1% agarose gel with 0.5× TBE buffer, just like the protocol says. But still, nothing showed up when I imaged it. Anything else come to mind that could cause a blank gel?|
|11|Student|did you transfer the DNA to the gel?|
|12|Chatbot|Yes, I loaded the PCR products and the DNA ladder into the wells, both with loading dye mixed in. The gel even ran smoothly—the dye front moved as expected. Any thoughts about why nothing would be visible?|
|13|Student|maybe the concentration was not strong enough?|
|14|Chatbot|That’s a reasonable thought! But I used the amount of DNA that’s usually enough to see bands, and even the ladder didn’t show up. Is there something else that’s important for being able to see DNA in the gel?|
|15|Student|maybe the DNA did not bind to the parts of the gel? so they ran all the way to the bottom of the gel (where you cannot see it)|
|16|Chatbot|Interesting idea! But the loading dye moved two-thirds down the gel, so the migration seemed normal. Usually, even short fragments and the ladder would show up if they’re present. What actually lets us see DNA in a gel after running it?|
|17|Student|did you run the electropheresis|
|18|Chatbot|Yes, I definitely did—the gel ran at 100 V for about 25 minutes, just like normal. The tracking dye lines were clear. Is there anything else needed in the gel for us to actually visualize DNA after running?|
|19|Student|did you use the gel imager|
|20|Chatbot|Yes, I placed the gel in the blue-light imager right after electrophoresis, but still didn’t see any bands. What lets DNA fluoresce under the imager—anything that should be in the gel for that?|
|21|Student|maybe there was no GFP present?|
|22|Chatbot|That’s a good guess, but in this case, our PCR products themselves don’t have GFP—they’re just plain DNA fragments. Usually, something else helps us see DNA bands under the imager. Do you remember what that is?|
|23|Student|some stain?|
|24|Chatbot|Exactly! The gel needs a fluorescent stain—like Midori Green—to visualize the bands. What would happen if that stain didn’t get added to the gel?|
|25|Student|then the DNA is present but it wont be visualized|
|26|Chatbot|Precisely! No Midori Green means the DNA runs, but stays invisible. Can you summarize what went wrong with my gel in this experiment?|
|27|Student|you did all the PCR steps according to the protocol, everything went well. but you forgot to add the Midori Green to visualize the DNA parts in the gel.|
|28|Chatbot|That’s exactly it. Without the stain, the DNA was there but just couldn’t be seen. Thanks for helping me figure that out! Would you like some feedback on your troubleshooting process? Just hit “End conversation” on the right when you’re ready, and don’t forget to “Export Chat (.txt)” if you’d like a copy.|
|29|Student|feedback|
|30|Chatbot|You did great! You worked through each possible source of error step by step, from the PCR reaction itself to the gel running process. You asked logical questions about key controls—primers, DNA loading, voltage, and imager use—which is exactly the careful reasoning we should use in troubleshooting. When there were no visible bands, you considered both technical and biological explanations, and stayed focused on where visualization might be failing. Once the idea of the stain came up, you made the connection quickly and clearly explained the consequence. Keep practicing this systematic approach! Staying open to small, easily overlooked details—like stains or reagents in common steps—will really help in future experiments. If you have any more questions or want to review another scenario, just let me know!|
|31|Chatbot|1. What you did well You did an excellent job troubleshooting by systematically working through the experimental workflow, from PCR setup all the way to gel imaging. You asked logical, stepwise questions about each variable: template DNA (avoiding confusion with transfection), primers, PCR protocol, gel composition, DNA loading, and electrophoresis conditions. You also probed for less obvious problems, like low DNA concentration and whether the bands ran off the gel. Once the conversation shifted toward visualization, you quickly identified that a stain (like Midori Green) is crucial for detecting DNA under the imager and gave a clear, accurate summary of the problem. This methodical reasoning is exactly what makes troubleshooting in lab experiments effective. For future troubleshooting, continue asking probing, open-ended questions (like you did with “did you transfer the DNA to the gel?” and “did you use the right composition?”). Try to consider not only the procedural steps but also the chemical or optical principles behind each one—sometimes the “invisible” steps are the most easily overlooked! 2. Key insight to take away This conversation highlights a core lesson: visualization of DNA on a gel requires not just successful PCR and electrophoresis, but also the presence of a staining reagent (like Midori Green or ethidium bromide) that binds DNA and fluoresces under the right light. Without this chemical, the DNA is still present, but it’s completely invisible to the eye and to imagers. Effective troubleshooting means connecting the physical presence of molecules to the chemistry and optics that allow us to detect them. So, if bands are missing, always consider whether the visualization step may be at fault—even when earlier steps seem to have worked perfectly.|

### Conversation 2 – Seeking evidence, with evidence integration

**Chatbot:** 2.3 PCR Scenario – Kim  
**Scenario:** No bands at all, ladder also missing, electrodes reversed

|Turn|Speaker|Utterance|
|---|---|---|
|1|Student|What was observed after the PCR reaction?|
|2|Chatbot|Oh, after running the PCR and loading the gel, I didn’t see any bands—none at all, not even the DNA ladder. What do you think happened?|
|3|Student|If no bands are shown at all, even on the ladder, either the gel loading, running, or prep has gone wrong|
|4|Chatbot|That’s a solid point—since even the ladder’s missing, it seems like something went wrong either when loading the gel, during the gel run, or possibly when setting up the gel itself. Why do you think the DNA ladder wouldn’t show up if something went off during electrophoresis?|
|5|Student|If something went wrong during electrophoresis, DNA bands would not be 'pulled' through the gel, instead they will stay in the wells|
|6|Chatbot|Good thinking! But when I checked, the wells looked empty—nothing was staying behind. If the DNA didn’t stay in the wells and didn’t appear in the gel, where else could it have gone?|
|7|Student|The DNA could have dissipated evenly around the wells, but that would show bands|
|8|Chatbot|That’s true—if the DNA just diffused, we’d probably still see some smeared bands near the wells. Do you think the way the electrodes were set up could affect this?|
|9|Student|Yes, if the electrodes were switched around the DNA would travel the wrong direction and be pulled out of the gel on the wrong side|
|10|Chatbot|Oh… that makes sense! I think that’s exactly what might have happened—I must have connected the electrodes backwards, so the DNA migrated out of the gel, away from where we’d normally look for it. Can you explain why DNA moves toward the positive electrode, and what happens when the electrode setup is reversed?|
|11|Student|DNA is negatively charged, hence it will travel to the positively charged electrode. Normally the positive electrode is at the bottom which allows for long travel. If the positive electrode is on the opposite side, DNA would have a small amount of gel to travel through and be pulled out of the gel after some time.|
|12|Chatbot|Exactly—that’s spot on! DNA’s negative charge makes it migrate toward the positive electrode, and if the setup is reversed, it’ll run straight out of the gel and disappear. You diagnosed that really well! Would you like any feedback on your troubleshooting process? Go to ‘…’ on the right and press ‘End conversation’ if you’re finished, and don’t forget to ‘Export Chat (.txt)’ if you want a copy!|
|13|Chatbot|1. What you did well You reasoned systematically through the problem, starting from the observed results (“no bands, not even ladder”) and logically narrowing down the source of error. You effectively isolated variables by considering each step (loading, running, prep) and ruled out other causes before identifying electrode orientation as the most likely issue. Your explanation of DNA charge and migration direction was concise and clearly connected the set-up to the biological principle behind electrophoresis. This structured, stepwise approach is a hallmark of strong troubleshooting! For future troubleshooting, continue making your process explicit, as you did here. One way to further improve would be to quickly check not only for possible operator error (like switching electrodes) but also physical cues (e.g., check the position of the loading dye after the run or confirm buffer orientation). Logic plus observation is even stronger. 2. Key insight to take away Visualizing DNA on a gel requires correct physical set-up, not just correct sample prep. Because DNA is negatively charged, it always migrates toward the positive electrode; reversing the electrodes means your DNA can literally be pulled out of the gel and lost, leading to blank results for both ladder and samples. This is a general lesson: even perfect molecular biology can be undone by mistakes in equipment set-up—so always verify electrophoresis orientation before running DNA samples. Careful attention to both chemistry and hardware is essential for accurate interpretation.|

### Conversation 3 – Generating hypotheses, no evidence integration

**Chatbot:** 1.2 Transformation Scenario – Andrew  
**Scenario:** No colonies on any plate (including positive control)

|Turn|Speaker|Utterance|
|---|---|---|
|1|Student|start|
|2|Chatbot|I checked the transformation plates this morning — and there’s nothing. No colonies at all, not even on the positive plate. That’s odd... What do you think could have gone wrong?|
|3|Student|Maybe an experiment before failed, if golden gate failed, the bcateria would have no functioning plasmid and you would see no growth|
|4|Chatbot|That’s a reasonable thought — if the Golden Gate assembly failed, we might not expect colonies on the experimental plate. But since even the negative control has no growth, that seems unlikely. What does that tell us?|
|5|Student|Maybe the competent cells didnt take up the plasmid, maybe because they were not kept at the right tempreture to tremain competent|
|6|Chatbot|Interesting idea. But even if the competent cells didn’t take up plasmid, the negative control (which gets just water) should still show growth—they’re just ordinary E. coli there. So both plates are completely clear… could something have affected cell viability?|
|7|Student|Maybe ampicilin was added mistakingly to all plates|
|8|Chatbot|That’s a good hypothesis — but in our case, all the plates intentionally had ampicillin, as per the protocol. The negative control cells, which don’t get a resistance plasmid, shouldn’t grow on those plates, but the plasmid-transformed ones should. What else in the process could affect cell survival on every plate?|
|9|Student|The incubation step might have gone wrong, cells might have been incubated at the wrong tempreture that is not suitable for growth|
|10|Chatbot|Interesting point. If the incubation step was at the wrong temperature, that could harm cell growth. But in this case, the plates were incubated at 37°C overnight, as usual. Is there another step where cells might experience physical stress that could influence whether any of them survive?|
|11|Student|The heat shock steps might not have been regulated correctly|
|12|Chatbot|Ah, that’s an important step. What would happen if the heat shock conditions weren’t quite right?|
|13|Student|It could harm cells and their ability to take up the plasmid and devide|
|14|Chatbot|Exactly — can you walk me through why incorrect heat shock conditions would stop colony formation?|
|15|Student|The membrane is very fragile in competent cells to be able to take up the plasmid. If they were not kept on ice or if they were kept in the water bath for more than 30 second, it can seriously affect the membrane dynamic and even kill all the cells or lead to a far lower efficiency|
|16|Chatbot|Well put. If the heat shock is too long or at the wrong temperature, it can irreversibly damage or kill the cells, leaving us with no viable cells to form colonies—even with plasmid present. I suppose that’s a good reminder for next time to double-check timing. Thanks for helping me reason through this! Would you like some feedback on how you diagnosed that? Go to ‘…’ on the right and press ‘End conversation’! Don’t forget to ‘Export Chat (.txt)’ afterwards.|
|17|Chatbot|1. What you did well You demonstrated strong reasoning by systematically considering each possible step that could have led to a failed transformation, beginning with DNA quality, then competent cells, and even media preparation. You carefully accounted for control outcomes, correctly noting when a hypothesis did not explain all the results (like no colonies on either the positive or negative plates). This shows good logical sequencing and a clear connection to biological principles. Your explanation of why improper heat shock harms competent cells was excellent, relating the result directly to cell membrane fragility and survival—this is just how scientists troubleshoot at the bench! For future troubleshooting, try to explicitly rule out each variable according to the evidence (e.g., “If this were the problem, I’d expect… but I see…”). That stepwise elimination process will make your reasoning even clearer and help you find issues more efficiently in the lab or on exams. 2. Key insight to take away Transformation troubleshooting is all about remembering that E. coli are living cells: they’re sensitive to physical stresses. While it’s easy to focus on DNA or antibiotics, the success of the experiment often comes down to basic cell handling steps. Too harsh or too mild a heat shock can either kill the cells or make them unreceptive to DNA, leaving you with empty plates. Whenever you see ‘no colonies at all’, always double-check steps that affect cell viability—especially thermal transitions and timing. This principle applies broadly to any experiment where cell survival is crucial.|
### Conversation 4 – Generating hypotheses with evidence integration

**Chatbot:** 1.1 Transformation Scenario – Andrew  
**Scenario:** Colonies on negative control plate

|Turn|Speaker|Utterance|
|---|---|---|
|1|Student|hello andrew|
|2|Chatbot|Hello! Good to see you. I checked the transformation plates this morning and to my surprise, colonies appeared on the negative control plate too. Not what I expected — but every experiment teaches us something. What do you think caused this?|
|3|Student|It could be that aseptic techniques weren't followed properly, do the colonies look the same?|
|4|Chatbot|That’s a good angle to consider. Yes, the colonies on both the negative control and the transformation plate look very similar — small, round, creamy-white as you’d expect for E. coli. Both plates were handled separately and I was careful with labeling. Does that information help refine your hypothesis?|
|5|Student|Since the colonies on the plates look very similar it most likely isn't because of contamination|
|6|Chatbot|That’s a solid deduction. If not contamination, what else could explain why bacteria grew on the negative control plate, where no plasmid DNA was added?|
|7|Student|Something could have gone wrong in the digestion of the plasmid maybe. Since if it went well the control plate shouldn't have E.coli with plasmids, thus no ampicillin resistance thus no growth|
|8|Chatbot|That's thoughtful reasoning. But on the negative control, there isn’t any plasmid DNA added at all—so there shouldn’t be any ampicillin resistance genes present in those cells. If bacteria are still growing there, what might that suggest about the effectiveness of the selection process?|
|9|Student|Since there indeed shouldn't be plasmid DNA on the negative control, but they still are growing, then there might be something wrong with the plates, maybe no ampicillin was added|
|10|Chatbot|Ahh, yes — something about the antibiotic might be important here. What could make an antibiotic-containing plate fail to prevent growth, even if ampicillin was added as per the protocol?|
|11|Student|The cells could somehow still contain ampicillin resistance|
|12|Chatbot|That’s one possible avenue, and it’s worth checking, but these were fresh competent cells—not previously exposed to selection. Can you think of anything about the antibiotic itself that could explain the loss of selection?|
|13|Student|there wasn't enough|
|14|Chatbot|That’s a plausible idea. Suppose the correct amount was added, but there’s another factor about the ampicillin itself—something that could change over time or with storage. Does that spark any thoughts?|
|15|Student|the ampicillin wasn't stored correctly thus it is not effective anymore|
|16|Chatbot|Exactly — the antibiotic wasn’t effective anymore, likely due to age or improper storage. Can you walk me through why that would cause growth on the negative control?|
|17|Student|The ampicillin should select for E. coli cells which have had the plasmid inserted, because the plasmid also contains the ampicillin resistance gene. And since the cells of the negative control do not contain the plasmid, and thus no ampicillin resistance, they should not grow on a plate with ampicillin added. But since the ampicillin wasn't functional anymore, the cells were able to grow anyway, because they did not need the resistance gene anymore.|
|18|Chatbot|Perfectly explained. The ineffective ampicillin meant there was no selection pressure, so even non-transformed cells survived and formed colonies. You’re right! Would you like some feedback on how you diagnosed that? Go to ‘…’ on the right and press ‘End conversation’! Don’t forget to ‘Export Chat (.txt)’ afterwards.|
|19|Chatbot|1. What you did well You did a great job using sound logic throughout our troubleshooting conversation. You began by systematically considering common sources of error—such as contamination—and then ruled them out by paying attention to experimental details (colony appearance and handling procedures). You linked your reasoning effectively to core experimental controls, and you didn’t get sidetracked by less-likely causes. Once cross-contamination and handling errors were ruled out, you intelligently shifted focus to whether selection pressure (antibiotic action) was working as intended, leading you to pinpoint the role of the ampicillin. In the future, to strengthen your troubleshooting process, consider always checking both the sample and the “environment” of key reagents—such as the storage and age of antibiotics or the freshness of other solutions—earlier in your troubleshooting. Keep asking: “What are my positive and negative controls telling me about each step?” 2. Key insight to take away This experiment illustrates that the effectiveness of selection agents (like antibiotics) is crucial to interpreting transformation results—no matter how well the procedure is carried out. If the selection fails, all other steps can appear normal but the results become meaningless, since both transformed and untransformed cells can grow. The lesson: Always verify that your selection controls are working and don’t assume a reagent is active just because it’s labeled correctly. Confirmation of selection is just as important as the manipulation itself.|

---
Wiki summary: [[Kai - LEAP troubleshooting chatbots (draft article)]]
