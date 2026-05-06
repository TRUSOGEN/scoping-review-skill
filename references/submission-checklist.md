# Submission Checklist — CHI and IMWUT

Use this file when preparing a scoping review manuscript for ACM CHI or ACM IMWUT submission.
Check each item before final submission. Items marked 🔴 are hard requirements that will cause desk rejection if missed.

---

## ACM CHI (Conference on Human Factors in Computing Systems)

### Format and length
- 🔴 Use the ACM `sigconf` document class (not `sigplan`) for CHI camera-ready
- 🔴 Papers are limited to **10 pages** of content (excluding references)
- References do not count toward the page limit
- Two-column layout required for camera-ready
- Font: ACM default (Linux Libertine / Linux Biolinum)

### Anonymisation (for review submission)
- 🔴 Remove all author names, affiliations, and acknowledgements for double-blind review
- 🔴 Do not self-cite in a way that reveals identity (use "Author et al." or omit)
- 🔴 Remove funding acknowledgements from the review version
- Remove university/lab-specific URLs, GitHub links, or OSF links that reveal identity

### Required sections
- 🔴 Abstract (150 words max for CHI)
- 🔴 CCS Concepts (ACM Computing Classification System — use the online tool)
- 🔴 Keywords (3–6 terms)
- Author keywords must not duplicate CCS Concepts verbatim

### Figures and tables
- All figures must include alt-text (`\Description{}` command in LaTeX)
- Figure captions go below figures
- Table captions go above tables
- Do not use colour as the only differentiator (accessibility requirement)
- Figures must be legible at 100% zoom in the two-column layout (~8.5 cm wide per column)

### References
- Use ACM reference format (`\bibliographystyle{ACM-Reference-Format}`)
- 🔴 Do not use `natbib` or `author-year` style — CHI uses numbered references
- Check all DOIs resolve correctly before submission

### Accessibility
- 🔴 All figures must have `\Description{}` alt-text
- Use sufficient colour contrast in figures
- Avoid using only colour to encode data (use shape, pattern, or label as well)

---

## ACM IMWUT (Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies)

### Format and length
- 🔴 Use the ACM `acmsmall` document class
- No strict page limit — length should match contribution
- Single-column layout for submission and camera-ready

### Anonymisation
- 🔴 Double-blind review — same rules as CHI above
- IMWUT uses a rolling submission model (quarterly deadlines: March, June, September, December)

### Required sections
- 🔴 Abstract
- 🔴 CCS Concepts
- 🔴 Keywords
- Consider an explicit "Limitations" section — IMWUT reviewers expect it

### Figures and tables
- Same accessibility requirements as CHI
- IMWUT single-column layout gives more horizontal space (~12 cm per figure)

### References
- Same ACM reference format as CHI

---

## Both venues — scoping review specific

- 🔴 Clearly state this is a scoping review (not a systematic review or meta-analysis) in the Abstract and Methods
- 🔴 Report the PRISMA-ScR flow (Tricco et al., 2018) — include the flow diagram as a figure
- State databases searched, search date, and search strings in Methods
- Report inclusion and exclusion criteria explicitly
- Describe the snowballing procedure if used
- Do not claim causal evidence from a scoping review
- Limitations section must acknowledge: search scope, screening by single reviewer (if applicable), publication bias, and language restrictions

---

## Final pre-submission checks

- [ ] Page / word count within limits
- [ ] All figures have `\Description{}` alt-text
- [ ] Author information removed (blind review version)
- [ ] CCS Concepts and Keywords present
- [ ] All citations resolve to real references
- [ ] No `\cite{replace-with-correct-key}` placeholders remaining
- [ ] PRISMA flow diagram included as a figure
- [ ] Databases, search date, and search strings reported
- [ ] Results and Discussion clearly separated
- [ ] No universal gap claims ("no research exists…")
- [ ] Limitations section present
- [ ] PDF compiles without errors in Overleaf
- [ ] PDF passes ACM accessibility checker (available in the ACM submission portal)
