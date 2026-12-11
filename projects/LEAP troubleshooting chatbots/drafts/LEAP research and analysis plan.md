---
type: draft
date: ""
date_estimated: false
language: en
project: "[[LEAP troubleshooting chatbots]]"
status: draft
summary: "Analysis plan: troubleshooting moves, research questions, coding framework."
raw: "[[raw/my-archive/Research/LEAP/research_analysis_plan-2]]"
created: 2026-12-11
updated: 2026-12-11
---
# LEAP research and analysis plan

# Research and Analysis Plan: Student Troubleshooting Strategies in AI-Mediated Laboratory Exercises

**Status:** Working plan  
**Analysis model:** GPT-5.6 Terra (`gpt-5.6-terra`)  
**Reasoning effort:** `xhigh`  
**Primary unit of analysis:** student turn  
**Primary object of interpretation:** conversation-level troubleshooting approach

---

## 1. Research overview

This project studies how students troubleshoot failed or unexpected laboratory experiments while interacting with an AI chatbot. In each conversation, the chatbot acts as a laboratory technician who has performed an experiment and obtained an unexpected result. The student must diagnose what went wrong by asking questions, proposing causes, using experimental evidence, and explaining the final diagnosis.

The dataset contains conversations from approximately 30 students across four laboratory domains, with three scenarios per domain:

1. Transformation
2. PCR
3. Western Blot
4. Microscopy / fluorescence

Each student can therefore contribute multiple conversations across different experiments and scenarios. This repeated-measures structure makes it possible to study not only which troubleshooting behaviours occur, but also whether a student's overall troubleshooting approach is stable across contexts and whether it changes with experience.

The central aim is not to create a large inventory of fine-grained behaviours. Instead, the analysis will use a small set of foundational troubleshooting moves and reconstruct the overall approach of each conversation from their frequency, order, transitions, and degree of chatbot support.

The main conceptual question is:

> **Are students' troubleshooting approaches primarily stable characteristics of individual students, responses to the experimental context, or behaviours that change with experience?**

---

## 2. Data structure

The project starts from a fresh folder containing only the conversation CSV files and the analysis code written for this project.

Expected input structure:

```text
chatlogs_by_bot/
├── 1.1 Transformation Scenario - Andrew/
│   ├── 1e2c5543.csv
│   ├── 4a9f9668.csv
│   └── ...
├── 1.2 Transformation Scenario - Andrew/
│   └── ...
├── 1.3 Transformation Scenario - Andrew/
│   └── ...
├── 2.1 PCR Scenario - Kim/
│   └── ...
├── 2.2 PCR Scenario - Kim/
│   └── ...
├── 2.3 PCR Scenario - Kim/
│   ├── 1e2c5543.csv
│   ├── 4a9f9668.csv
│   └── ...
├── 3.1 Western Blot Scenario - Sam/
│   └── ...
├── 3.2 Western Blot Scenario - Sam/
│   └── ...
├── 3.3 Western Blot Scenario - Sam/
│   └── ...
├── 4.1 Microscopy Fluorescence Scenario - Marley/
│   └── ...
├── 4.2 Microscopy Fluorescence Scenario - Marley/
│   └── ...
└── 4.3 Microscopy Fluorescence Scenario - Marley/
    └── ...
```

Each CSV represents one conversation/session and should contain, at minimum, the ordered messages and their roles (`user` or `assistant`). If available, identifiers such as `session_id`, `user_id`, `chatbot_name`, and timestamps should be retained locally for joining and ordering, but only information needed for interpretation should be sent to the LLM.

The folder name is the canonical source for:

- experiment;
- scenario number;
- chatbot identity.

The filename is treated as the student identifier unless a more complete `user_id` is present in the CSV.

---

## 3. Research questions

### RQ1 — Conversation-level troubleshooting approach

**What core troubleshooting approach characterizes each conversation?**

The goal is to describe how a student moves through the problem rather than simply report the most frequent turn label.

### RQ2 — Student consistency

**To what extent is a student's troubleshooting approach consistent across different conversations and experimental contexts?**

If conversations from the same student are more similar to one another than to conversations from other students, this would suggest a stable individual troubleshooting tendency.

### RQ3 — Experiment and scenario dependence

**To what extent do experiment type and scenario shape the troubleshooting approach used by students?**

This is important because some laboratory problems may naturally invite more probing, hypothesis generation, or evidence-based evaluation than others.

### RQ4 — Change over time

**Does a student's troubleshooting approach change across successive conversations?**

The analysis should test whether students become more targeted, more evaluative, more mechanistic, or more independent of chatbot guidance over conversation order.

### RQ5 — Reasoning quality and independence

**Are particular troubleshooting approaches associated with stronger mechanistic reasoning, fewer reasoning problems, and greater independence from chatbot guidance?**

This is a secondary question and should not replace the main focus on overall troubleshooting approach.

---

## 4. Coding framework

### 4.1 Principle

Each substantive student turn receives **one primary troubleshooting move**. The primary code answers:

> **What is the student mainly doing in this turn as part of troubleshooting?**

Additional variables describe reasoning quality and chatbot support, but they are not treated as separate strategies.

### 4.2 Primary troubleshooting moves

| Code | Definition | Core function |
|---|---|---|
| `PROBE` | The student seeks or checks information relevant to the problem. This includes neutral information seeking and tentative causal questions when the main function is to check whether a possible cause applies. | Gather/check evidence |
| `PROPOSE` | The student puts forward a possible causal explanation for the observed failure or unexpected result. | Generate a candidate cause |
| `EVALUATE` | The student explicitly uses evidence, controls, expected outcomes, comparisons, contradictions, or prior information to support, reject, compare, or revise explanations. | Discriminate among explanations |
| `EXPLAIN` | The student articulates why an identified cause produces the observed result. | State the cause-to-outcome mechanism |
| `NO_MOVE` | The turn makes no substantive troubleshooting move, for example a bare acknowledgment, administrative instruction, factual answer elicited by the chatbot, or repetition with no added reasoning. | Exclude from strategy sequence |

### 4.3 Important boundary: `PROBE` versus `PROPOSE`

The distinction is functional, not grammatical.

Examples:

- `"Did you work sterile?"` -> `PROBE`
- `"Could contamination have happened?"` -> usually `PROBE` if the student is asking the chatbot to check the possibility
- `"There may have been contamination."` -> `PROPOSE`
- `"The ampicillin may have degraded and lost activity."` -> `PROPOSE`

A question can therefore contain a hypothesis and still be coded as `PROBE` when its purpose is to obtain evidence about that possibility.

### 4.4 Important boundary: `PROPOSE` versus `EVALUATE`

A student who merely states a possible cause is `PROPOSE`.

`EVALUATE` requires the student to use evidence or a prediction to judge one or more possibilities.

Examples:

- `"Maybe the voltage was too high."` -> `PROPOSE`
- `"If the voltage were too high, I would expect all bands to have run off the gel, but they are still visible."` -> `EVALUATE`

### 4.5 Secondary variables

#### `mechanism_present`

Boolean:

- `true`: the student explicitly states a causal/mechanistic relationship;
- `false`: no causal mechanism is articulated.

This allows a turn to be `PROPOSE` regardless of whether the proposal is shallow or mechanistically elaborated.

#### `reasoning_issue`

Allowed values:

- `none`
- `misconception`
- `misattribution`

Definitions:

- `misconception`: the student states an incorrect domain fact, property, direction, or relationship;
- `misattribution`: the mechanism is broadly plausible but is applied to the wrong variable, reagent, component, or protocol step.

#### `chatbot_support`

Allowed values:

- `independent`
- `prompted`
- `supplied`

Definitions:

- `independent`: the student introduces the move or specific causal idea without the chatbot steering toward that same answer;
- `prompted`: the chatbot narrows the search space or gives a relevant clue, but the student still generates the specific cause, evaluation, or explanation;
- `supplied`: the chatbot has already stated the specific cause or reasoning and the student subsequently adopts, repeats, or minimally reformulates it.

Assistant turns are never coded as student behaviour, but they must be included in the LLM input because they are necessary for judging `chatbot_support`.

### 4.6 Coding unit

The coding unit is one complete student message.

Do not split a student message into synthetic sentence-level turns.

If a turn contains more than one function, assign the **primary move** that best represents what the turn contributes to the troubleshooting process. The pilot phase should be used to define tie-break rules for recurring mixed cases.

---

## 5. Conversation-level strategy

The analysis should not ask the LLM to assign a vague overall strategy label. Conversation strategy will be reconstructed deterministically from the sequence of coded student turns.

### 5.1 Basic features

For each conversation derive:

- number of substantive troubleshooting turns;
- count and proportion of `PROBE`;
- count and proportion of `PROPOSE`;
- count and proportion of `EVALUATE`;
- count and proportion of `EXPLAIN`;
- normalized position of the first `PROPOSE`;
- normalized position of the first `EVALUATE`;
- whether an `EXPLAIN` move is reached;
- proportion of turns with `mechanism_present = true`;
- proportion of moves that are independent, prompted, or supplied;
- whether the final diagnosis was reached before or after the chatbot supplied the specific cause.

### 5.2 Transition features

Derive transition counts and rates between consecutive substantive moves, including:

- `PROBE -> PROBE`
- `PROBE -> PROPOSE`
- `PROPOSE -> PROBE`
- `PROPOSE -> PROPOSE`
- `PROPOSE -> EVALUATE`
- `EVALUATE -> PROPOSE`
- `EVALUATE -> EXPLAIN`
- `PROPOSE -> EXPLAIN`

Particularly informative candidate measures are:

- proportion of proposals followed by evaluation;
- proportion of proposals followed by another proposal;
- proportion of probes that occur after a proposal;
- amount of cycling between proposing and evaluating;
- length of the sequence before the first supported diagnosis.

### 5.3 Candidate strategy dimensions

Conversation-level troubleshooting should initially be represented using continuous or ordinal dimensions rather than fixed student "types".

#### Search orientation

**Probe-led <-> hypothesis-led**

Possible indicators:

- `PROBE` share versus `PROPOSE` share;
- position of first `PROPOSE`;
- number of probes before first proposal.

#### Evaluation orientation

**Generative <-> discriminative/evaluative**

Possible indicators:

- `EVALUATE` share;
- `PROPOSE -> EVALUATE` transition rate;
- explicit rejection/revision of hypotheses.

#### Independence

**Chatbot-led <-> student-led**

Possible indicators:

- share of independent versus prompted/supplied moves;
- source of the final correct diagnosis;
- amount of chatbot steering before the correct proposal.

#### Causal depth

**Descriptive <-> mechanistic**

Possible indicators:

- proportion of substantive turns with `mechanism_present = true`;
- whether a final `EXPLAIN` move is reached.

Discrete strategy types should only be introduced later if the observed profiles form stable and interpretable clusters.

---

## 6. Project folder structure

Recommended fresh project structure:

```text
project_root/
├── chatlogs_by_bot/
│   └── <scenario folders>/
│       └── <student>.csv
├── codebook.md
├── llm_prompt.md
├── llm_schema.json
├── prepare_corpus.py
├── sample_pilot.py
├── code_conversations.py
├── validate_coding.py
├── aggregate_codes.py
├── derive_strategy_features.py
├── analyze_research_questions.py
├── plot_results.py
├── run_analysis.py
├── requirements.txt
└── analysis/
    ├── manifests/
    │   ├── conversation_manifest.csv
    │   └── pilot_manifest.csv
    ├── human_coding/
    │   └── pilot_codes.csv
    ├── llm_raw/
    │   └── <session_id>.json
    ├── llm_batches/
    │   ├── batch_input.jsonl
    │   ├── batch_metadata.json
    │   └── batch_output.jsonl
    ├── turn_codes.csv
    ├── conversation_features.csv
    ├── student_profiles.csv
    ├── validation_results.csv
    ├── model_results/
    │   ├── student_consistency.csv
    │   ├── experiment_effects.csv
    │   └── longitudinal_effects.csv
    ├── usage/
    │   └── llm_usage.csv
    └── figures/
```

---

## 7. Analysis files to write

### `codebook.md`

Canonical human-readable coding definitions.

Contains:

- the five primary move values;
- secondary variable definitions;
- inclusion/exclusion rules;
- tie-break rules;
- a small number of carefully selected examples;
- decisions made during pilot coding.

The codebook should remain concise. Every added rule should solve a recurring ambiguity rather than document every possible case.

### `llm_prompt.md`

Compact operational prompt for GPT-5.6 Terra.

Contains only:

- role/task;
- coding unit;
- concise definitions;
- essential tie-break rules;
- instruction to use assistant turns only as context;
- output requirements.

Avoid long theoretical background and duplicated examples.

### `llm_schema.json`

Strict Structured Outputs schema.

Suggested production output per student turn:

```json
{
  "turn_id": "U3",
  "primary_move": "PROPOSE",
  "mechanism_present": true,
  "reasoning_issue": "none",
  "chatbot_support": "prompted",
  "confidence": "high"
}
```

At conversation level, include only semantic judgments that cannot be reliably derived in Python, for example:

```json
{
  "diagnosis_origin": "student_before_bot"
}
```

Possible values:

- `student_before_bot`
- `bot_before_student`
- `not_reached`
- `unclear`

Do not make the model repeat the full message text in its output.

### `prepare_corpus.py`

Responsibilities:

1. recursively discover all `.csv` files under `chatlogs_by_bot/`;
2. infer scenario metadata from folder names;
3. read and validate message order;
4. identify student/session IDs;
5. construct a conversation manifest;
6. assign conversation order per student using timestamps where available;
7. prepare compact transcripts for LLM input;
8. remove clearly irrelevant platform/export feedback where deterministic removal is safe.

Output:

```text
analysis/manifests/conversation_manifest.csv
```

The manifest should include at least:

- `session_id`
- `student_id`
- `experiment`
- `scenario_id`
- `chatbot_name`
- `source_path`
- `start_time`
- `conversation_order`

### `sample_pilot.py`

Select a reproducible, stratified pilot of approximately 15-20 conversations.

Sampling should cover:

- all four experiments;
- all 12 scenarios if feasible;
- different students;
- early and late conversations;
- short and long conversations.

Use a fixed random seed and write:

```text
analysis/manifests/pilot_manifest.csv
```

### `code_conversations.py`

Runs the LLM-assisted coding.

Required configuration:

```text
model = gpt-5.6-terra
reasoning.effort = xhigh
```

Responsibilities:

- use the OpenAI Responses API;
- send one independent conversation per request;
- use Structured Outputs;
- use the frozen prompt and schema;
- cache completed results by `session_id`;
- support synchronous pilot mode;
- support Batch API production mode;
- save token-usage metadata;
- retry only failed or invalid requests.

Suggested interface:

```bash
python code_conversations.py \
  --manifest analysis/manifests/pilot_manifest.csv \
  --mode direct \
  --include-rationale
```

Production:

```bash
python code_conversations.py \
  --manifest analysis/manifests/conversation_manifest.csv \
  --mode batch
```

The model and reasoning effort should live in a configuration block or CLI defaults so the exact configuration is written to every result.

### `validate_coding.py`

Compares human pilot coding with LLM coding.

Evaluate:

- primary move agreement;
- `PROBE` versus `PROPOSE`;
- `PROPOSE` versus `EVALUATE`;
- `mechanism_present`;
- `reasoning_issue`;
- `chatbot_support`;
- `NO_MOVE`.

Useful outputs:

- raw agreement;
- Cohen's kappa for primary move;
- per-class precision, recall, and F1;
- confusion matrices;
- list of disagreement cases for manual inspection.

The coding framework and prompt should be frozen only after these disagreements have been reviewed.

### `aggregate_codes.py`

Responsibilities:

- load all raw LLM JSON results;
- validate schema and completeness;
- join model output to local transcript text;
- detect missing/duplicate turn IDs;
- create one tidy row per student turn.

Output:

```text
analysis/turn_codes.csv
```

### `derive_strategy_features.py`

Derive all deterministic conversation-level and student-level features.

Responsibilities:

- move counts and proportions;
- first-occurrence positions;
- transition matrices;
- mechanism and chatbot-support metrics;
- strategy dimensions;
- per-student summaries.

Outputs:

```text
analysis/conversation_features.csv
analysis/student_profiles.csv
```

All formulas for composite strategy dimensions must be explicit in code and documented.

### `analyze_research_questions.py`

Runs the descriptive and inferential analyses for RQ1-RQ5.

At minimum:

#### RQ1 — Describe the strategy space

- distributions of core moves;
- transition patterns;
- distributions of strategy dimensions;
- conversation-level profiles.

#### RQ2 — Student consistency

Compare within-student versus between-student variation.

Candidate methods:

- intraclass correlation coefficients;
- variance decomposition;
- mixed-effects models with student random intercepts;
- within-student profile similarity.

#### RQ3 — Experiment/scenario effects

Conceptual model:

```text
strategy_feature ~ experiment + scenario + (1 | student)
```

Depending on sample size and balance, scenario may be modeled as nested within experiment or represented using fixed effects.

#### RQ4 — Change over time

Conceptual model:

```text
strategy_feature ~ conversation_order + experiment + scenario + (1 | student)
```

If the data support the complexity:

```text
strategy_feature ~ conversation_order + experiment + scenario
                 + (conversation_order | student)
```

Candidate outcomes include:

- position of first proposal;
- probe share;
- evaluation share;
- `PROPOSE -> EVALUATE` transitions;
- mechanism use;
- independence from chatbot support.

Conversation-order effects should never be interpreted without accounting for experiment/scenario.

#### RQ5 — Quality and independence

Explore associations between strategy dimensions and:

- diagnosis origin;
- mechanistic explanation;
- reasoning issues;
- completion or success indicators if available.

Treat these as associations unless the design supports stronger causal claims.

### `plot_results.py`

Generate figures for exploration and reporting.

Candidate figures:

- move proportions by experiment;
- transition heatmaps;
- strategy-dimension scatterplots;
- student profile plots;
- within-student trajectories over conversation order;
- experiment-adjusted longitudinal plots;
- chatbot-support distributions.

### `run_analysis.py`

Optional orchestration script for deterministic steps.

It may run:

1. corpus preparation;
2. aggregation of already completed LLM outputs;
3. feature derivation;
4. statistical analyses;
5. plotting.

It should **not** silently trigger paid LLM coding. LLM calls should require an explicit command/flag.

---

## 8. Human + LLM workflow

### Phase 1 — Prepare the corpus

Run:

```bash
python prepare_corpus.py
python sample_pilot.py
```

Inspect the manifest before any LLM coding.

### Phase 2 — Human-code the pilot

Code the stratified pilot manually using `codebook.md`.

Store human labels in:

```text
analysis/human_coding/pilot_codes.csv
```

The pilot is used both to test the conceptual framework and to provide a reference for LLM validation.

### Phase 3 — Run GPT-5.6 Terra on the pilot

Use:

```text
model: gpt-5.6-terra
reasoning.effort: xhigh
```

During pilot/debugging, allow a short rationale for each coded turn. Rationales are for error analysis only.

Run:

```bash
python code_conversations.py \
  --manifest analysis/manifests/pilot_manifest.csv \
  --mode direct \
  --include-rationale
```

### Phase 4 — Validate and revise

Run:

```bash
python validate_coding.py
```

Inspect recurring disagreements.

Revise the codebook or prompt only when the disagreement reflects a systematic ambiguity. Do not add a new code merely because one unusual turn does not fit perfectly.

Repeat the pilot only as needed, then freeze:

- codebook version;
- prompt version;
- schema version;
- model configuration.

### Phase 5 — Full-corpus coding

After freezing the framework, submit the complete corpus with the Batch API:

```bash
python code_conversations.py \
  --manifest analysis/manifests/conversation_manifest.csv \
  --mode batch
```

Every request should use the same:

```text
model = gpt-5.6-terra
reasoning.effort = xhigh
```

### Phase 6 — Aggregate and derive features

Run:

```bash
python aggregate_codes.py
python derive_strategy_features.py
```

### Phase 7 — Analyze the research questions

Run:

```bash
python analyze_research_questions.py
python plot_results.py
```

---

## 9. Token-efficient use of GPT-5.6 Terra at `xhigh`

`xhigh` reasoning is intentionally quality-focused and can consume more reasoning tokens than lower effort levels. Since `xhigh` is fixed for this project, token efficiency should come from reducing unnecessary input and output rather than lowering reasoning effort.

### 9.1 Send only information required for coding

The LLM input should include:

- compact coding instructions;
- the output schema;
- scenario identifier;
- ordered user/assistant messages.

Do not send:

- timestamps;
- UUIDs on every line;
- research-consent fields;
- analysis metadata;
- duplicated scenario names;
- precomputed metrics;
- final chatbot feedback;
- explanatory material that does not affect coding.

### 9.2 Compact transcript representation

Convert each conversation to something like:

```text
SCENARIO: 1.1 Transformation

A1: I checked the plates...
U1: There might have been contamination. Did you work sterile?
A2: ...
U2: ...
```

Use stable `U1`, `U2`, ... identifiers so the LLM can return only IDs and labels.

### 9.3 Minimize output

Production output should contain enums, booleans, IDs, and confidence only.

Do not request:

- copied student text;
- per-turn explanations;
- prose conversation summaries;
- frequency counts;
- strategy scores.

All of those either already exist locally or can be calculated in Python.

### 9.4 Use Structured Outputs

Use a strict JSON schema through the Responses API so that malformed outputs do not require conversational repair prompts.

### 9.5 Keep the static prompt prefix identical

Put stable instructions and schema content before the variable transcript.

Use a consistent `prompt_cache_key` for requests that share the same prompt version. For GPT-5.6, prompt caching can reuse exact stable prefixes when configured appropriately. If the reusable prefix is long enough, place an explicit cache breakpoint after the shared instructions/schema and before the conversation-specific transcript.

Record cache usage rather than assuming the cache is working.

### 9.6 Use Batch API for the full corpus

Use direct Responses API calls for the small pilot because results need immediate inspection.

Use Batch for the frozen full-corpus run. The Batch API is suited to independent conversation-coding requests and reduces processing cost relative to synchronous requests.

### 9.7 Cache results locally

Store one raw result per `session_id`.

Before sending a request, check whether a result already exists with the same:

- model;
- reasoning effort;
- prompt version;
- schema version.

If all match, skip the request.

Never overwrite an old coding run when prompt/schema logic changes. Use versioned output directories or metadata.

### 9.8 Keep the LLM semantic and Python deterministic

Use GPT-5.6 Terra only for judgments that require interpretation:

- primary move;
- mechanism presence;
- reasoning issue;
- chatbot support;
- diagnosis origin.

Use Python for:

- file discovery;
- message filtering;
- counts;
- proportions;
- transitions;
- strategy dimensions;
- conversation order;
- statistical modeling;
- plots.

### 9.9 Log token usage

For each request save:

- input tokens;
- cached input tokens;
- cache-write tokens when reported;
- output tokens;
- reasoning tokens when reported;
- model returned by the API;
- reasoning effort;
- prompt version;
- schema version;
- request ID / batch custom ID.

Aggregate these in:

```text
analysis/usage/llm_usage.csv
```

This makes the total coding cost and token efficiency auditable.

---

## 10. LLM production output

A compact production response should resemble:

```json
{
  "session_id": "494258e0-8875-4904-8988-723657bdee6e",
  "turns": [
    {
      "turn_id": "U1",
      "primary_move": "PROBE",
      "mechanism_present": false,
      "reasoning_issue": "none",
      "chatbot_support": "independent",
      "confidence": "high"
    },
    {
      "turn_id": "U2",
      "primary_move": "PROPOSE",
      "mechanism_present": true,
      "reasoning_issue": "none",
      "chatbot_support": "prompted",
      "confidence": "high"
    }
  ],
  "diagnosis_origin": "student_before_bot"
}
```

The exact student text is joined back to the output later using `turn_id`.

---

## 11. Validation and robustness

### Human-LLM agreement

Maintain a human-coded reference set spanning all experimental domains and important boundary cases.

Validation should focus especially on:

1. `PROBE` versus `PROPOSE`;
2. `PROPOSE` versus `EVALUATE`;
3. `independent` versus `prompted`;
4. `prompted` versus `supplied`;
5. `NO_MOVE`.

### Stability check

Re-code a small subset with the frozen model/prompt/schema to estimate model stability.

Do not use repeated LLM voting as a substitute for human validation.

### Sensitivity of conversation-level dimensions

If a dimension uses a composite formula or threshold, report the formula explicitly and test whether findings are robust to reasonable alternatives.

Avoid defining labels such as "hypothesis-led" from an arbitrary cutoff without sensitivity analysis.

### Scenario confounding

Always separate:

- student-level differences;
- experiment/scenario effects;
- changes over conversation order.

A pattern should not be described as a stable student strategy if it is primarily explained by the scenarios that student happened to encounter.

---

## 12. Interpretation principles

1. **The turn labels are building blocks, not the final result.**
2. **Strategy is a sequence/profile, not merely the most frequent code.**
3. **A correct diagnosis is not automatically independent troubleshooting.**
4. **Reasoning quality is separate from the function of a troubleshooting move.**
5. **Do not assume discrete student types exist.**
6. **Do not interpret conversation-order effects without controlling for experiment/scenario.**
7. **Prefer transparent deterministic feature definitions over LLM-generated conversation summaries.**
8. **Keep the coding vocabulary small unless pilot data demonstrate a recurring, analytically important gap.**

---

## 13. Expected final outputs

### Turn level

A tidy table describing:

- what troubleshooting move the student made;
- whether a mechanism was expressed;
- whether a reasoning issue occurred;
- how much chatbot support preceded the move.

### Conversation level

A strategy profile describing:

- search orientation;
- evaluation orientation;
- independence;
- causal depth;
- transition structure.

### Student level

A profile describing:

- within-student consistency;
- experiment-dependent variation;
- change over successive conversations.

### Dataset level

An analysis that can answer:

> **Are troubleshooting approaches mainly characteristics of students, characteristics of experimental tasks, or behaviours that develop over time?**

---

## 14. Immediate implementation order

1. Create the fresh project folder and copy `chatlogs_by_bot/` into it.
2. Write and pilot `codebook.md`.
3. Write `prepare_corpus.py` and generate the conversation manifest.
4. Write `sample_pilot.py` and select 15-20 representative conversations.
5. Human-code the pilot.
6. Write `llm_prompt.md` and `llm_schema.json`.
7. Write `code_conversations.py` using GPT-5.6 Terra with `xhigh` reasoning.
8. Run and validate the pilot.
9. Freeze codebook, prompt, schema, and model configuration.
10. Run the full corpus using Batch.
11. Aggregate turn coding.
12. Derive conversation strategy features.
13. Analyze student consistency, experiment/scenario effects, and change over time.
14. Generate figures and interpret the strategy dimensions.

---

## 15. OpenAI API configuration notes

For this project the intended model configuration is:

```text
model: gpt-5.6-terra
reasoning.effort: xhigh
API: Responses API
output: Structured Outputs / strict JSON schema
production execution: Batch API
```

Official documentation checked on 2026-08-19:

- GPT-5.6 Terra model:
  https://developers.openai.com/api/docs/models/gpt-5.6-terra
- GPT-5.6 model guidance:
  https://developers.openai.com/api/docs/guides/latest-model
- Structured Outputs:
  https://developers.openai.com/api/docs/guides/structured-outputs
- Prompt caching:
  https://developers.openai.com/api/docs/guides/prompt-caching
- Batch API:
  https://developers.openai.com/api/docs/guides/batch

API behaviour, pricing, and model aliases should be rechecked immediately before the full production run.


---
Wiki summary: [[Kai - LEAP troubleshooting chatbots (draft article)]]
