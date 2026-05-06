# Review Framework Reference

Use this file when designing research questions, planning the review method, defining inclusion/exclusion criteria, or structuring the synthesis.

## Preferred Framework

Structure the scoping review using the Arksey and O'Malley (2005) scoping review framework, updated with Levac et al. (2010) recommendations where applicable:

1. Identify the research question
2. Identify relevant studies
3. Select studies
4. Chart the data
5. Collate, summarize, and report the results

## Research Question Design

Good scoping review RQs should be:

- Descriptive rather than causal
- Mappable to charted data fields
- Broad enough to cover heterogeneous studies
- Specific enough to guide synthesis

Prefer RQ wording such as:

- "What types of [X] have been used to [purpose] in [context]?"
- "What study methods and evaluation contexts have been used to examine [X]?"
- "What outcomes or user experience measures are reported in studies of [X]?"
- "What gaps remain in [target domain] research?"

Avoid RQ wording such as:

- "Does [X] cause [Y]?" — causal, not appropriate for scoping
- "Which [X] is best?" — evaluative, not appropriate for scoping
- "How effective is [X]?" — requires SLR or meta-analysis framing

## Search Strategy Design

When planning database searches, specify:

- Databases (e.g., ACM Digital Library, Scopus, Google Scholar, IEEE Xplore, Web of Science)
- Search period (start year to end year, or up to search date)
- Search string structure: concept blocks connected by Boolean operators
- Field restrictions (title, abstract, keywords, or full text)

When reporting the search:

- Record actual search dates
- Record actual result counts per database before deduplication
- Record deduplicated total
- Do not invent any of these numbers

## Inclusion Criteria Design

Inclusion criteria should map directly to the RQs. Typical categories:

- Publication type (peer-reviewed, conference, journal)
- Language
- Study domain or application context
- Presence of relevant concepts (e.g., audio, multimodal, HMI, passenger)
- Publication year range

## Exclusion Criteria Design

Exclusion criteria should be operationally clear. Common exclusion reasons:

- Not written in target language
- Not addressing the core topic
- Inaccessible or no full text available
- Insufficient methodological or conceptual detail
- Out of scope (wrong domain, wrong system type)
- Duplicate of already included work

## Screening Rounds

### Round 1 — Title and abstract screening

Apply inclusion/exclusion criteria at title and abstract level.
Record number of papers screened and number excluded with primary reason.

### Backward snowballing

Inspect reference lists of all papers included after Round 1.
Pre-screen candidates by title and abstract.
Record number of candidates identified and number proceeding to full-text.

### Round 2 — Full-text screening

Apply inclusion/exclusion criteria to full text.
Combine Round 1 survivors and snowballing candidates into one full-text screening pool.
Record number screened, number excluded, exclusion reasons, and final included count.

## Data Charting Schema Design

Charting fields should map directly to the RQs.

Standard fields for HCI scoping reviews:

| Field | Purpose |
|---|---|
| Author(s), year, venue | Bibliographic reference |
| Study type | Empirical / design / conceptual / survey |
| Application domain | Context of the studied system |
| Interface modality | Visual / auditory / haptic / multimodal |
| Audio type (if applicable) | Speech / earcon / sonification / spatial audio |
| Communication purpose | State / alert / intent / guidance / feedback |
| Evaluation method | Lab study / field study / simulation / heuristic |
| Measures | Usability / SA / trust / workload / preference |
| Key findings | Main reported result |
| Relevance to RQ1/RQ2/RQ3 | Direct / indirect / background |

## Synthesis Structure

Organize the Results section around the RQs, not around individual papers.

For each RQ:

1. State the direct answer to the RQ based on the charted data
2. Describe the dominant pattern
3. Describe secondary patterns or contrasts
4. Note evidence type and study contexts
5. State limitations of the evidence
6. Transition to the next RQ

## PRISMA Adaptation

Although scoping reviews follow PRISMA-ScR (Tricco et al., 2018) rather than PRISMA 2020 (Preferred Reporting Items for Systematic Reviews and Meta-Analyses), the selection flow diagram logic is similar:

- Records identified through database searching
- Additional records identified through snowballing
- Records after deduplication
- Records screened (Round 1)
- Records excluded (Round 1)
- Full-text articles assessed (Round 2)
- Full-text articles excluded with reasons
- Studies included in synthesis

Do not fabricate these numbers. Use placeholders with a note to confirm counts.
