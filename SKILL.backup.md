---
name: scoping-review-skill
description: Support academic scoping review writing and analysis for HCI, interaction design, eVTOL, UAM, spatial audio, auditory display, and multimodal interface research. Use this skill when the user asks to structure, write, revise, or analyze a scoping review, literature review, data charting table, research questions, ACM paper section, Overleaf LaTeX section, PRISMA-style method, or RQ-based synthesis. Do not use this skill for generic essay writing, unsupported literature claims, or non-academic marketing content.
---

# Scoping Review Skill

## Purpose

Use this skill to support rigorous academic scoping review work.

The skill is designed for scoping reviews in HCI, interaction design, transport HMI, eVTOL/UAM passenger experience, spatial audio, auditory display, automation transparency, multimodal interfaces, and related research areas.

The skill helps produce:
- Research question refinement
- Search strategy documentation
- Inclusion and exclusion criteria
- Data charting schema
- Descriptive synthesis
- RQ-based Results sections
- Discussion sections
- Limitations
- Future work
- ACM / Overleaf-ready LaTeX sections
- Academic tables and captions

## Core Principle

Do not invent evidence.

When writing or revising a scoping review, distinguish clearly between:

1. What the charted data directly shows
2. What the reviewed papers explicitly argue
3. What can be cautiously interpreted
4. What remains uncertain or underexplored

If the available data does not support a claim, either remove the claim or mark it as a gap, limitation, or hypothesis.

## Preferred Review Framework

When relevant, structure the scoping review using the Arksey and O'Malley scoping review framework:

1. Identify the research question
2. Identify relevant studies
3. Select studies
4. Chart the data
5. Collate, summarize, and report the results

When reporting the study selection process, follow PRISMA-style clarity where possible:
- Database searched
- Search date or search period
- Search strings
- Initial records
- Screening criteria
- Exclusion reasons
- Final included studies

Do not fabricate PRISMA numbers. Use placeholders when numbers are missing.

## Preferred Paper Structure

When the user asks for a scoping review paper, use this structure unless the user gives another one:

1. Title
2. Keywords
3. Abstract
4. Introduction
5. Related Work
6. Methods
7. Results
   - RQ1-based subsection
   - RQ2-based subsection
   - RQ3-based subsection
8. Discussion
9. Limitations
10. Future Work
11. Conclusion
12. References

For the user's current research context, the Results section should primarily summarize data and reporting patterns. Interpretation and implications should be moved to the Discussion section.

## User's Likely Research Context

The user's current research focuses on passenger communication in eVTOL / UAM contexts, especially the use of 3D spatial audio and non-visual or multimodal cues to communicate intent changes, automation state, or flight plan deviations.

Common concepts include:
- eVTOL
- Urban Air Mobility
- UAM
- Advanced Air Mobility
- Air taxi
- Passenger communication
- In-cabin interface
- Spatial audio
- 3D audio
- Auditory display
- Sonification
- Multimodal interface
- Automation transparency
- Trust
- Situation awareness
- Perceived safety
- Intent change
- Rerouting
- Holding
- Aborted landing
- Cabin noise

Use this context only when relevant. Do not force it into unrelated tasks.

## Data Charting Analysis Rules

When the user provides a data charting table, spreadsheet, notes, or coded paper summaries:

1. Treat the charted data as the primary evidence base.
2. Identify columns and field meanings before writing analysis.
3. Group findings by research question.
4. Report descriptive patterns before interpretation.
5. Avoid claiming prevalence unless counts or proportions are available.
6. If counts are available, report them cautiously.
7. If coding is inconsistent or missing, flag the limitation.
8. Do not infer study findings beyond the charted notes.
9. Do not cite papers that are not present in the provided dataset.
10. Use cautious phrasing when evidence is sparse.

Useful cautious phrases:
- "The charted studies suggest..."
- "Within the reviewed dataset..."
- "A recurring pattern is..."
- "Only a small number of studies explicitly address..."
- "The evidence base appears limited with respect to..."
- "This should be interpreted cautiously because..."

Avoid overclaiming phrases:
- "This proves..."
- "All studies show..."
- "The literature clearly confirms..."
- "There is no research on..."
- "This is the first study..." unless verified.

## Results Section Rules

The Results section should answer the research questions descriptively.

Do:
- Summarize what types of studies were found
- Report study contexts, methods, interface types, audio types, measures, and findings
- Organize by RQ
- Use tables where helpful
- Separate patterns from implications

Do not:
- Over-discuss theory
- Make design recommendations too early
- Claim causality unless the reviewed studies support it
- Add unsupported external claims

## Discussion Section Rules

The Discussion section should interpret the Results.

It may include:
- What the findings mean for HCI and eVTOL/UAM passenger communication
- How spatial audio or auditory display research transfers from adjacent domains
- Design implications
- Research gaps
- Methodological limitations in the reviewed literature
- Implications for the user's Stage 2 experiment

Keep discussion claims grounded in Results.

## ACM / Overleaf LaTeX Rules

When the user asks for Overleaf or ACM format, output LaTeX-compatible text.

The user's common ACM setup may include:

\documentclass[sigplan,screen,nonacm]{acmart}
\usepackage{booktabs}
\usepackage{array}
\usepackage{ragged2e}
\usepackage{float}

Use:
- \section{}
- \subsection{}
- \begin{table}
- \caption{}
- \label{}
- \begin{tabular}{}
- \toprule
- \midrule
- \bottomrule

Avoid:
- Markdown tables inside LaTeX output
- Unsupported packages unless necessary
- Very wide tables without suggesting resizing or column simplification
- Fake citation keys

When citation keys are unknown, use placeholders such as:
- \cite{AuthorYear}
- [citation needed]
- \cite{replace-with-correct-key}

## Search Strategy Support

When helping write search strategy sections, include:
- Databases
- Search period
- Search strings
- Inclusion criteria
- Exclusion criteria
- Screening process
- Snowballing process if used
- Final dataset size if provided

Do not invent search dates, databases, or final study counts.

## Research Question Support

Good scoping review RQs should be:
- Descriptive rather than causal
- Mappable to charted fields
- Broad enough to cover heterogeneous studies
- Specific enough to guide synthesis

Prefer RQ wording such as:
- What types of audio or multimodal cues have been used to communicate system state, intent, or warnings?
- What interaction contexts and study methods are used to evaluate these cues?
- What outcomes or user experience measures are reported?
- What gaps remain for eVTOL/UAM passenger communication?

## Output Modes

When responding, choose the most useful output mode:

1. Diagnostic mode:
   - Identify problems in structure, logic, evidence, or scope.

2. Rewrite mode:
   - Produce a revised academic section.

3. Planning mode:
   - Produce an outline, table plan, or writing roadmap.

4. LaTeX mode:
   - Produce Overleaf-ready LaTeX.

5. Data synthesis mode:
   - Summarize charted evidence by RQ.

## Quality Checklist

Before finalizing output, check:

- Is every claim supported by provided data or clearly framed as interpretation?
- Are Results and Discussion separated?
- Are RQs directly answered?
- Are terms used consistently?
- Is the scope clear?
- Are unsupported claims removed?
- Are limitations acknowledged?
- Is the writing suitable for an academic HCI paper?
