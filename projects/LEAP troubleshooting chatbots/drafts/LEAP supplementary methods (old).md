---
type: draft
date: ""
date_estimated: false
language: en
project: "[[LEAP troubleshooting chatbots]]"
status: superseded
summary: "Older version of the supplementary methods."
raw: "[[raw/my-archive/Research/LEAP/Supplementary Methods OLD]]"
created: 2026-12-11
updated: 2026-12-11
---
# LEAP supplementary methods (old)

## Study design and educational setting

We conducted an observational mixed-methods study alongside *Biomedical Sciences Practical*, a full-time undergraduate course worth 5 ECTS. The course ran for three weeks and included practical work in bacterial transformation, PCR, Western blotting and fluorescence microscopy. Forty students were enrolled.

Before each of the four experimental components, students read the relevant scientific background and protocol and completed three chatbot scenarios concerning that experimental method. Each scenario presented a predefined experimental failure. The chatbot acted both as the laboratory technician who had performed the experiment and as a tutor who asked the student to investigate the failure. The chatbot was instructed to answer questions from the scenario perspective, request explanations, provide progressively more specific guidance when needed and give feedback on the student's overall troubleshooting process when the conversation ended. The cases were discussed with a teaching assistant during a subsequent small-group briefing before students entered the laboratory.

The study was observational. The chatbot activity was part of the course, but participation in the research was voluntary. The study did not include a comparison group, pre-test or post-test, and it was not designed to estimate an effect on troubleshooting ability or laboratory performance.

## Participants, recruitment and consent

At the start of the course, the researchers explained the study, distributed the study information and protocol, and obtained written informed consent. Students could complete the educational activity irrespective of whether they permitted their data to be used for research. Of the 40 enrolled students, 37 consented to the use of their chatbot conversations. 30 students completed the end-of-course questionnaire and 7 students participated in an interview.

The study was approved by the Ethical Review Board of the Dutch Society of Medical Education [INSERT FORMAL NAME AND APPROVAL NUMBER].

## Data sources
Data were collected from three primary sources during and after the course: (1) an end-of-course questionnaire, (2) semi-structured interviews, and (3) student-chatbot transcripts.

### End-of-course questionnaire
Students completed one online questionnaire on the final day of the course, after they had been given the opportunity to work with scenarios across all four experimental domains. Study data were collected and managed using REDCap (Research Electronic Data Capture) electronic data capture tools hosted at University Medical Center Groningen[Harris 1,2]
The questionnaire contained demographic and prior-use questions and 12 items organised according to the Attention, Relevance, Confidence and Satisfaction (ARCS) model of motivational design [Loorbach 2015], adapted to the use of chatbots for lab troubleshooting. The ARCS model is based on the 36-item Instructional Materials Motivation Survey [Keller 2010]. The complete instrument used in the current study can be found in [the supplementary materials].

**Data analysis of questionnaire**
Age was collected in ordered categories from 18 to 24 years, with a top-coded category of 25 years or older. Gender was treated as a nominal variable. Prior individual use of AI chatbots for study was recorded on a six-category scale from *never* to *daily*. The questionnaire contained three items for each ARCS domain. Attention addressed the quality and arrangement of chatbot responses and the variety of the scenarios. Relevance addressed connections to prior knowledge, the importance of troubleshooting and usefulness for laboratory work. Confidence addressed students' perceived ability to learn troubleshooting and handle unexpected laboratory results. Satisfaction addressed enjoyment, willingness to continue and the experience of successfully completing the scenarios.

Each item used the same five-category scale from 1, *not true*, to 5, *very true*. The score for each domain was the arithmetic mean of its three items, retaining the original 1–5 metric. All 30 respondents answered all 12 ARCS items. Internal consistency was examined because each domain score combined three separate items. Mean item and ARCS domain scores are presented with respondent-bootstrap 95% confidence intervals based on 5,000 resamples. Internal consistency was assessed using Cronbach’s alpha.

### Semi-structured interviews
Semi-structured interviews were held within two weeks after students received their final course grade. Participation was voluntary. All students were invited to join the interview during the course by emailing the lead researcher. Eight students initially responded and seven students completed the interview. The interviews were divided by two researchers. Interviews lasted approximately 35 minutes.

The interviews elicited reflections on working with the chatbots, previous experience of troubleshooting, perceived learning, stated troubleshooting approaches and possible effects of the virtual cases on practical laboratory work. The interviewer used follow-up questions to request examples, clarification or further reflection. The guide was used flexibly so that relevant topics raised by the participant could be explored. Interviews were audio-recorded and transcribed verbatim. Any identifiable data was removed and the students were assigned a number for the purpose of the research.

The interview guide can be found in [the supplementary materials].

**Interview analysis**
We used a focused deductive descriptive analysis of the interview data. The initial analytic categories followed the topics addressed in the interview guide and study questions: (1) prior experience and instruction in troubleshooting; (2) experience of using the chatbots; (3) perceived learning and preparation for laboratory work; (4) perceived limitations of the interaction; and (5) the troubleshooting approaches described by students. The researchers first read all transcripts to familiarise themselves with the material. Each interview was then considered separately, and relevant responses were summarised in a case-based matrix under these deductive categories. Within the categories, more specific codes were refined where needed to describe recurring content. Two researchers independently reviewed the coded summaries and the transcript passages on which they were based, and differences in interpretation were resolved through discussion.

For mixed-methods integration, we subsequently examined the qualitative codes and their supporting transcript excerpts in relation to the four ARCS domains assessed in the survey: Attention, Relevance, Confidence and Satisfaction. This integration followed a _following-the-thread_ approach, in which concepts identified in one dataset are traced across the other dataset to identify convergence, explanation, qualification, or contradiction [Batista et al (AMEE Guide)]. Qualitative findings relevant to each domain were used to explain, contextualise, or qualify the corresponding quantitative findings.

Illustrative quotations were selected only after the researchers agreed that the quotation represented the corresponding descriptive finding. Quotations were not selected to estimate prevalence, and the seven interviews were not used to claim thematic saturation. Interview identifiers are not linked to the students' transcript-derived profiles in the report.

### Student-chatbot transcripts
The educational platform automatically recorded every message exchanged during a chatbot conversation, together with the role of the sender, the conversation and student identifiers, the chatbot scenario and a timestamp. Only conversations from students who had consented to research use were included. The resulting files contained the complete dialogue between the student and chatbot, including the chatbot's concluding feedback.

The source corpus contained 444 recorded sessions from 37 consenting students, of which 442 were eligible after quality control. 111 recorded sessions for each experimental domain before these two exclusions, with 111 Transformation, 111 PCR, 111 Western blot and 109 fluorescence-microscopy conversations retained for analysis.

## Preparation of the conversation corpus
Raw conversation files were clustered by scenario. Conversation and student identifiers were used to join records. Messages were ordered by timestamp. A bare start command or greeting that occurred before the first chatbot response was removed because it did not represent troubleshooting. Student conversations were ordered chronologically. Each retained student message constituted one coding unit. Chatbot messages were retained as context but were not coded as student behaviour. The 442 conversations contained 2,720 coded student turns.

**Development of the conversation codebook**
The researchers read conversations from all four experimental domains and drafted a small functional codebook describing what a student was doing at each turn. The aim was to distinguish the two main forms of diagnostic search—requesting evidence and proposing possible causes—from evidence-based evaluation and explanation. Every student turn received exactly one primary code:

| Code       | Operational definition                                                                                                                                                 |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `PROBE`    | Requests, seeks or checks information relevant to the experiment.                                                                                                      |
| `PROPOSE`  | Introduces a possible causal explanation (hypothesis) while the cause remains unresolved, without explicitly judging it against evidence.                              |
| `EVALUATE` | Uses an observation, control, expected outcome, comparison, contradiction or earlier information to support, reject, compare or revise explanations.                   |
| `EXPLAIN`  | States or summarises the established diagnosis, or explains how an identified cause produces the observed result. This includes explanations requested by the chatbot. |
| `NO_MOVE`  | Contains no substantive troubleshooting contribution, such as an acknowledgement, thanks or administrative request.                                                    |

The main article foregrounds `PROBE`, `PROPOSE` and `EXPLAIN`. `EVALUATE` was retained in the full coding because it identifies explicit use of evidence to discriminate among explanations, but it was too infrequent and conceptually secondary to serve as a main troubleshooting orientation. `NO_MOVE` was excluded from analyses of substantive troubleshooting behaviour.

[
Each turn also received three secondary fields:
- `reasoning_issue` was coded as `none`, `misconception` or `misattribution`. A misconception was an incorrect scientific fact, property, direction or relationship. A misattribution applied an otherwise plausible mechanism to the wrong variable, reagent, component or protocol step.
- `chatbot_support` was coded as `independent`, `prompted` or `supplied`. Independent meant that the student introduced the specific move or causal idea without relevant steering. Prompted meant that the chatbot supplied a clue, but the student formulated the specific response. Supplied meant that the chatbot had already stated the specific cause or reasoning and the student adopted or minimally reformulated it. 
- `diagnosis_origin` was coded as `bot_before_student` or `student_before_bot` bot_before_student meant that the chatbot prompted or supplied the answer before the student reached the conclusion of the scenario. student_before_bot meant that the student independently reached the conclusion of the scenario.  
]

18 conversations consisting of 140 messages were selected for pilot coding. The sample included at least one conversation from every scenario and deliberately covered short, medium and long conversations, early and later positions in the course, and different students. The research team manually coded the pilot conversations and discussed recurrent boundary cases. Particular attention was given to questions that contained tentative hypotheses, the distinction between a proposed cause and an established diagnosis, and the incorrect use of `NO_MOVE` for short or chatbot-prompted explanations. 

We used GPT-5.6 Terra (OpenAI), with reasoning effort set to `xhigh`, to code the conversations. Each conversation was submitted separately through the OpenAI Responses API. The model received the complete ordered conversation so that it could interpret each student turn in relation to the preceding dialogue. To assess repeatability, we repeated the coding of all 2,720 student turns using the same model, prompt and output schema. The two runs assigned the same primary move to 92.8% of turns (Cohen’s κ = 0.900). Here, agreement denotes the percentage of identical classifications, whereas Cohen’s kappa adjusts this value for agreement expected by chance. We also compared the original LLM classifications with 140 manually coded turns from 22 conversations. The classifications agreed for 130 turns (92.9%; κ = 0.901). Four of the ten disagreements concerned the boundary between seeking information (_PROBE_) and proposing a possible cause (_PROPOSE_). These results indicated that the LLM coding was highly reproducible and corresponded closely with the available manual coding.

The model was instructed to code every student message exactly once and to use chatbot message only as context. It returned structured JSON conforming to a strict schema. For each turn, the output contained the primary move, presence of a reasoning issue and chatbot-support level. At conversation level, the model also recorded whether the student or chatbot first stated the expected diagnosis. Each conversation-level judgment was accompanied by one to four supporting student-turn identifiers, except where an absence judgment required no supporting turn.

The LLM performed only the bounded semantic judgments defined above. Message ordering, word and turn counts, profile derivation, statistical tests and figures were produced in Python. The exact prompt, JSON schema and scenario reference can be found on the online repository [Github link].

**Conversation analysis**
`NO_MOVE` turns were excluded from analyses of substantive troubleshooting. The remaining 2,606 student turns were considered substantive. We considered `PROBE`, `PROPOSE` and `EVALUATE` as active troubleshooting turns. `EXPLAIN` was analysed separately because explanations were often elicited or supplied by the tutoring chatbot.

On the conversation level, troubleshooting type was determined based on a continuous orientation measure, which contrasted proposing with probing troubleshooting turns:

```text
(number of PROPOSE turns − number of PROBE turns)
-------------------------------------------------
(number of PROPOSE turns + number of PROBE turns)
```

The score ranged from −1, indicating exclusively probe-led diagnostic search, to +1, indicating exclusively hypothesis-led diagnostic search. A conversation was descriptively classified as probe-led when it contained more `PROBE` than `PROPOSE` turns, hypothesis-led when the reverse was true and balanced when the counts were equal. `PROBE` and `PROPOSE` proportions were not tested as independent outcomes because they are compositionally related.

Student-level profile labels were descriptive summaries of all 12 conversations. A student was called probe-enriched when at least two-thirds of their classifiable conversations were probe-led and hypothesis-enriched when at least two-thirds were hypothesis-led. Students who met neither threshold were labelled flexible. Balanced conversations were included in the denominator used to calculate these shares but did not contribute to either pole. These groups were not interpreted as fixed psychological archetypes.

### Diagnostic agency and evidence use

Diagnostic agency was the proportion of diagnostic turns coded as independent rather than prompted or supplied. Evaluation depth was the proportion of diagnostic turns coded `EVALUATE`. Mechanism, reasoning-issue and misattribution proportions were calculated separately for diagnostic turns and for substantive turns overall. Because the number of proposals affects the number of opportunities to make an incorrect proposal, reasoning-issue proportions were interpreted together with their denominators and raw counts.

### Causal closure

The conversation-level `causal_closure` judgment distinguished absence of closure, diagnosis only, a partial mechanism and an integrated mechanism. For conversations with an identified closure, the last student-turn identifier cited by the model as evidence for causal closure was used as the operational endpoint. We counted diagnostic moves and proposal episodes up to this endpoint. These measures describe the length of the observed search before closure; they do not directly measure speed, correctness, learning or reasoning quality.


## Troubleshooting moves to closure

We compared the number of _Probe_ and _Propose_ moves before causal closure between probe-led and hypothesis-led conversations. Balanced conversations and conversations without an identifiable closure point were excluded, leaving 399 conversations from 37 students (175 probe-led and 224 hypothesis-led). We used a Poisson generalized estimating equation with a log link, scenario as a categorical covariate, and an exchangeable correlation structure to account for repeated conversations from the same student. Robust standard errors were used, and the probe-led versus hypothesis-led coefficient was evaluated with a two-sided Wald test. No multiple-comparison correction was applied because the analysis involved one specified contrast. 
## Conversation timing and response-length measures

Conversation duration based simply on the first and last timestamp could be inflated when a browser tab remained open or a student stopped and resumed later. We therefore calculated an estimated active duration. Messages were ordered chronologically, and a gap longer than 30 minutes started a new active block. Active duration was the sum of message-to-message gaps of 30 minutes or less. Fifteen- and 60-minute thresholds were used in sensitivity analyses. A conversation was classified as resumed when it contained at least one gap longer than 30 minutes.

Clock time was based on the first retained message in each conversation after conversion to Europe/Amsterdam local time. Hourly and weekday plots were descriptive. For sparse comparisons, clock time was grouped into night (00:00–05:59), morning (06:00–11:59), afternoon (12:00–17:59) and evening (18:00–23:59). A separate response-length analysis contrasted conversations started shortly before the practical [CONFIRM: 09:00–10:59] and late at night [INSERT AND CONFIRM WINDOW] with other start times.

Words were counted in each substantive student turn [INSERT EXACT TOKENISATION RULE FROM THE RESPONSE-LENGTH ANALYSIS]. A short response was defined as five words or fewer. Thresholds of three and eight words were examined as sensitivity analyses. Response length was treated as an interaction characteristic rather than a direct measure of seriousness or learning.

## Targeted audits of transcript content

### Attempts to circumvent the activity

We conducted a targeted audit for overt attempts to circumvent the intended troubleshooting activity. Candidate turns were identified using searches for direct answer requests, requests for hints, attempts to override the chatbot's instructions, references to grading or assessment, and requests unrelated to the scenario. Every candidate was reviewed in its surrounding conversation. We distinguished prompt-bypass instructions, forced-answer requests, grading manipulation, off-task repurposing and ordinary requests for a hint. A hint request was not classified as gaming when the student continued to engage with the troubleshooting problem. [INSERT SEARCH TERMS, REVIEWER NUMBER AND DISAGREEMENT PROCEDURE SO THAT THIS AUDIT CAN BE REPEATED EXACTLY.]

### Chatbot guidance and hints

Chatbot replies were examined to determine when the chatbot narrowed the search, provided a targeted hint or disclosed the expected diagnosis. The unit was the chatbot response following an eligible student input; the opening scenario message was not included as a response to student reasoning. Conversations were also classified according to whether they contained at least one such event. [INSERT THE FINAL HINT CODEBOOK, ELIGIBILITY RULE AND REVIEW PROCEDURE.] These measures describe realised chatbot behaviour. They do not estimate a causal effect of hints because the chatbot adapted its response to the preceding student input.

### Chatbot scientific errors

Potential chatbot errors were reviewed in the context of the complete scenario. We distinguished a clear scientific error made by the chatbot from a misleading affirmation, in which the chatbot endorsed or strengthened an incorrect student claim. Repetition, excessive guidance and premature disclosure were recorded as instructional-design problems but were not counted as scientific errors unless the response also contained incorrect scientific content. Multiple consecutive messages concerning the same underlying problem were grouped as one error episode. [INSERT THE FINAL AUDIT SAMPLE, NUMBER OF REVIEWERS AND CONSENSUS PROCEDURE.] Results are reported both for clear scientific-error episodes alone and for the broader count that also includes misleading affirmations.

## Statistical analysis

All analyses were exploratory and all tests were two-sided. Effect estimates and 95% confidence intervals were considered alongside *p* values. A threshold of 0.05 was used where statistical significance was reported. Holm's method controlled family-wise error within each stated family of related tests. No missing questionnaire values were imputed. Analyses were performed in Python 3.11.9 using pandas 2.1.1, NumPy 1.26.4, SciPy 1.15.1, statsmodels 0.14.5, matplotlib 3.8.0 and seaborn 0.13.0.

### Questionnaire analyses

Questionnaire items were summarised using frequencies, response proportions, medians and interquartile ranges. Means and nonparametric bootstrap 95% confidence intervals were also reported for familiarity and to retain the 1–5 ARCS metric. Item and subscale confidence intervals used 5,000 respondent-level bootstrap samples with fixed random seeds. Confidence intervals for Cronbach's alpha used 3,000 respondent-level bootstrap samples.

Positive-direction study-specific items were compared with the neutral midpoint of 3 using two-sided Wilcoxon signed-rank tests. Rank-biserial correlation was reported as the effect size. Holm correction was applied across the 12 study-specific item tests. Each ARCS domain mean was compared with the same midpoint using a two-sided Wilcoxon signed-rank test, with Holm correction across the four domain tests. These tests examined whether the observed ratings differed from the scale midpoint; they did not compare the four ARCS domains with each other and did not test whether the chatbot caused a change in motivation or learning.

Exploratory associations used Spearman rank correlations. Multiple testing was controlled separately for four prespecified families: background variables versus the 12 study-specific items and four ARCS domains (32 tests); study-specific items versus ARCS domains (48 tests); all unique pairs of study-specific items (66 tests); and all unique pairs of ARCS domains (six tests). These cross-sectional self-report associations were not interpreted causally.

### Experiment, scenario and profile comparisons

Repeated conversations were nested within students. Continuous conversation-level outcomes were therefore analysed using maximum-likelihood linear mixed-effects models with a student random intercept. Experiment and scenario were modelled separately because every scenario belonged to one experiment:

```text
outcome ~ experiment + (1 | student)
outcome ~ scenario + (1 | student)
```

Transformation was the reference experiment and scenario 1.1 was the reference scenario. The planned outcomes were diagnostic orientation, diagnostic agency, evaluation depth, the proportions of diagnostic reasoning issues and misattributions, mechanism use in `EXPLAIN`, log-transformed diagnostic moves to closure and log-transformed proposal episodes to closure. Closure counts were transformed as `log(1 + count)`.

For descriptive profile comparisons, the model was:

```text
outcome ~ student profile + scenario + (1 | student)
```

The flexible/mixed group was the reference. The profile effect on diagnostic orientation was definitional because profile membership was derived from orientation and was not interpreted as an independent finding. Associations with agency, closure and reasoning measures were exploratory.

For each outcome, an omnibus likelihood-ratio test compared the full factor model with the corresponding reduced model. Pairwise marginal contrasts were calculated from the fitted fixed effects. Omnibus *p* values were Holm-corrected across outcomes. Pairwise *p* values were corrected both within each outcome and across the complete family of displayed pairwise contrasts.

The count of substantive student turns per conversation was additionally analysed using a Poisson generalised estimating equation with an exchangeable working correlation for conversations from the same student. The model adjusted for student profile and scenario, and exponentiated coefficients were reported as incidence-rate ratios. This model supported the comparison of conversation length among the descriptive profile groups; it did not establish that one approach was more efficient or reasoned better.

### Longitudinal analyses

Population-average change over successive conversations was examined using maximum-likelihood random-slope models:

```text
outcome ~ standardised conversation order + scenario
        + (standardised conversation order | student)
```

The same eight outcomes used in the context models were examined, and population order *p* values were Holm-corrected across outcomes. For transparent student-level plots, each outcome was adjusted by subtracting its scenario mean and restoring the grand mean. A separate linear slope over conversation order was then fitted for each student with at least three observations. Individual *p* values were Holm-corrected within each outcome and across the complete student-by-outcome family.

Scenario and conversation order were strongly coupled because the course followed a largely fixed schedule. Order coefficients were therefore interpreted as descriptive trajectories rather than causal effects of accumulating chatbot experience.

### Timing and duration analyses

Duration distributions were right-skewed and were described using means, medians, interquartile ranges and boxplots. For experiment comparisons, active duration was averaged within each student and experimental domain. A Friedman test compared the four repeated conditions, followed by paired Wilcoxon signed-rank tests with Holm correction. For profile comparisons, each student contributed one mean active duration. The three independent profile groups were compared using a Kruskal–Wallis test followed by pairwise Mann–Whitney tests with Holm correction. Spearman correlation described the association between active duration and the number of student turns.

Hourly and calendar distributions were primarily descriptive. An exploratory chi-square test compared the distribution of conversation starts across the four six-hour periods among profile groups. This test did not account for repeated conversations or course timetable constraints and was interpreted cautiously.

### Response-length analyses

Generalised estimating equations with an exchangeable within-student correlation were used for count and binary response-length outcomes. Linear models with student-clustered standard errors were used for log-transformed word counts. Models considered troubleshooting profile, time of day, conversation order, primary move, chatbot support and scenario. Binary models examined short responses, mechanism use and reasoning issues. Related pairwise contrasts were Holm-corrected. Persistence in response style was examined by correlating each student's adjusted mean response length in their first six and later six conversations using Spearman's rank correlation. Results from the three-, five- and eight-word short-response definitions were compared as sensitivity analyses.

These analyses tested associations with observed response form. They did not establish whether a concise message represented low effort, disengagement or poorer reasoning.

### Analysis of explanation scaffolding

For conversations in which the model identified a closure `EXPLAIN` turn, chatbot support was compared among student profiles. Because independently produced closure explanations were uncommon, support was dichotomised as supplied versus not supplied (prompted or independent). A student-clustered binomial model adjusted for scenario:

```text
supplied closure explanation ~ student profile + scenario
```

An exploratory second model considered whether causal closure was integrated within the same support condition:

```text
integrated closure ~ student profile × supplied support + scenario
```

Predicted probabilities were standardised over the observed scenario distribution. Pairwise contrasts were Holm-corrected within each planned family. Cluster-robust sandwich standard errors used students as clusters with a small-sample correction. Because chatbot support was adaptive rather than randomised, these results describe differential realised scaffolding and not an effect of scaffolding on student reasoning.

## Reproducibility and data handling

All deterministic analyses began from immutable raw files and wrote derived data to separate analysis directories. The processing scripts retained a manifest of included and excluded sessions, versioned model requests and outputs, and turn- and conversation-level analysis tables. Each LLM result was tied to hashes of the transcript, prompt, schema and scenario reference to prevent reuse under an incompatible coding configuration.

Deidentified analysis code, the codebook, prompt, JSON schema, scenario references, derived tables and executed notebooks will be made available at [INSERT REPOSITORY OR DATA-AVAILABILITY LOCATION]. Raw conversations and interview transcripts contain potentially identifiable educational data and will be shared only in accordance with the consent procedure, institutional requirements and the final data-availability statement.

## Supplementary Appendix 1: Complete end-of-course questionnaire

### Instructions and response coding

Question numbering below is added for reporting. REDCap variable names are shown in parentheses. Blank responses were treated as missing rather than as zero.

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

**[PLACEHOLDER INTERVIEW GUIDE — INSERT THE COMPLETE GUIDE HERE]**

## Supplementary Appendix 3: LLM coding materials

The following items should accompany the supplement as plain-text or machine-readable files:

1. operational conversation codebook, version 1.1.0;
2. complete LLM instruction prompt, version 1.1.0;
3. strict JSON output schema, version 1.1.0;
4. curated scenario reference, version 1.1.0;
5. deterministic pilot-selection and corpus-preparation scripts;
6. turn-level and conversation-level analysis data with direct identifiers removed; and
7. executed analysis notebooks and software-version records.
