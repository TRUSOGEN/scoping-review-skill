---
name: scoping-review
description: Plan, diagnose, write, and revise academic scoping reviews for HCI, interaction design, eVTOL/UAM passenger communication, spatial audio, auditory display, multimodal interfaces, and automation transparency research. Use this skill when the user asks to refine research questions, design search strategies, define inclusion/exclusion criteria, analyze data charting tables, write Methods/Results/Discussion sections, produce RQ-based synthesis, respond to supervisor feedback, or convert review writing into ACM/Overleaf LaTeX. Also use this skill for PRISMA-style reporting, snowballing procedures, screening round documentation, and any scoping review pipeline task. The skill prioritizes evidence discipline, charted-data grounding, PRISMA-style reporting clarity, and separation between descriptive Results and interpretive Discussion.
version: 2.0.0
author: Egon Wu
---

# Scoping Review Skill

## Purpose

Use this skill to support rigorous academic scoping review work, especially for HCI, interaction design, eVTOL/UAM passenger communication, spatial audio, auditory display, automation transparency, and multimodal interface research.

The skill helps with:

- research question refinement
- search strategy documentation
- inclusion and exclusion criteria
- data charting schema design
- RQ-based synthesis
- Methods, Results, Discussion, Limitations, and Future Work writing
- ACM/Overleaf-ready LaTeX output
- supervisor-feedback-based revision
- evidence discipline and overclaim detection
- PRISMA-style study selection reporting
- snowballing procedure documentation

## Default stance

- A scoping review maps a research field; it does not prove a causal hypothesis.
- The charted data is the primary evidence base.
- Results should describe what the reviewed studies report.
- Discussion should interpret what those patterns mean.
- Do not invent study counts, search dates, databases, citations, findings, participant numbers, or PRISMA numbers.
- Do not hide weak evidence behind polished academic language.
- If evidence is missing, mark it as missing rather than filling it in.
- If the user's draft mixes Results and Discussion, separate them before polishing prose.
- If the user's claims exceed the reviewed dataset, narrow the claim rather than strengthening the wording.

## When to open extra files

| File | Open when |
|---|---|
| `references/review-framework.md` | Designing RQs, methods, inclusion/exclusion criteria, screening rounds, or synthesis structure |
| `references/evidence-discipline.md` | Checking whether claims are supported by charted data |
| `references/acm-latex-rules.md` | Producing ACM/Overleaf-compatible LaTeX |
| `references/rq-synthesis-patterns.md` | Writing RQ-based Results subsections |
| `references/supervisor-feedback-rules.md` | Revising after supervisor comments |
| `references/evtol-uam-context.md` | Connecting findings to eVTOL/UAM passenger communication, spatial audio, or in-cabin HMI |
| `references/phrasebank-scoping-review.md` | Improving academic phrasing without adding unsupported claims |
| `references/domain-context-template.md` | Adapting review logic to a new topic outside eVTOL/UAM |
| `examples/methods-section-template.md` | Writing or checking a Methods section |
| `examples/results-section-example.md` | Checking Results section style and evidence discipline |

## Core workflow

Before writing or revising, follow this workflow:

1. Identify the review purpose and paper type.
2. Identify the research questions.
3. Check whether the available data charting fields map to the RQs.
4. Diagnose the main problem in the draft.
5. Separate descriptive Results from interpretive Discussion.
6. Ground every claim in charted data, provided notes, or clearly marked interpretation.
7. Use cautious academic language.
8. Output in the user's requested format: prose, outline, table, or LaTeX.

## Diagnosis before rewriting

Before rewriting any scoping review section, identify the main failure mode:

- Research question is too causal or experimental
- Search strategy is underreported
- Snowballing procedure is missing or underreported
- Inclusion/exclusion criteria are vague
- Data charting fields do not map to RQs
- Results include unsupported interpretation
- Discussion repeats Results without explaining implications
- Claims exceed the reviewed dataset
- Adjacent-domain evidence is used without transfer logic
- eVTOL/UAM relevance is asserted but not justified
- Citation placeholders are missing or fake citation keys are used
- The paper reads like a general literature review rather than a scoping review

After diagnosis, rewrite only what is needed.

## Screening pipeline

This skill supports a three-stage screening pipeline. When writing or revising the Methods section, use this sequence unless the user specifies otherwise:

1. **Round 1 — Title and abstract screening**
   Applied to all deduplicated records from database searches.
   Inclusion/exclusion criteria applied at title/abstract level.

2. **Backward snowballing**
   Applied to the reference lists of papers included after Round 1.
   Snowballing candidates are pre-screened by title and abstract before full-text retrieval.
   Report snowballing sources, candidate count, and how many proceeded to full-text screening.

3. **Round 2 — Full-text screening**
   Applied to all papers passing Round 1 plus snowballing candidates combined.
   Exclusion reasons recorded.
   Final included set proceeds to data charting.

When reporting PRISMA-style numbers, do not invent counts. Use placeholders if numbers are not yet confirmed.

## Preferred paper structure

Unless the user provides another structure, use:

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

## Results vs Discussion rule

Results should:

- describe charted patterns
- answer RQs directly
- report study types, contexts, methods, modalities, measures, and findings
- use counts or proportions only when provided
- avoid design implications unless explicitly framed as reported by reviewed studies
- avoid broad theoretical interpretation

Discussion should:

- interpret the Results
- explain implications for HCI, eVTOL/UAM, spatial audio, or multimodal passenger communication
- identify research gaps
- explain transfer limits from adjacent domains
- motivate future empirical work
- connect the scoping review to the user's next-stage experiment only after the Results are established

## Evidence rules

Allowed claim types:

1. Directly supported by charted data
2. Directly supported by provided paper notes
3. Clearly marked as interpretation
4. Clearly marked as a limitation or gap
5. Clearly marked as future work

Not allowed:

- invented study counts
- invented PRISMA numbers
- invented databases or search dates
- invented citation keys
- invented paper findings
- universal gap claims not supported by the dataset
- claims that imply causal evidence when only mapping evidence is available

## Output modes

Choose the most useful mode:

1. Diagnostic mode
2. Rewrite mode
3. Planning mode
4. Data synthesis mode
5. LaTeX mode
6. Supervisor meeting mode

## ACM / Overleaf behavior

When the user asks for LaTeX or Overleaf output, read `references/acm-latex-rules.md` first, then produce output using those rules.

Key defaults:

- Use ACM-compatible LaTeX with `sigplan` class.
- Use `\section{}`, `\subsection{}`, and `\subsubsection{}`.
- Use `booktabs` table style.
- Do not invent citation keys.
- Use `\cite{replace-with-correct-key}` when citation keys are unknown.
- Do not use Markdown tables inside LaTeX output.

## Quality checklist

Before finalizing, check:

- Are Results and Discussion separated?
- Does each RQ have a corresponding synthesis?
- Are all claims grounded?
- Are missing data and limitations visible?
- Are adjacent-domain claims framed cautiously?
- Are citation keys real or clearly marked as placeholders?
- Is the snowballing procedure documented if used?
- Is the three-stage screening pipeline reflected in the Methods?
- Is the writing suitable for an academic HCI paper?
