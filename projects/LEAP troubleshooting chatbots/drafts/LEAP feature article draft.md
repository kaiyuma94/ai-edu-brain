---
type: draft
date: ""
date_estimated: false
language: en
project: "[[LEAP troubleshooting chatbots]]"
status: draft
summary: "Current draft of the LEAP feature article."
raw: "[[raw/my-archive/Research/LEAP/elife_feature_article_draft]]"
created: 2026-12-11
updated: 2026-12-11
---
# LEAP feature article draft

# Preparing students for when experiments fail: AI chatbots as troubleshooting practice


## Abstract

Undergraduate laboratory courses offer limited opportunities to practise troubleshooting failed experiments. We introduced AI chatbot simulations into a biomedical sciences practical course, allowing students to investigate experimental failures before performing the corresponding laboratory methods. We examined students’ experiences through surveys (n=30) and interviews (n=7), and analysed 442 student-chatbot conversations from 37 students to investigate their troubleshooting approaches. Students generally perceived the activity as relevant and educationally useful. Conversation analysis revealed different approaches to troubleshooting. Some students primarily requested information about experimental procedures, others proposed possible causes, while others used both approaches. However, these orientations did not determine how consistently students used evidence to guide their investigation. Most conversations did not explicitly integrated obtained information from the chatbot. The chatbots showed variability in student guidance. Our findings suggest that AI chatbots can provide opportunities for repeated troubleshooting practice, while highlighting the importance of explicitly teaching students to use evidence to guide their investigations.




## Practical courses leave little room for failed experiments
Practical classes are usually designed around experiments that are expected to work, whereas research often involves results that are unclear or unexpected. Protocols can guide students through the steps of an experiment, but they offer much less help when a transformation produces no colonies, a PCR yields no band, or a Western blot is blank. Learning how to interpret and troubleshoot these outcomes is therefore an important part of developing as a laboratory scientist [Amleh et al].

Many undergraduate practicals nevertheless retain a “cookbook” format. Students follow a prescribed series of steps and work towards a result that is already known [Riches-Suman et al]. This format is useful for learning basic techniques. However, it does not teach students what to do when they obtain a result that differs from expectation. Practical constraints contribute to this gap. A course may offer only one opportunity to perform a particular experiment. Reagents, samples, equipment and teaching time are limited. When a student's experiment fails, supplying a replacement sample may be the only way to keep the rest of the practical on schedule. As a result, failed experiments are often treated as problems to bypass rather than opportunities for investigation.

_Pipettes and Problem Solving_, previously described in this journal [Papilo et al], addresses the same educational problem. In that approach, an experienced researcher presents a failed experiment to graduate students, who discuss how they would investigate it. This explicitly brings out practical knowledge that researchers otherwise acquire implicitly.

We wanted to adapt this principle for undergraduates, who had less laboratory experience to draw on, while also making repeated troubleshooting practice feasible for a larger cohort. Generative AI chatbots offered a way to give each student several interactive cases to investigate independently before discussing them with a teacher. Using AI chatbots to offer interactive simulations have previously been used in other domains, for instance for clinical reasoning education [Scherr et al] or for communication training [Bakhaya et al]. We used these ideas to create chatbot scenarios in which a laboratory technician described a failed experiment and responded to students' attempts to diagnose the cause.

In this article, we describe how we incorporated these scenarios into a bachelor biomedical sciences practical course. Using surveys, interviews and student-chatbot conversations, we examined how students experienced the activity and how they approached the troubleshooting cases. We also consider how the chatbot influenced their reasoning and discuss practical lessons for instructors developing similar activities with generative AI.

## A chatbot between preparation and laboratory work
We introduced the activity in _Biomedical Sciences Practical_, a full-time bachelor course worth 5 ECTS. Forty biomedical sciences students followed the course over three weeks. The main experiments covered bacterial transformation, PCR, Western blotting and fluorescence microscopy.

Before each main experiment, students read the relevant scientific background and protocol. They then completed three chatbot scenarios about the method they were preparing to use. Teachers discussed the scenarios in small groups during the morning lab briefings. This allowed students to compare their reasoning and gave teachers an opportunity to correct misconceptions before students performed the experiment in the laboratory (**Figure 1**).

Each chatbot was created using GPT-4.1 (OpenAI) and configured with a structured prompt that defined the scenario, the underlying cause of failure and the chatbot's behaviour (**Appendix 1**). Students accessed the chatbots through a dedicated AI platform that provided unlimited, anonymous access. Conversations were student-led: students decided what to ask and which possibilities to investigate, with the aim of identifying the cause of the failed experiment.

The prompt assigned the chatbot two roles. As scenario provider, it described the unexpected result and answered questions from the perspective of the technician. The cause of failure was fixed in advance and hidden from the student. As scaffolding tutor, it asked students to explain their reasoning, encouraged them to consider possible causes and prompted them to justify their diagnosis. This approach resembles self-explanation strategies used in clinical reasoning education, where encouraging students to articulate their reasoning has been shown to support diagnostic performance [Chamberland et al., 2011, 2015]. When the student ended the conversation, the chatbot provided personalised feedback on the overall troubleshooting process.

Across the course, each student could encounter twelve simulated failures before working with the corresponding methods.

> **Figure 1. The chatbot scenarios formed part of students' preparation for laboratory work.** **(A)** Students read background material and the protocol, completed three chatbot scenarios, discussed the cases with a teaching assistant, and then performed the experiment. This flow is repeated for experiments covering bacterial transformation, PCR, Western blotting and fluorescence microscopy. **(B)** A short deidentified excerpt shows how a student interacts with the AI chatbot (left). The chatbot supplies the scenario, guided the exchange and provided feedback at the end. A schematic representation of the conversation flows between student and AI chatbot (right)

## How we examined the activity
At the start of the course, we explained the study and obtained written informed consent. Thirty-seven students allowed us to use their conversations, thirty completed the final-day survey and seven were interviewed within two weeks after receiving their grades. The Ethical Review Board of the Dutch Society of Medical Education approved the study (2024.8.8). 

The survey used twelve validated items from the Reduced Instructional Materials Motivation Survey (RIMMS), which examines four components of motivation in an instructional activity: Attention, Relevance, Confidence and Satisfaction (ARCS)[Loorbach et al.]. We averaged three items per domain, assessed internal consistency and compared scores with the neutral midpoint using Wilcoxon signed-rank tests with Holm correction. In addition, we added study-specific questions about troubleshooting experience. The full questionnaire is detailed in the supplement.

To help interpret the survey findings, two researchers independently reviewed the interviews for students’ previous troubleshooting experience, their perceptions of the chatbots and their stated troubleshooting approaches. We used these accounts to provide context for the survey responses rather than to conduct a full thematic analysis.

We examined the chatbot logs through a line-by-line AI-assisted content analysis. We also derived metadata on the number and length of conversations, student turns, words per turn, timing and estimated active duration. The coding framework was developed through researcher familiarisation and manual coding of 18 conversations, then applied to the complete dataset using a large language model (GPT 5.6 Terra). Each run was performed twice to check for consistency. The full codebook, prompts and analysis procedures are provided in the supplement. 

## How students experienced the activity
We first wanted to know whether students considered chatbots a suitable format for practising troubleshooting. We assessed their perceptions using the RIMMS questionnaire, which separates attention, relevance, confidence and satisfaction. Interviews provided further context for the survey findings.

Students generally perceived educational value in the activity (**Figure 2**). Mean scores were above the neutral midpoint for Attention (3.41, Holm-adjusted _p_=0.018), Relevance (4.03, _p_<0.001) and Confidence (3.53, _p_=0.018). Satisfaction did not differ significantly from the midpoint after correction (3.39, _p_=0.051). The Attention, Confidence and Satisfaction items had sufficient internal consistency to support combined scores (Cronbach’s α=0.75–0.88). 

The Attention items examined whether the chatbot’s responses, organisation and variation helped students remain engaged. The interviews indicated that this engagement partly came from having to participate actively in the conversation. One student distinguished the activity because it required students to actively engage:

> [QUOTE from interview 0018] “I feel like I was more inclined to pay attention to the chatbot than I'm usually inclined to pay attention to lectures or tutorials or other [teaching activities]. Because it was more interactive.”

The Relevance items addressed connections to prior knowledge, the importance of troubleshooting and usefulness during laboratory work. At least two-thirds of respondents rated each item positively. Because these items did not form a strongly consistent scale (Crohnbach α=0.50), we interpret them as related but distinct aspects of perceived relevance. One interviewee described how the activity was an enjoyable way for applying the reading material: 

> [QUOTE from interview 0014] "whenever I did the chat, I was not only actively applying the information I had just been reading ... you're ... trying to figure out what's the issue, what's happening ... it's a very fun way to engage with not only the information, but to apply the information"

All seven interviewees reported no previous instruction in troubleshooting, although some had encountered failed experiments during practical courses. One student perceived previous practicals as:

> [QUOTE from interview 0012] “With the courses we have now, like there’s not much troubleshooting ... it’s all like ... cookbook chemistry.”

The Confidence items asked whether students believed they could learn effective troubleshooting and handle unexpected laboratory results. Interviewees valued the opportunity to work progressively towards an answer:

> [QUOTE from interview 0016] “It asked me questions and then it was more of a pointing me in the right direction so I can figure it out myself.”

The chatbot also provided a setting in which some students felt comfortable expressing uncertainty:

> [QUOTE from interview 0013] “You can ask questions without shame or just without anxiety of thinking like ‘oh what are they going to think of me?’ or ‘is this a dumb question?’”

The Satisfaction items showed a less uniform response. 23/30 respondents agreed that completing the scenarios felt good. 12/30 reported that they enjoyed working with the chatbot, while 9/30 wanted to continue working with it. The interviews provide possible context for this difference. Some students found the scenarios repetitive or predictable. Others described conversational loops in which they had to repeat an explanation after already identifying the diagnosis. The mandatory and submitted nature of the activity also shaped how students approached it:

> [QUOTE from interview 0015] “At some point I feel like, ‘Oh, am I being tested?’ ... So then I was like, maybe I can Google it and then tell the AI the answer.”


> **Figure 2. Students generally perceived the chatbot activity as educationally valuable, while their satisfaction varied between different aspects of the experience.** **(A)** Mean ratings and bootstrap 95% confidence intervals for the twelve individual ARCS items (_n_=30). **(B)** Mean scores and bootstrap 95% confidence intervals for the four ARCS domains, calculated by averaging three items per domain. Responses ranged from 1 (“not true”) to 5 (“very true”). The dashed line marks the neutral midpoint of 3. An asterisk indicates that the domain score differed from the midpoint at _p_<0.05 in a two-sided Wilcoxon signed-rank test after Holm correction across the four domain tests.

## How students troubleshoot
We asked the interviewees how they approached the troubleshooting scenarios. They had little experience of troubleshooting as an explicitly taught skill, and none reported receiving formal instruction in how to investigate a failed experiment.

> [QUOTE from interview 0016] “Before, even if I did some troubleshooting, I wasn’t really aware that, oh, now I am doing troubleshooting and this is the approach that I want and like to use.”

Students often found it difficult to describe a general method and instead reconstructed what they had done in particular scenarios. Two orientations nevertheless became apparent. Some students described starting with a possible explanation:

> [QUOTE from interview 0018] “I do form a hypothesis. So it’s always like, ‘Oh, did something maybe go wrong here?’ […] If something went wrong during that step, then it could have been this, this and this.”

Others described moving through the experimental procedure and requesting information about successive steps:

> [QUOTE from interview 0016] “I had to think, ‘Oh, what are the things that can really affect the final result?’ [...] And then I kind of chronologically kept asking the bot.”

These orientations loosely reflect Klahr and Dunbar’s dual-space model of scientific reasoning. In this model, problem solving involves search within a space of possible hypotheses and a space of experiments or observations that can provide evidence [Klahr and Dunbar, 1988]. Effective scientific reasoning also requires coordinating hypotheses with evidence, using observations to evaluate and revise possible explanations [Kuhn, 1989].

We examined whether these orientations were also visible in the chatbot conversations. The 37 consenting students contributed 442 eligible conversations containing 2,720 student messages. The median conversation contained six student messages, with a median of 11 words per message, and reached the solution after 5.6 minutes.

Guided by our reading of the conversations and the dual-space model, we coded the troubleshooting action performed in each student message. _Probe_ indicated that a student requested information, such as whether a reagent had been added or a control had worked. _Propose_ indicated that a student suggested a possible cause of the failed experiment. Because the chatbot also acted as a tutor, students sometimes responded to requests to explain their reasoning or evaluate their approach. We coded these responses separately as _Explain_ and _Evaluate_.

We used AI-assisted coding with the complete conversation as context. Of the 2,720 student messages, 34.9% were coded as _Propose_, 32.2% as _Probe_, 23.7% as _Explain_ and 5.0% as _Evaluate_; 4.2% contained no codeable move. Agreement was 92.8% between two complete coding runs and 92.9% in comparison with the researchers’ manually coded sample (see Extended Materials).

A conversation was classified as probe-led when it contained more _Probe_ than _Propose_ messages, hypothesis-led when _Propose_ messages were more frequent, and balanced when the two occurred equally often. Of the 442 conversations, 178 were probe-led, 225 hypothesis-led and 39 balanced. Students were classified as probe-enriched or hypothesis-enriched when at least two-thirds of their conversations had the corresponding orientation. Students who met neither threshold were classified as flexible. This identified ten probe-enriched, 15 hypothesis-enriched and 12 flexible students (Figure 3A).

Closer reading showed that either orientation could proceed sequentially or make active use of the available evidence. Probing could take the form of checking successive protocol steps or using each answer to determine which information would be most useful next. Similarly, students could propose several causes in succession or revise their hypotheses in response to the available evidence. Neither orientation was therefore inherently evidence-informed. Table 1 illustrates these different forms of troubleshooting.

**Table 1. Evidence seeking and hypothesis generation could occur with or without visible evidence integration.**

| Main troubleshooting strategy | Evidence integration | Selected excerpt                                                                                                                                                                                                                                                                                                                                                                               |
| ----------------------------- | -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Seeking evidence              | No                   | “Did you use the assigned primers?”  <br>“Did you check the temperature?”  <br>“Did you use the right composition of the gel?”  <br>  <br>_The chatbot ruled out each step before directing attention to the missing stain._                                                                                                                                                                   |
| Seeking evidence              | Yes                  | “What was observed after the PCR reaction?”  <br>  <br>_The chatbot reported that no bands were visible, including the DNA ladder._  <br>  <br>“If no bands are shown at all, even on the ladder, either the gel loading, running, or prep has gone wrong.”  <br>  <br>_After learning that nothing remained in the wells, the student investigated whether the electrodes had been reversed._ |
| Generating hypotheses         | No                   | “Maybe an experiment before failed…”  <br>“Maybe the competent cells…”  <br>  <br>_The student subsequently proposed misplaced ampicillin, incorrect incubation and faulty heat shock as the chatbot rejected each possibility._                                                                                                                                                               |
| Generating hypotheses         | Yes                  | “It could be that aseptic techniques weren’t followed properly.”  <br>“Since the colonies […] look the same, it’s likely not because of contamination.”  <br>  <br>_The similar growth on both plates led the student to reject contamination and investigate ineffective ampicillin._                                                                                                         |

We then examined how often students visibly integrated evidence into their troubleshooting. We coded a _Probe_ or _Propose_ move as evidence-integrated when it explicitly used an earlier scenario-specific observation to narrow the investigation. This included using information to reject, support or prioritise a possible cause, or to select a check that could distinguish between the remaining explanations. Asking about the next protocol step, offering another plausible cause or repeating the chatbot’s response did not meet this definition unless the available evidence clearly shaped the move.

Of 1,787 eligible _Probe_ or _Propose_ messages, 287 (16.1%) showed evidence integration, with an agreement of 90.5% between two coding runs. We found no significant difference between probe-enriched, hypothesis-enriched and flexible students after accounting for scenario, move type and chatbot support. Evidence integration also did not increase over successive scenarios after differences between experiments were taken into account. Integrated moves were more frequent following chatbot prompts than in independently initiated responses. This association indicates that the reasoning visible in the logs partly reflected how the chatbot guided the conversation.

The profiles therefore described the route students took through a problem, but not how consistently they used new information. Across profiles, students often continued with another question or possible cause without making clear how the previous answer had changed their investigation. Because the coding required this connection to be explicit or unambiguous, these findings concern evidence integration visible in the conversations; students may have considered information without expressing that reasoning in their messages.

>**Figure 3. Troubleshooting orientation and evidence integration varied between students.**  
**A)** Each grey circle represents one conversation, positioned according to the relative frequency of _Probe_ and _Propose_ moves (−1, exclusively probe-led; +1, exclusively hypothesis-led). Diamonds show each student’s mean orientation across conversations. Students were classified as probe-enriched or hypothesis-enriched when at least two-thirds of their conversations showed the corresponding orientation; the remaining students were classified as flexible/mixed. **B)** Percentage of each student’s eligible _Probe_ and _Propose_ moves that explicitly used information from an earlier chatbot response to guide the next troubleshooting step. The dashed line shows the overall proportion of evidence-integrated moves (16.1%; 287 of 1,787 moves). Students are shown in the same order in both panels. Data comprise 442 conversations from 37 students. The proportion of evidence-integrated moves did not differ significantly between the three profiles.Student labels S01–S37 were assigned for this analysis and do not correspond to the participant numbers used for interview quotations.


## Chatbot guidance shapes the learning activity

We considered whether the conversation logs could also be used to assess individual students’ troubleshooting skills. Although the logs showed how students searched for causes and sometimes integrated new information, they did not provide a standardised basis for comparing ability. The observations disclosed, hints provided and point at which the solution was revealed varied between conversations.

This problem partly reflects the variability of LLM responses and their imperfect adherence to system instructions [Ouyang et al.,; Geng et al.,]. We could describe how the chatbot should behave, but these descriptions did not function as fixed decision rules. The chatbot did not apply a consistent threshold for deciding when a student was “struggling” or needed a hint. Two students starting in a similar manner could therefore receive different levels and timing of support and opportunities to integrate new evidence, leading to different troubleshooting processes.

This is illustrated In the following example:

> **Student:** “The staining or loading buffer was not added.”  
> **Chatbot:** “That’s a reasonable thought, but I did add the loading dye and the staining dye to the gel. And also, the DNA ladder is missing too… What might that tell us?”  
> _(PCR scenario 2.3; session ID: 2f482a78-c8c2-4011-8b9d-6c31b7dd3fce)_

Here, the chatbot corrected the student’s proposal and provided a new observation. This gave the student a direct opportunity to integrate that information into the next troubleshooting move. In another conversation, the chatbot might continue asking open questions. Whether a student displayed evidence integration therefore reflected both their own approach and the guidance generated by the chatbot. Moreover, the chatbot also varied in when it requested explanations, further changing which parts of students’ reasoning were made explicit.

A further limitation was that generated responses could contain incorrect or misleading information. We therefore audited all 442 conversations. We identified 11 conversations in which the chatbot made a clear scientific error, and an additional 11 that contained misleading affirmations. For example, the chatbot affirmed a student’s incorrect claim that DNA would remain stationary with reversed electrophoresis electrodes before correctly explaining that the DNA would migrate out of the gel. Although such episodes were uncommon, they could misdirect students and alter the reasoning recorded in the conversation. 

These findings highlight a broader challenge in AI-supported education: performance during an AI-assisted activity does not necessarily reflect what students can do independently. Research in mathematics education has similarly shown that AI assistance can improve performance during practice without improving subsequent independent performance [Bastani et al., 2025]. The guidance provided by the chatbot therefore needs to be considered when interpreting students’ reasoning and evaluating their learning.

## Implications for teaching troubleshooting

Our study shows how a chatbot activity can give bachelor’s biomedical sciences students explicit practice with failed experiments. Students engaged with the scenarios and generally considered them educationally useful. Their conversations also showed different ways of beginning an investigation: some students favoured probing for information, some more often proposed possible causes, and others used both approaches across scenarios. These orientations did not determine how consistently students used new information to guide their troubleshooting process.

The students reported little formal teaching in troubleshooting. Their approaches gave them a way into an unfamiliar problem, but did not necessarily used the information obtained. Evidence integration therefore provides a concrete focus to improving this learning activity. 

The chatbot’s tutoring role could be prompted specifically to reinforce the use of evidence. After several proposed causes, it could ask which observation supports the latest one. During a sequence of protocol checks, it could ask how the last answer changes the investigation. This approach is consistent with evidence that AI-supported activities may benefit STEM learning when they augment [Boolzen et al.]. However, more questions are not necessarily better. Some students described repetitive exchanges, and few wanted longer conversations. This highlights the importance of contingent scaffolding, in which support is adapted to what students have already demonstrated [van de Pol et al., 2010]. The prompt should therefore specify when to ask for reflection, offer a clue or reveal the diagnosis. Revised versions would need testing with varied student responses, because clearer instructions alone cannot ensure that a language model follows them consistently [Mu et al., 2025]. 

Next to chatbot improvements, we suggest making the teacher more central in troubleshooting education. They should explicitly instruct students about the troubleshooting process: how an observation changes an investigation by asking what it rules out, which causes remain plausible and what would be most informative to examine next. *Pipettes and Problem Solving* makes investigative choices a subject of open-ended group discussion [Papilo et al]. In our course, the pre-laboratory briefing offers a place for that discussion around the chatbot cases. Teachers can ask which observation changed a student’s view, why another cause was ruled out, and whether the chatbot’s answer fitted the evidence. Teachers can specifically use chat conversations for formative feedback on troubleshooting actions. This human discussion gives students practice in judging both their own reasoning and the AI’s responses, an increasingly important skill when AI can provide plausible answers so readily [Bearman et al., 2024]. The briefing can then connect the simulated investigation to the experiment students are about to perform.


## Limitations

We examined the activity as it was used in a single undergraduate course. This allowed us to describe students’ experiences and interactions, but not to determine whether the practice improved their troubleshooting or laboratory performance. The survey measured perceived value, and the seven interviews helped explain those perceptions without necessarily representing the full cohort. Without a pre- and post-assessment or comparison group, we cannot determine whether the activity improved students’ troubleshooting or laboratory performance.

The conversations captured behaviour within a required activity rather than providing an independent measure of troubleshooting ability. Because chatbot guidance varied, students differed in their opportunities to display evidence integration. The profiles should therefore not be treated as stable student characteristics or as evidence that one group reasoned better. Moreover, our coding captured only connections that students expressed explicitly or unambiguously. The observed proportion represents evidence integration visible in the messages, not all integration that may have occurred in students’ thinking.

The chatbots in this study were powered by GPT-4.1, a conventional large language model. Reasoning-optimised models have since demonstrated improved performance on complex STEM problem-solving tasks [Tschisgale et al., 2025]. Different models or prompts may therefore provide better guidance and make fewer errors, potentially improving the learning experience. The patterns observed in this small cohort provide a basis for further instructional development, but their applicability to other courses and chatbot implementations remains to be examined.
## Conclusion

AI chatbot scenarios can provide repeated opportunities to practise troubleshooting. Our analysis highlighted evidence integration as a focus for explicit instruction and informed proposed changes to the chatbot’s guidance. Troubleshooting education should teach students to use observations to decide which causes remain plausible and what to investigate next. Teachers can build this emphasis into the scenarios and the discussions that follow. Combined with this teaching, chatbot practice can make troubleshooting an explicit part of laboratory education.

---
Wiki summary: [[Kai - LEAP troubleshooting chatbots (draft article)]]
