# ACM LaTeX Rules

Use ACM-compatible LaTeX when the user asks for Overleaf output.

## Document class and packages

```latex
\documentclass[sigplan,screen,nonacm]{acmart}
\usepackage{booktabs}
\usepackage{array}
\usepackage{ragged2e}
\usepackage{float}
```

## Section commands

```latex
\section{}
\subsection{}
\subsubsection{}
```

## Tables

Use `booktabs` style. For columns with wrapping text, use `p{}` with `\RaggedRight`:

```latex
\begin{table}[H]
\centering
\caption{Caption text}
\label{tab:label}
\begin{tabular}{p{2.5cm} p{4cm} p{3cm}}
\toprule
\textbf{Column 1} & \textbf{Column 2} & \textbf{Column 3} \\
\midrule
\RaggedRight Content A & \RaggedRight Longer content & \RaggedRight Content C \\
\RaggedRight Content B & \RaggedRight More content   & \RaggedRight Content D \\
\bottomrule
\end{tabular}
\end{table}
```

Notes on tables:
- Use `[H]` from the `float` package to prevent unexpected floating.
- Use `\RaggedRight` inside `p{}` columns to avoid ugly justified text in narrow cells.
- Total `p{}` widths should not exceed approximately 12 cm for single-column layouts.
- Avoid very wide tables; simplify columns or split into two tables if needed.

## Figures

```latex
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{figures/filename}
\caption{Figure caption describing the content.}
\label{fig:label}
\Description{Alt text description of the figure for accessibility.}
\end{figure}
```

Notes on figures:
- ACM requires a `\Description{}` command for accessibility compliance.
- Use `width=\linewidth` for full-width figures, `width=0.8\linewidth` for slightly smaller.
- Store images in a `figures/` subfolder.
- Accepted formats: PDF (vector, preferred), PNG, JPG.

## Citation rules

Do not invent citation keys.

If citation keys are unknown, use:
- `\cite{replace-with-correct-key}`
- `\cite{AuthorYear}` as a readable placeholder

Never fabricate BibTeX entries. Mark missing citations clearly:
```latex
% TODO: add correct BibTeX entry for this citation
```

## Lists

```latex
\begin{itemize}
  \item First item
  \item Second item
\end{itemize}
```

For inline lists in prose, prefer natural language: "the studies examined three conditions: A, B, and C."

## Avoid

- Markdown tables inside LaTeX output
- Unsupported packages unless explicitly requested
- `[h]` or `[t]` float placement when `[H]` is available and needed
- Tables wider than the text area
- Fake BibTeX entries
- `\textbf{}` inside `\section{}` headings (ACM styles these automatically)
