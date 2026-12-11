---
type: draft
date: ""
date_estimated: false
language: en
project: "[[LEAP troubleshooting chatbots]]"
status: draft
summary: "Inventory of data locations, processed results and open inconsistencies before submission."
raw: "[[raw/my-archive/Research/LEAP/Data inventory and processed results for the LEAP chatbot paper]]"
created: 2026-12-11
updated: 2026-12-11
---
# LEAP data inventory

This document identifies the raw sources, analysis-ready datasets, statistical outputs and figures currently associated with the paper. It also records the main processed values used in the manuscript and flags results that do not yet have a complete, standalone audit trail.

The files remain in their existing locations; this document does not duplicate participant data. Many files contain persistent student or session identifiers, and some contain complete message text. They should therefore remain access-controlled until a separate deidentification and data-sharing review has been completed.

## Canonical locations

- [Conversation and questionnaire analysis repository](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis>)
- [Interview-data directory](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/Interviews>)
- [Current article draft](</Users/kaiyu/Documents/Codex/2026-08-20/while-checking-i-note-that-probe/elife_feature_article_eighth_draft.md>)
- [Current supplementary-methods draft](</Users/kaiyu/Documents/Codex/2026-08-20/while-checking-i-note-that-probe/supplementary_methods_draft.md>)

For the conversation analysis, the current production run is:

```text
run key:          prompt-1.1.0_schema-1.1.0_4fab4f9e0986e2e5
model:            gpt-5.6-terra
reasoning effort: xhigh
prompt version:   1.1.0
schema version:   1.1.0
runner version:   2.3.0
```

The authoritative run information is in [analysis_metadata.json](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/analysis_metadata.json>) and the [batch metadata](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/llm_batches/prompt-1.1.0_schema-1.1.0_4fab4f9e0986e2e5/20260820T095930-1787219970453550000/batch_batch_6a86d007860481909e624e106f8e1614_metadata.json>).

## Data flow

```text
Original chat exports
  -> scenario/session CSV files
  -> corpus manifest and transcript JSON
  -> versioned LLM coding responses
  -> turn_codes.csv
  -> conversation_features.csv
  -> student profiles, statistical tables and figures

Raw REDCap survey export
  -> anonymized scored respondent table
  -> item, ARCS-domain, reliability and association tables
  -> survey figures

Interview recordings/transcripts
  -> processed transcripts
  -> deductive coding workbook and analytic working document
  -> selected quotations and contextual interpretations in the paper
```

## Raw and source-form data

### Chat transcripts

| Source | Location | Contents and status |
|---|---|---|
| Original platform exports | [chatlogs_raw](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/chatlogs_raw>) | 37 CSV files, one export per consenting student. These are the closest available source files to the platform output. |
| Scenario/session files used by the analysis | [chatlogs_by_bot](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/chatlogs_by_bot>) | 444 immutable CSV files, one file per recorded session, arranged in 12 scenario folders. These files were generated from the 37 exports and are the direct input to the current corpus-preparation pipeline. |
| Complete source-file index | [conversation_manifest.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/manifests/conversation_manifest.csv>) | 444 rows. `source_path` points to every session CSV, so this manifest is the practical index of all transcript files. It records student, session, experiment, scenario, timestamps, turn counts, exclusion reason and coding eligibility. |
| Curated conversation exclusion | [corpus_exclusions.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/corpus_exclusions.csv>) | One row: a repeated completion of microscopy scenario 4.2 was excluded while the earlier attempt was retained. A second session was excluded automatically because it contained no student turn after removal of the start trigger; that exclusion is recorded in the manifest. |

The 444 source-form sessions comprised 111 recordings for Transformation, 111 for PCR, 111 for Western blot and 111 for fluorescence microscopy before exclusions. The eligible analytical corpus contains 442 conversations: 111 Transformation, 111 PCR, 111 Western blot and 109 fluorescence microscopy conversations.

### Questionnaire

| Source | Location | Contents and status |
|---|---|---|
| Raw REDCap export | [LEAP_student-survey_results.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/LEAP_student-survey_results.csv>) | 30 complete records and 32 columns. This file includes `record_id`, collection timestamp and `account`; it is identifiable and should not be used as the public-release file. |
| Administered items and response coding | [QuestionnaireLeap_questions_only.md](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/QuestionnaireLeap_questions_only.md>) | Questionnaire wording, response options and item coding. This is part of the survey's source documentation. |

### Interviews

| Source | Location | Contents and status |
|---|---|---|
| Audio recordings | [Audio files](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/Interviews/Audio files>) | Six WAV recordings are present for interviews 0012–0017. No WAV file for interview 0018 was found in this directory. |
| Machine-readable transcripts | [transcripts](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/Interviews/transcripts>) | Seven TXT transcripts, 0012–0018, plus processed DOCX copies. |
| Processed transcript set | [Interviews](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/Interviews>) | Seven `transcript_processed_*.docx` files, 0012–0018. A second set exists under `Interviews/transcripts/`. Some paired copies differ, so one canonical version of each transcript should be selected before archiving or quote verification. |
| Interview guide | [Interview guideline for individual interviews with students.docx](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/Interviews/Interview guideline for individual interviews with students.docx>) | Semi-structured interview guide. |

## Processed conversation data

### Corpus preparation and coding provenance

| Artifact | Rows/files | Purpose |
|---|---:|---|
| [conversation_manifest.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/manifests/conversation_manifest.csv>) | 444 rows | Complete corpus inventory, timestamps, source paths, eligibility and exclusion reasons. |
| [Prepared transcript JSON directory](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/manifests/transcripts>) | 444 JSON files | Normalized conversations supplied to the coding pipeline; structural start triggers are removed by a deterministic rule. |
| [pilot_manifest.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/manifests/pilot_manifest.csv>) | 18 rows | Reproducible stratified pilot sample used during code development. |
| [llm_prompt.md](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/llm_prompt.md>) | — | Exact current instruction prompt used for semantic coding. |
| [llm_schema.json](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/llm_schema.json>) | — | Structured-output schema used to validate coding responses. |
| [scenario_reference.json](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/scenario_reference.json>) | 12 scenarios | Curated expected diagnoses and scenario-specific context supplied to the coding model. |
| [codebook.md](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/codebook.md>) | — | Operational definitions and tie-breakers for PROBE, PROPOSE, EVALUATE, EXPLAIN and NO_MOVE, plus secondary codes. |
| [Current raw LLM-response directory](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/llm_raw/prompt-1.1.0_schema-1.1.0_4fab4f9e0986e2e5>) | 443 result JSON files plus `run_metadata.json` | Contains a current-run result for every eligible conversation and one cached result for the excluded repeat session. The excluded result is ignored downstream. |
| [Production batch directory](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/llm_batches/prompt-1.1.0_schema-1.1.0_4fab4f9e0986e2e5/20260820T095930-1787219970453550000>) | 425 submitted requests | Request JSONL, output JSONL, collection summary and batch metadata. All 425 batch requests completed successfully; the remaining 17 eligible conversations were already present in compatible cache files. |

### Primary analysis-ready datasets

These are the most useful files for reproducing the paper. The first five form the canonical analytical chain.

| Dataset | Rows × columns | Analytical unit | Main contents |
|---|---:|---|---|
| [turn_codes.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/turn_codes.csv>) | 2,720 × 30 | Student turn | Turn text, primary move, mechanism, reasoning issue, support level, confidence, diagnosis origin and run key. |
| [conversation_codes.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/tables/conversation_codes.csv>) | 442 × 34 | Conversation | LLM-derived conversation-level interpretation, supporting turn IDs, model/version fields and result path. |
| [conversation_features.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/tables/conversation_features.csv>) | 442 × 139 | Conversation | Deterministic move counts, orientation, agency, transitions, closure proxies, reasoning measures and profile membership. |
| [student_profiles.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/tables/student_profiles.csv>) | 37 × 58 | Student | Across-conversation orientation, profile, agency, reasoning, closure and switching summaries. |
| [turn_level_observations.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/tables/turn_level_observations.csv>) | 2,720 × 191 | Student turn | Analysis-complete join of the turn code with conversation features and student profile. This is the starting dataset for the reproducible troubleshooting notebook. |
| [student_profile_figure_key.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/tables/student_profile_figure_key.csv>) | 37 × 3 | Student | Maps private student IDs to S01–S37 figure labels. |
| [profile_process_audit_all_closure_conversations.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/tables/profile_process_audit_all_closure_conversations.csv>) | 438 × 43 | Conversation with a closure endpoint | Retraceable pre-closure sequences, proposal episodes, serial proposing and reasoning-issue flags used for the profile process table. |
| [conversation_timing_observations.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/notebook_outputs/metadata_behavior/tables/02_conversation_timing_observations.csv>) | 442 × 19 | Conversation | Local timestamps, elapsed duration, gap-capped active duration, resumptions and turn counts. |

### Statistical and notebook outputs

- [Deterministic model-results directory](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/model_results>) contains 37 CSV result tables plus Markdown summaries. It includes distributions, sequence counts, repeated-measures experiment/scenario/profile models, pairwise contrasts, Holm corrections, consistency analyses, EXPLAIN-scaffolding models and longitudinal results.
- [Reproducible troubleshooting-notebook tables](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/notebook_outputs/tables>) contains 39 CSV files covering the corpus audit and RQ1–RQ5, including coefficients, omnibus tests, pairwise tests, model status and software versions.
- [Metadata-behaviour tables](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/notebook_outputs/metadata_behavior/tables>) contains 26 CSV files covering active and elapsed duration, timing, deadlines, resumptions and turn-duration associations.
- [EXPLAIN-scaffolding tables](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/notebook_outputs/explain_models>) contains the separately generated distribution, model, contrast, prediction and key-result files used by the EXPLAIN section of the troubleshooting notebook.

The corresponding executable analyses are:

- [troubleshooting_analysis_reproducible.ipynb](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/notebooks/troubleshooting_analysis_reproducible.ipynb>)
- [chatbot_interaction_metadata_analysis.ipynb](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/notebooks/chatbot_interaction_metadata_analysis.ipynb>)
- [analysis_methods.md](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis_methods.md>)
- [run_analysis.py](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/scripts/run_analysis.py>) and the supporting scripts in [scripts](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/scripts>)

### Conversation figures used or considered for the paper

- [Student troubleshooting profile matrix, editable SVG](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/figures/student_troubleshooting_profile_matrix.svg>)
- [Student troubleshooting profile matrix, PDF](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/figures/student_troubleshooting_profile_matrix.pdf>)
- [All main analysis figures](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/notebook_outputs/figures>)
- [All metadata-behaviour figures](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/notebook_outputs/metadata_behavior/figures>)

The course-implementation diagram proposed as Figure 1 was not found in the analysis repository. Its editable source should be added to the eventual paper archive.

## Processed questionnaire data

| Dataset/output | Rows × columns | Purpose |
|---|---:|---|
| [00_questionnaire_processed_anonymized.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/notebook_outputs/tables/00_questionnaire_processed_anonymized.csv>) | 30 × 36 | Analysis-ready participant table without raw record/account identifiers; includes reversed study-specific items and four ARCS domain scores. |
| [04_arcs_item_results.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/notebook_outputs/tables/04_arcs_item_results.csv>) | 12 × 13 | Item-level means, medians, quartiles, bootstrap 95% CIs and response proportions. |
| [04_arcs_subscale_results.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/notebook_outputs/tables/04_arcs_subscale_results.csv>) | 4 × 16 | ARCS domain scores, bootstrap 95% CIs, Wilcoxon midpoint tests, rank-biserial effects and Holm-adjusted p-values. |
| [04_arcs_internal_consistency.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/notebook_outputs/tables/04_arcs_internal_consistency.csv>) | 4 × 8 | Cronbach's alpha, bootstrap alpha intervals and mean inter-item Spearman correlations. |
| [04_arcs_item_diagnostics.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/notebook_outputs/tables/04_arcs_item_diagnostics.csv>) | 12 × 6 | Corrected item-rest correlations and alpha if an item is deleted. |
| [03_g_item_results.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/notebook_outputs/tables/03_g_item_results.csv>) | 12 × 21 | Study-specific item results, reverse scoring, bootstrap intervals and Holm-corrected midpoint tests. These items are supplementary rather than headline outcomes. |
| [All questionnaire tables](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/notebook_outputs/tables>) | 20 CSV files | Data audit, missingness, respondent context, all item/domain outputs, associations, key findings and software versions. |

The analysis code and rendered output are:

- [LEAP_questionnaire_analysis.ipynb](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/LEAP_questionnaire_analysis.ipynb>)
- [LEAP_questionnaire_analysis.py](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/LEAP_questionnaire_analysis.py>)
- [LEAP_questionnaire_analysis.html](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/LEAP_questionnaire_analysis.html>)
- [ARCS item and domain figure, editable SVG](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/notebook_outputs/figures/04_arcs_items_and_subscales.svg>)
- [ARCS item and domain figure, PDF](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/questionnaire_analysis/notebook_outputs/figures/04_arcs_items_and_subscales.pdf>)

## Processed interview data

| Artifact | Contents and status |
|---|---|
| [Codebook_ThematicAnalysis.xlsx](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/Interviews/Codebook_ThematicAnalysis.xlsx>) | Eleven sheets: codebook, legend, seven coded interviews, inductive-code sheet and cross-interview matrix. The interview sheets contain 18–25 coded passages each. |
| [ANALYSIS_WORKING_DOCUMENT.md](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/Interviews/ANALYSIS_WORKING_DOCUMENT.md>) | Deductive thematic framework, interview summaries, cross-transcript matrix, inductive supplementary pass and candidate interpretations. The current paper uses only selected themes and quotations, not the full thematic analysis. |
| Processed interview transcripts 0012–0018 | Source for final verification of every quotation. Because duplicate copies are present and several pairs differ, the final paper archive should specify the selected file and checksum for each interview. |

The working document describes a broader thematic analysis than the article currently claims. If the Methods retain the phrase “descriptive rather than a thematic analysis”, the relationship between the workbook, the working document and the narrower paper analysis should be explained consistently.

## Paper-facing processed results

### Analytical samples

| Source | Included sample |
|---|---:|
| Enrolled in the course | 40 students |
| Consented chat-log contributors | 37 students |
| Eligible conversations | 442 |
| Survey respondents | 30 complete records |
| Interview participants | 7 |

### Conversation corpus and moves

| Measure | Result | Direct source |
|---|---:|---|
| Coded student turns | 2,720 | `turn_codes.csv`; notebook `01_data_audit.csv` |
| Substantive turns | 2,606 | All moves except NO_MOVE |
| NO_MOVE turns | 114 | 4.2% of all coded student turns |
| Diagnostic-search turns | 1,961 | PROBE, PROPOSE or EVALUATE |
| EXPLAIN turns | 645 | Reflection/explanation layer |
| PROBE | 875 (33.6% of substantive turns) | `02_move_distribution.csv` |
| PROPOSE | 950 (36.5%) | `02_move_distribution.csv` |
| EVALUATE | 136 (5.2%) | `02_move_distribution.csv` |
| EXPLAIN | 645 (24.8%) | `02_move_distribution.csv` |

### Orientation and descriptive student profiles

| Measure | Result | Direct source |
|---|---:|---|
| Probe-led conversations | 178/442 (40.3%) | `03_rq1_orientation_distribution.csv` |
| Hypothesis-led conversations | 225/442 (50.9%) | `03_rq1_orientation_distribution.csv` |
| Balanced conversations | 39/442 (8.8%) | `03_rq1_orientation_distribution.csv` |
| Probe-enriched students | 10 students; 118 conversations | `student_profiles.csv` and `analysis_summary.md` |
| Flexible/mixed students | 12 students; 144 conversations | `student_profiles.csv` and `analysis_summary.md` |
| Hypothesis-enriched students | 15 students; 180 conversations | `student_profiles.csv` and `analysis_summary.md` |

For analyses restricted to the 438 conversations with an LLM-cited causal-closure endpoint, the corresponding conversation counts are 116, 144 and 178. The exact per-conversation audit is [profile_process_audit_all_closure_conversations.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/tables/profile_process_audit_all_closure_conversations.csv>).

### Chatbot support and diagnosis origin

| Layer/outcome | Independent | Prompted | Supplied |
|---|---:|---:|---:|
| Diagnostic-search turns (n=1,961) | 1,116 (56.9%) | 776 (39.6%) | 69 (3.5%) |
| EXPLAIN turns (n=645) | 6 (0.9%) | 197 (30.5%) | 442 (68.5%) |

The source is [02_support_by_layer.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/notebook_outputs/tables/02_support_by_layer.csv>). Diagnosis was coded as student-before-bot in 236 conversations, bot-before-student in 204 and not reached in two; see [02_diagnosis_origin_supplement.csv](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/analysis/notebook_outputs/tables/02_diagnosis_origin_supplement.csv>).

### Conversation metadata

| Measure | Result | Direct source |
|---|---:|---|
| Student turns per conversation | Median 6 total; median 5 substantive | `conversation_features.csv` |
| Words per substantive student turn | Median 11 | Recalculated from `turn_codes.csv` by whitespace-token count |
| Estimated active duration | Median 5.58 minutes; IQR 3.85–8.78 | `03_duration_overall.csv`, using 30-minute activity blocks |
| Elapsed start-to-end span | Median 5.77 minutes; maximum 4,295 minutes | Includes inactive gaps and should not be described as active work time |
| Profile × broad time-of-day period | χ²=9.45, df=6, p=0.150 | `15_time_period_profile_test.csv` |
| Student turns versus active duration | Spearman ρ=0.481, p=6.48×10⁻²⁷ | `25_duration_turn_correlation.csv` |

### ARCS results

Scores range from 1 to 5. Domain midpoint tests used two-sided Wilcoxon signed-rank tests against 3, with Holm correction across the four domains. Bootstrap intervals are respondent-level 95% confidence intervals for the mean.

| ARCS domain | Mean | Bootstrap 95% CI | Holm-adjusted p | Cronbach's α | Bootstrap 95% CI for α |
|---|---:|---:|---:|---:|---:|
| Attention | 3.41 | 3.13–3.68 | 0.018 | 0.75 | 0.49–0.87 |
| Relevance | 4.03 | 3.80–4.26 | <0.001 | 0.50 | 0.03–0.74 |
| Confidence | 3.53 | 3.22–3.84 | 0.018 | 0.86 | 0.75–0.92 |
| Satisfaction | 3.39 | 3.01–3.76 | 0.051 | 0.88 | 0.78–0.94 |

The manuscript's item-level Satisfaction description is supported by `04_arcs_item_results.csv`: 12/30 respondents agreed that they enjoyed working with the chatbot, 9/30 wanted to continue, 10/30 disagreed with wanting to continue and 23/30 agreed that completion felt good.

### Conversation examples currently cited in the paper

| Use in paper | Session ID | Source transcript |
|---|---|---|
| Checklist-style probing | `0c8ba564-4475-4cea-bba7-08958fd9c77e` | [PCR 2.1 session CSV](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/chatlogs_by_bot/2.1 PCR Scenario - Kim/47a54f86.csv>) |
| Evidence-informed probing | `2dcfae13-7678-4d73-b515-552526d10284` | [PCR 2.3 session CSV](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/chatlogs_by_bot/2.3 PCR Scenario - Kim/dc8f92c5.csv>) |
| Successive candidate generation | `304a31cf-ad49-40f8-87e1-3493f7447188` | [Transformation 1.2 session CSV](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/chatlogs_by_bot/1.2 Transformation Scenario - Andrew/22c823e7.csv>) |
| Evidence-informed hypothesis revision | `ab9579bd-8521-4d98-b167-f40cc04efca2` | [Transformation 1.1 session CSV](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/chatlogs_by_bot/1.1 Transformation Scenario - Andrew/6476f223.csv>) |
| Chatbot challenges a proposed cause with evidence | `2f482a78-c8c2-4011-8b9d-6c31b7dd3fce` | [PCR 2.3 session CSV](</Users/kaiyu/Library/CloudStorage/OneDrive-UMCG/Onderwijs/AI stuff/Research/Chatbots application/LEAP research/data_analysis/chatlogs_by_bot/2.3 PCR Scenario - Kim/85c14a68.csv>) |

## Results that need a stronger archived audit trail

The following findings appear in the current or recent manuscript drafts, but I did not find a dedicated case-level dataset and/or standalone model-output table for them:

1. **Manual chatbot-error audit:** the article reports 11 clear scientific-error episodes and 22 episodes under an inclusive definition that also counts misleading affirmations. A CSV containing every episode, session ID, assistant turn, error category, rationale and inclusion definition was not found.
2. **Gaming/system-manipulation audit:** the article reports no prompt-bypass instructions, forced-answer requests or grading manipulation; one off-task conversation; and two hint requests from one student. A conversation-level audit sheet with search terms, manual-review decisions and included cases was not found.
3. **Response-length analysis:** the recent third draft reports adjusted response-length, short-turn, reasoning-issue and persistence models. These results are described in prose, but no matching standalone result tables were found in the current output directories.
4. **Seventeen per cent fewer substantive turns:** the article reports an incidence-rate ratio of 0.83 with p<0.001 for hypothesis-enriched versus probe-enriched students. That exact model is not part of the canonical RQ1–RQ5 output set and should be archived with its formula, coefficients, confidence interval and multiplicity decision if retained.
5. **Eighteen hand-coded pilot conversations:** the reproducible pilot manifest exists, but `analysis/human_coding/` and `analysis/validation/` are empty. I found no human-coded pilot file, reconciliation record or human–LLM reliability table.

These findings can still be used internally, but publication would be more defensible if each received a small retraceable CSV and a brief method note.

## Inconsistencies to resolve before submission

1. **Coding model name.** The current article draft says “GPT-5.6 Luna”. Production metadata, request files and current outputs identify **GPT-5.6 Terra at xhigh reasoning**. Terra is the value supported by the archived run.
2. **Turn-count wording.** The article says that the median conversation contained six “substantive” student turns. The analysis-ready data contain a median of **six total coded student turns** and **five substantive turns**. The manuscript should specify the intended denominator.
3. **Reasoning-issue p-value.** The article reports an omnibus p=0.803 for the profile association with reasoning issues. The canonical scenario-adjusted enrichment model in `enrichment_omnibus.csv` gives raw p=0.000485 and Holm-adjusted p=0.00291 for `diagnostic_reasoning_issue_prop`. A different model may have produced p=0.803, but its output was not found. The manuscript claim should not be finalised until the intended outcome and model are identified.
4. **Interview-analysis description.** The article describes the interview review as descriptive rather than thematic, while the available workbook and working document explicitly describe deductive thematic analysis plus an inductive pass. The paper should describe the narrower analysis actually reported and explain what happened to the broader working analysis.
5. **Duplicate interview transcripts.** Some DOCX files in `Interviews/` differ from same-named copies in `Interviews/transcripts/`. Select and checksum one final source for every published quotation.
6. **Figure 1 source.** No editable source for the course-implementation figure was found in the paper or analysis folders.

## Legacy files that should not support the current paper

The following May 2026 outputs belong to an earlier Gemini coding pipeline and should not be mixed with the current OpenAI production run:

- `analysis/llm_codes/*.json`
- `analysis/llm_turn_codes.csv`
- `analysis/llm_turn_codes_long.csv`
- `analysis/llm_conversation_codes.csv`
- `analysis/conversation_behavior_indices.csv`
- `analysis/code_prevalence_overall.csv`
- `analysis/group_prevalence_overall.csv`
- `analysis/overall_summary.csv`
- the Gemini workflow described in `research_progress.md`

The older `analysis/conversations.csv`, `per_bot_summary.csv`, `per_user_summary.csv`, `analysis/plots/` and `analysis/overall_behavior_figures/` also predate the current production coding. Their raw timing summaries may still be informative, but the current metadata notebook and its outputs should be preferred for the paper.

## Reproducibility fingerprints for central CSV files

These SHA-256 hashes identify the exact files checked for this inventory.

| File | SHA-256 |
|---|---|
| `analysis/manifests/conversation_manifest.csv` | `7ab4fdc017c015a30fcbe005ef847f62e88352f8484d4a1b1f0ab3955f526603` |
| `corpus_exclusions.csv` | `d97cde124f9e7d02c25e4556437d0b9320a7706a393d67baa548bfd51b7ba535` |
| `analysis/turn_codes.csv` | `e59a0b9ae9599a29b5bbd0308414d1ac9fbe99487d34801cff2b396ca7d1c960` |
| `analysis/tables/conversation_codes.csv` | `9f2d69c14d3f87e2625a247a75bcc673b48f084892c813176cbd0fd46e11715e` |
| `analysis/tables/conversation_features.csv` | `3e63b367f026440877cb450d8ab3d5822cb320ab24675a0082c39265ebc45411` |
| `analysis/tables/student_profiles.csv` | `4b56e8e1d323ee6191a9decbd82c7ccb46312a56fabb5f4875a063d01c37843d` |
| `analysis/tables/turn_level_observations.csv` | `1009905806d5e2c7917ee2d512aff5c441debd6e9b5c1adf3ca2054f758acb86` |
| `analysis/tables/profile_process_audit_all_closure_conversations.csv` | `eaba213ada6d96819ba92f396860cdf0873794501ce0df6e7184fdb739441866` |
| `analysis/notebook_outputs/metadata_behavior/tables/02_conversation_timing_observations.csv` | `12734daa1f59557974ee46584ad92c541a0dd9e9979da25bdc26d1c2f5c83628` |
| `questionnaire_analysis/LEAP_student-survey_results.csv` | `6fa51ae77e92124fcfc0ed55e8a41f4a58b8fcacc740ecfde65cac5ed80005b7` |
| `questionnaire_analysis/notebook_outputs/tables/00_questionnaire_processed_anonymized.csv` | `2175340f82c61501fc117acdd02e8684d8941bcb8f01fe50d91b50dea33fe153` |
| `questionnaire_analysis/notebook_outputs/tables/04_arcs_item_results.csv` | `99236235d73bce326dbe78dfa2b0d84364d2fab8c380596e7de63ff7ef739fb2` |
| `questionnaire_analysis/notebook_outputs/tables/04_arcs_subscale_results.csv` | `9269762a96c6a1045a52113847115a4b6228733e4a23e8a6252c7bb76295d69e` |
| `questionnaire_analysis/notebook_outputs/tables/04_arcs_internal_consistency.csv` | `e5f26264b492649f25fe220fbee5b425ae36c5f9b977e04c3b17ea68fe0b3cd4` |

## Convenient but non-canonical overview

The workbook [student_troubleshooting_overview.xlsx](</Users/kaiyu/Documents/Codex/2026-08-20/while-checking-i-note-that-probe/outputs/interpretation_overview/student_troubleshooting_overview.xlsx>) is useful for inspecting the results, including individual profiles. It is a presentation layer derived from the analysis tables, not the authoritative source for statistical reporting.
