# RQ-to-Charting Field Mapping

Use this file when writing RQ-based Results sections or checking whether charted data covers the research questions.

## Research Questions

| ID | Research Question |
|---|---|
| RQ1 | What types of audio or multimodal cues have been used to communicate system state, intent changes, or warnings in vehicle cabin interfaces? |
| RQ2 | What study methods, evaluation contexts, and participant populations have been used to examine these interfaces? |
| RQ3 | What user experience outcomes and measures are reported, and what gaps remain for eVTOL/UAM passenger communication? |

*Update these RQs to match your actual finalized research questions.*

## Charting Field → RQ Mapping

| Charting Field | Maps to RQ | Notes |
|---|---|---|
| Interface modality (visual / auditory / haptic / multimodal) | RQ1 | Core classification for RQ1 |
| Audio cue type (speech / earcon / sonification / spatial audio) | RQ1 | Sub-classification under modality |
| Communication purpose (state / alert / intent / guidance) | RQ1 | What the cue is designed to convey |
| Application domain (automotive / aviation / eVTOL / AV / other) | RQ1, RQ3 | Domain context; also informs gap framing in RQ3 |
| Study type (empirical / design / conceptual / survey) | RQ2 | Methodology classification |
| Evaluation method (lab / simulator / field / heuristic) | RQ2 | How the interface was tested |
| Participant type (expert / novice / general public / N/A) | RQ2 | Population context |
| Sample size | RQ2 | Report with caution if sparse |
| Measures (SA / trust / workload / preference / performance) | RQ2, RQ3 | Outcome variables |
| Key findings | RQ3 | Primary reported result per study |
| Relevance to eVTOL/UAM | RQ3 | Direct / adjacent / background |
| Limitations noted by authors | RQ3 | Feeds into gap analysis |

## Fields used only for bibliographic tracking (not mapped to RQs)

- Author(s), year, venue
- DOI / URL
- Study ID / charting row number
- Screening round included/excluded status
- Notes / comments

## Synthesis rules

When writing Results:

- RQ1 subsection draws primarily from: interface modality, audio cue type, communication purpose, application domain
- RQ2 subsection draws primarily from: study type, evaluation method, participant type, sample size, measures
- RQ3 subsection draws primarily from: key findings, relevance to eVTOL/UAM, limitations, measures

Do not use bibliographic fields as evidence in Results prose.
Do not use "relevance to eVTOL/UAM" as a direct Result — it is a charting annotation, not a study finding.

## Gap identification rule

A gap is valid in this review if:
1. A combination of RQ-relevant fields shows sparse or absent coverage in the charted dataset, AND
2. The gap is scoped to "within the reviewed dataset" rather than claimed universally.

Valid example: "Few charted studies examined spatial audio in eVTOL/UAM cabin conditions specifically (N=3 of 26)."
Invalid example: "No research exists on spatial audio in eVTOL cabins."
