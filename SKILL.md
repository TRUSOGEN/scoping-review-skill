---
name: scoping-review
description: Plan, diagnose, write, and revise academic scoping reviews across research domains. Use this skill when the user asks to refine research questions, design search strategies, define inclusion/exclusion criteria, analyze data charting tables, write Methods/Results/Discussion sections, produce RQ-based synthesis, respond to supervisor feedback, or convert review writing into journal-ready or LaTeX-ready academic prose. The skill prioritizes evidence discipline, charted-data grounding, transparent reporting, and separation between descriptive Results and interpretive Discussion.
version: 1.0.0
author: Egon Wu
---

# Scoping Review Skill

## Purpose

Use this skill to support rigorous academic scoping review work across research domains.

The skill helps with:

- research question refinement
- search strategy documentation
- inclusion and exclusion criteria
- data charting schema design
- RQ-based synthesis
- Methods, Results, Discussion, Limitations, and Future Work writing
- journal-ready or LaTeX-ready academic output
- supervisor-feedback-based revision
- evidence discipline and overclaim detection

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
| `references/review-framework.md` | Designing RQs, methods, inclusion/exclusion criteria, or synthesis structure |
| `references/evidence-discipline.md` | Checking whether claims are supported by charted data |
| `references/acm-latex-rules.md` | Producing ACM/Overleaf-compatible LaTeX |
| `references/rq-synthesis-patterns.md` | Writing RQ-based Results subsections |
| `references/supervisor-feedback-rules.md` | Revising after supervisor comments |
| `references/domain-context-template.md` | Adapting the review logic to a specific topic or field |
| `references/phrasebank-scoping-review.md` | Improving academic phrasing without adding unsupported claims |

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
- Inclusion/exclusion criteria are vague
- Data charting fields do not map to RQs
- Results include unsupported interpretation
- Discussion repeats Results without explaining implications
- Claims exceed the reviewed dataset
- Adjacent-domain evidence is used without transfer logic
- The relevance of the target domain is asserted but not justified
- Citation placeholders are missing or fake citation keys are used
- The paper reads like a general literature review rather than a scoping review

After diagnosis, rewrite only what is needed.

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
- report study types, contexts, methods, measures, concepts, and findings
- use counts or proportions only when provided
- avoid broad theoretical interpretation
- avoid design, policy, or practice implications unless explicitly framed as reported by reviewed studies

Discussion should:

- interpret the Results
- explain implications for the target research field
- identify research gaps
- explain limits of evidence transfer from adjacent domains
- motivate future empirical, theoretical, design, or methodological work
- connect the review to the user's broader project only after the Results are established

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

## LaTeX / Overleaf behavior

When the user asks for LaTeX or Overleaf output:

- Use journal-compatible LaTeX.
- Use `\section{}`, `\subsection{}`, and `\subsubsection{}`.
- Use `booktabs` table style where appropriate.
- Do not invent citation keys.
- Use placeholders such as `\cite{replace-with-correct-key}` when citation keys are unknown.
- Do not use Markdown tables inside LaTeX output.

## Quality checklist

Before finalizing, check:

- Are Results and Discussion separated?
- Does each RQ have a corresponding synthesis?
- Are all claims grounded?
- Are missing data and limitations visible?
- Are adjacent-domain claims framed cautiously?
- Are citation keys real or clearly marked as placeholders?
- Is the writing suitable for an academic scoping review?
