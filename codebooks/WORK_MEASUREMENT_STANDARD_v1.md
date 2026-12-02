# Human work measurement split v1

Authorized by Jake Luo on 2026-11-18. This is a targeted redefinition of measurement scope, not a retrospective claim that earlier classifications used these rules.

## Scope

Only reassess human-work measurement for the fixed 312 NCTs. Keep all 32 frozen candidate fields, including historical F12, intact; store two replacement analysis dimensions in a separate overlay. No changes to pathways, evaluation groups, events, model codes or Word. Model display follows already adopted A2: named family/product is primary; distinct versions and fixed builds separately descriptive.

This round is Codex-assisted source review with root adjudication, not independent Claude/DeepSeek validation or author review. The prior permission for parallel batch work is used; no paid model API calls.

## Two complementary dimensions

W01 TASK_WORK measures the human time, effort, cognitive/physical workload, work-related burden, or explicitly human productivity/resource use for performing the evaluated LLM-assisted task/workflow. It includes total interpretation/reporting time, documentation time, clinical-note review time, time per consultation, task-linked NASA-TLX, workload across the deployed workflow, and human time saved. The human contribution need not be separately timed from other task components.

W02 SPECIFIC_REVIEW measures processing of model content specifically: review/verification time or effort; quantified corrections, edits, rejections or acceptance decisions about generated content; planned before/after assessment that explicitly quantifies human revisions/corrections. A separately reported correction quantity or workflow metric qualifies without a separate timer.

W03 The two flags are complementary and may overlap. Total task time alone qualifies for TASK_WORK, not SPECIFIC_REVIEW. Specific review minutes or correction counts alone qualify for SPECIFIC_REVIEW, and qualify for TASK_WORK only if task-level work measurement is also explicitly described. Do not infer one flag from the other.

W04 Human actors may be clinicians, staff, researchers, students or caregivers performing the evaluated care, documentation, educational or research task. Recipient-only experience/health outcomes, chat use duration or session counts are not work measurement. Patient/caregiver measures qualify only if explicitly quantifying their effort/time in carrying out a concrete task (e.g., caregiver care work or task-linked cognitive effort); annotate the actor so this is distinguishable from clinician work. Generic satisfaction, trust, performance accuracy, skill scores, symptom anxiety, general quality of life and intervention completion/adherence alone do not qualify. Occupational burnout/workload tied to performing the evaluated workflow can qualify for TASK_WORK; generic well-being unrelated to work cannot.

W05 Human comparator-only timing does not show measurement of work in the LLM-enabled arm. Pure model latency, system runtime, retrieval speed, wait time, length of stay, time-to-treatment and outcome assessment windows do not qualify unless explicitly attributed to human task time or work. Duration of a prescribed session is not a measured time outcome. Recruitment, consent, training/development labour and post hoc researcher rating work are excluded unless they are themselves the evaluated intervention task. Resource costs qualify only when a human-labour component is identifiable.

W06 An intervention requires review, but merely describing that review does not establish measurement. General output correctness/adjudication is distinct from measuring edits/rejections or the review process. Generic usefulness/satisfaction or intention to adopt is not an acceptance decision about specific generated content. Compare final-document quality with another arm does not by itself measure the correction process; explicit revision comparisons or correction-related measures are needed.

W07 Apply the already frozen F3 scope: if any live pathway exists, count measures from the live workflow only; research-only/shadow trials use the evaluated research workflow. Save scope uncertainty if a positive measure cannot be assigned to the appropriate workflow. Do not change F3/F8/F9. Each supported measure has actor, outcome/description location, short reason and verbatim source excerpt.

## States and denominators

W08 Each flag uses PRESENT, NOT_IDENTIFIED or UNCLEAR. PRESENT requires explicit planned measurement, possibly described outside the outcomes module. NOT_IDENTIFIED means no qualifying planned measure was identified after reading the relevant source, not that no work exists or was required. UNCLEAR is for a concrete ambiguous measure, unclear measurement target/pathway, or source limitation; silence about whether work is required alone is not a reason to make the measurement flag UNCLEAR. Preserve a concrete evidence/reason for uncertainty.

W09 The primary denominator for these reporting-coverage flags is all 312 trials, and all trials within each frozen evaluation group. Preserve the original F12 applicability statuses separately. Do not divide the new broad task measure by the old strict-required-work denominator, and do not treat UNCLEAR as a confirmed absence. The flags indicate planned measurement/reporting coverage, not actual work performed, trial quality, or clinical safety.

W10 Do not infer measurement from general promises to study efficiency. An explicitly human-time/effort outcome with its target identified can be PRESENT even without a published instrument. Bare 'efficiency' or a generic 'acceptance' score with unresolved object is UNCLEAR, not automatically PRESENT. A named output-quality or usability scale does not automatically measure work.

## Reading and provenance

W11 Read every trial's supplied description, design, intervention, eligibility, outcome and available protocol context semantically. Structured reading views retain all protocol leaves, group exactly identical values with all their original locators, and show frozen pathway labels for scope only. No keyword classifier determines labels. Available results are retained as context; actual results do not fabricate a prespecified measurement. A targeted reading view is a transport format, not a new source.

W12 Write one record per NCT with both flags, <=30 Chinese-character reasons where feasible, and evidence entries {lid,quote,role,outcome_id}. Positive/uncertain claims must be supported by exact excerpts; negative judgements cite relevant outcomes/intervention context and reflect review of the supplied record, not absence of a keyword. Read the full source packet if the view or context is insufficient. Store reviewer, source hash, version and review scope. Raise uncertain boundaries to root; do not modify rules per trial to recover an expected prevalence.

## Calibration examples

- NCT07117266: human time from examining chest radiographs to completing final reports can support TASK_WORK; it does not independently establish SPECIFIC_REVIEW time.
- NCT07234539: time to review a set of clinical notes can support TASK_WORK. Highlighting evidence for verification describes a review step, but alone is not a specific review-work measure.
- A physician's minutes editing an AI draft plus full-encounter duration can support both flags. Correction counts alone support SPECIFIC_REVIEW.
- A chatbot delivering a fixed 20-minute session with satisfaction ratings alone supports neither flag.

The entire 312 cohort is checked under this same rule set. Original coding and adjudication artifacts remain preserved.
