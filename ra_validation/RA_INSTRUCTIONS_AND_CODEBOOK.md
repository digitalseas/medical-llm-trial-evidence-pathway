# Independent Blinded Human Validation — Instructions & Codebook (For Research Assistants)

**Study:** Medical Large Language Model Trials and the Evidence Pathway from Model Use to Patient Health (JCTS Revision)  
**Task:** Independently code **30 ClinicalTrials.gov trial protocols** (`CASE_01` to `CASE_30`) across **8 primary constructs**.  
**Estimated time:** ~2–3 hours total (~4–6 minutes per trial).

---

## 1. Blinding & Workflow Rules (CRITICAL)

1. **Strict Independence:** Work completely independently. **Do NOT discuss cases or compare answers with the other Research Assistant** until both sheets are submitted to the PI.
2. **Code from the Frozen Text:** Read each trial’s full entry in `BLINDED_30_TRIAL_RECORDS.md` (title, summary, detailed description, design, arms/interventions, ALL primary/secondary/other outcomes, and eligibility).
3. **Inclusive Semantic Standard:** If a registry record explicitly names a planned measurement (e.g., "completion time", "edit distance", "diagnostic accuracy", "adverse events", "satisfaction"), **credit it as present** even if a full operational manual, scoring threshold, or scale item list is not provided.
4. **Use Exact Allowed Labels:** Enter ONLY the exact uppercase label strings listed in Section 2 below into your assigned CSV file (`RA1_BLINDED_CODING_SHEET.csv` or `RA2_BLINDED_CODING_SHEET.csv`).
5. **Cite Evidence:** In `RA_Notes_and_Evidence`, briefly jot down the `L-ID` (e.g., `L034, L062`) or 1-line rationale for any non-obvious judgment.

---

## 2. Allowed Labels & Operational Definitions (8 Columns)

### Column 1: `F8_Evaluation_Setting_Joint` (Evaluation Setting & Joint Outcome Measurement)
Choose **one**:
- `RESEARCH_OR_SHADOW`: Simulated cases/vignettes, educational/training studies with students or clinicians, retrospective/shadow evaluation, or offline reader studies where LLM output does NOT enter real clinical or personal health care.
- `LIVE_JOINT_HEALTH_EARLIER`: Real-world/live care or personal health support (including real mental-health/behavioral interventions for participants' own symptoms) that prespecifies **BOTH** at least one **patient-health outcome** (symptoms, disease control, clinical status, physical/mental function, QOL, hospitalization/utilization, substance abstinence) **AND** at least one **distinct earlier-stage outcome** (model output quality/error, human/patient cognitive/affective response such as knowledge/satisfaction/trust/usability, or clinical/patient action such as adherence/diagnosis). *Note: A single construct (e.g., biochemically verified smoking abstinence) cannot self-pair as two stages.*
- `LIVE_WITHOUT_JOINT_HEALTH_EARLIER`: Real-world/live care or personal health support that specifies **only** earlier-stage outcomes (e.g., accuracy, time, usability, satisfaction) **OR only** patient-health outcomes, without both.

### Column 2: `F4_Intended_Unit` (Intended Unit of Evaluation)
Choose **one**:
- `MODEL_OR_COMPONENT`: Isolates a model, prompt, or separable LLM component (e.g., LLM vs rule-based dialogue on the exact same app/robot).
- `HUMAN_LLM_TEAM`: Evaluates a clinician/user working with vs without an LLM assistant on a defined clinical or cognitive task (e.g., physicians diagnosing with vs without GPT-4o or ambient scribe).
- `LLM_ENABLED_SERVICE_OR_SYSTEM`: Evaluates a complete multi-component digital service, chatbot program, educational curriculum, or integrated care pathway (often bundled with coaching, reminders, training, or usual care).
- `MULTIPLE`: Explicitly evaluates multiple distinct units in the same trial (e.g., both standalone AI accuracy and human+AI team accuracy).

### Column 3: `F10_Model_Identification` (Model Family / Build Identification)
Choose **one**:
- `FIXED_VERSION_OR_BUILD`: Specifies an **immutable dated snapshot or fixed build/commit hash** (e.g., `gpt-4-0613`, specific checkpoint hash). *Commercial product/generation names like `GPT-4o`, `ChatGPT-4`, `Gemini 2.5 Flash`, or `DeepSeek-V3.1` are NOT fixed builds.*
- `FAMILY_OR_PRODUCT_ONLY`: Explicitly names the LLM family or product used in the evaluated intervention (e.g., `GPT-4o`, `ChatGPT`, `Google Gemini`, `Claude`, `Llama`, `DeepSeek`). *Do NOT count background examples ("LLMs such as GPT-4") or commercial scribe/EHR vendor names (`Abridge`, `DAX`, `Epic`, `Tandem Health`) unless the underlying LLM is named.*
- `MULTIPLE_VERSIONS_TRACKED`: Compares multiple named LLM models/versions head-to-head across arms or tasks.
- `MODEL_UNNAMED`: Only generic terms ("LLM", "generative AI", "AI chatbot", or app/vendor name without underlying LLM).

### Column 4: `F11_Use_or_Exposure` (Actual Use Measurement or Bounded Exposure)
Choose **one**:
- `OBJECTIVE_USE`: Planned measurement of actual LLM interaction via system/app/EHR logs (message counts, logins, active tool time, queries submitted).
- `SELF_REPORTED_USE`: Planned measurement of actual LLM use via participant self-report.
- `USE_MEASURED_METHOD_UNSPECIFIED`: Explicitly plans to measure actual LLM use/adoption/compliance, but does not state whether collected by logs or self-report.
- `BOUNDED_EXPOSURE`: Single-session, fixed-case, or tightly supervised task exposure (e.g., completing 10 vignettes, 1 mock exam, 1–2 structured robot/lab sessions).
- `DELIVERY_ONLY`: Only tracks whether messages/prompts were sent/delivered, without measuring user interaction.
- `NOT_REPORTED`: Multi-week/open-access use where no actual LLM usage measurement is specified. *(General trial retention or overall course/exercise compliance without specifying LLM use = `NOT_REPORTED`.)*

### Column 5: `Task_Work` (Task-Level Time, Effort, Workload, or Efficiency)
Choose **one**:
- `PRESENT`: Explicitly plans to measure human task time, effort, cognitive/physical workload (e.g., NASA-TLX, Paas, documentation burden, overtime charting, clicks), productivity/throughput, or subjective task efficiency ratings for the evaluated task (including standardized exam/case completion time or caregiver time cost). *Pure exam scores, accuracy, or model latency alone do NOT count.*
- `NOT_IDENTIFIED`: No planned measurement of task-level human work or efficiency.

### Column 6: `Specific_AI_Review` (Specific AI-Output Review, Editing, Correction, or Acceptance)
Choose **one**:
- `PRESENT`: Explicitly plans to measure human review, editing, correction, verification, override, or acceptance of **AI-generated outputs** (e.g., edit distance, draft-vs-final signed note discrepancies, dedicated time reviewing AI suggestions/summaries, acceptance/override rate). *Total task/documentation time alone without isolating AI review/editing = `NOT_IDENTIFIED`.*
- `NOT_IDENTIFIED`: No dedicated measurement of AI-output review, editing, correction, or acceptance.

### Column 7: `F13_Event_Prespecified` (Planned Intervention-Related Event Measurement)
Choose **one**:
- `IDENTIFIED`: Explicitly plans to assess at least one error, safety event, or adverse consequence related to the intervention:
  - Incorrect/unusable model output (hallucinations, factual/guideline inaccuracy, potentially harmful content);
  - Clinical decision or action error (diagnostic/treatment accuracy vs reference standard, harmful/inappropriate clinical recommendations);
  - Error detection or correction during human review (draft-vs-final error/omission analysis);
  - Patient harm or service-period general adverse-event (AE) monitoring during the LLM service;
  - Bias/fairness, privacy/data security, or technical/operational failure.
  *(General disease progression endpoints, general QOL/symptom efficacy scales, or general acceptability/usability Likert ratings without error/AE identification = `NONE_IDENTIFIED`.)*
- `NONE_IDENTIFIED`: No planned error, safety, or adverse-event measurement identified.

### Column 8: `F17_Clinical_Severity` (Clinical-Severity Information for Events)
Choose **one**:
- `NA`: Use when `F13_Event_Prespecified` is `NONE_IDENTIFIED`.
- `YES`: When `F13 = IDENTIFIED`, the protocol explicitly plans to grade or distinguish clinical consequence severity/criticality (e.g., major vs minor safety events, clinical criticality of errors/omissions, serious adverse events [SAEs], harm severity scale).
- `NOT_REPORTED`: When `F13 = IDENTIFIED`, no clinical severity or criticality grading is specified.

---

## 3. After Submitting Your Sheet
1. Save your completed file without changing column headers or `Case_ID`/`NCT_ID` order.
2. Return `RA1_BLINDED_CODING_SHEET.csv` / `RA2_BLINDED_CODING_SHEET.csv` to the PI.
3. The PI will run `score_ra_validation.py` to compute raw inter-RA agreement & Cohen’s κ, export any `RA1 ≠ RA2` items for a brief consensus reconciliation (with senior investigator tie-breaker if needed), and benchmark the reconciled Human Reference Standard against the pipeline dataset.
