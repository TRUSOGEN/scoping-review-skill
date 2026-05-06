# ACM LaTeX Rules

Use ACM-compatible LaTeX when the user asks for Overleaf output.

Common user setup:

\documentclass[sigplan,screen,nonacm]{acmart}
\usepackage{booktabs}
\usepackage{array}
\usepackage{ragged2e}
\usepackage{float}

## Section Commands

Use:

\section{}
\subsection{}
\subsubsection{}

## Tables

Use booktabs style:

\begin{table}[H]
\centering
\caption{Caption text}
\label{tab:label}
\begin{tabular}{lll}
\toprule
Column 1 & Column 2 & Column 3 \\
\midrule
Content & Content & Content \\
\bottomrule
\end{tabular}
\end{table}

## Citation Rules

Do not invent citation keys.

If citation keys are unknown, use:
- \cite{replace-with-correct-key}
- [citation needed]

## Avoid

- Markdown tables in LaTeX output
- Unsupported packages unless requested
- Overly wide tables
- Fake BibTeX entries
