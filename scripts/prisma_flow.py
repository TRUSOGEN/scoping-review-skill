#!/usr/bin/env python3
"""
prisma_flow.py — PRISMA Flow Validator and LaTeX Generator
===========================================================
Reads a charting spreadsheet (CSV or Excel) or accepts counts directly,
validates the three-stage screening pipeline, and outputs a PRISMA-ScR
flow diagram as LaTeX (tikz) and a plain-text summary.

Screening pipeline supported:
    Database search → Round 1 (title/abstract) → Snowballing → Round 2 (full-text) → Final

Usage
-----
    # From a charting spreadsheet
    python prisma_flow.py --charting charting_table.xlsx --r1-total 312 --r1-excluded 278

    # Providing all counts directly
    python prisma_flow.py \\
        --db-acm 87 --db-scopus 143 --db-scholar 82 \\
        --r1-total 312 --r1-excluded 278 \\
        --snowball-candidates 24 --snowball-excluded 11 \\
        --r2-excluded 18 --r2-exclusion-reasons "Wrong domain:8,No full text:5,Not HCI:5" \\
        --final 27 \\
        --output prisma_flow.tex

    # Validate only (no LaTeX output)
    python prisma_flow.py --r1-total 312 --r1-excluded 278 --snowball-candidates 24 \\
        --snowball-excluded 11 --r2-excluded 18 --final 27 --validate-only
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    import pandas as pd
    HAS_PANDAS = True
except ImportError:
    HAS_PANDAS = False


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

@dataclass
class PRISMAFlow:
    # Database search counts
    db_counts: dict[str, int] = field(default_factory=dict)

    # Round 1 — title/abstract screening
    r1_total:    int = 0   # records after deduplication
    r1_excluded: int = 0   # excluded at title/abstract stage

    # Snowballing
    snowball_candidates: int = 0   # candidates identified from reference lists
    snowball_excluded:   int = 0   # excluded at snowball pre-screening

    # Round 2 — full-text screening
    r2_excluded: int = 0
    r2_exclusion_reasons: dict[str, int] = field(default_factory=dict)

    # Final
    final: int = 0

    # ----------------------------------------------------------------
    # Derived counts
    # ----------------------------------------------------------------

    @property
    def db_total(self) -> int:
        return sum(self.db_counts.values())

    @property
    def r1_included(self) -> int:
        return self.r1_total - self.r1_excluded

    @property
    def snowball_included(self) -> int:
        return self.snowball_candidates - self.snowball_excluded

    @property
    def r2_total(self) -> int:
        return self.r1_included + self.snowball_included

    @property
    def r2_included(self) -> int:
        return self.r2_total - self.r2_excluded

    # ----------------------------------------------------------------
    # Validation
    # ----------------------------------------------------------------

    def validate(self) -> list[str]:
        """Return a list of error/warning messages. Empty list = valid."""
        errors: list[str] = []

        # Basic sanity
        if self.r1_total <= 0:
            errors.append("ERROR: r1_total must be > 0")
        if self.r1_excluded < 0:
            errors.append("ERROR: r1_excluded cannot be negative")
        if self.r1_included < 0:
            errors.append("ERROR: r1_included is negative (r1_excluded > r1_total)")

        if self.snowball_candidates < 0:
            errors.append("ERROR: snowball_candidates cannot be negative")
        if self.snowball_excluded < 0:
            errors.append("ERROR: snowball_excluded cannot be negative")
        if self.snowball_included < 0:
            errors.append("ERROR: snowball_excluded > snowball_candidates")

        if self.r2_excluded < 0:
            errors.append("ERROR: r2_excluded cannot be negative")
        if self.r2_included < 0:
            errors.append("ERROR: r2_included is negative (r2_excluded > r2_total)")

        if self.final < 0:
            errors.append("ERROR: final count cannot be negative")

        # Cross-checks
        if self.final != self.r2_included:
            errors.append(
                f"WARNING: final ({self.final}) ≠ r2_total - r2_excluded "
                f"({self.r2_total} - {self.r2_excluded} = {self.r2_included}). "
                "Check your counts."
            )

        if self.r2_exclusion_reasons:
            reason_total = sum(self.r2_exclusion_reasons.values())
            if reason_total != self.r2_excluded:
                errors.append(
                    f"WARNING: sum of r2 exclusion reasons ({reason_total}) "
                    f"≠ r2_excluded ({self.r2_excluded})"
                )

        if self.db_counts and self.db_total != self.r1_total:
            errors.append(
                f"WARNING: sum of database counts ({self.db_total}) "
                f"≠ r1_total after deduplication ({self.r1_total}). "
                "This is expected if deduplication removed records — "
                "consider adding a deduplication node."
            )

        return errors

    # ----------------------------------------------------------------
    # Text summary
    # ----------------------------------------------------------------

    def summary(self) -> str:
        lines: list[str] = ["=== PRISMA Flow Summary ===", ""]

        if self.db_counts:
            lines.append("Database search:")
            for db, count in self.db_counts.items():
                lines.append(f"  {db}: {count}")
            lines.append(f"  Total (before dedup): {self.db_total}")
            lines.append("")

        lines.append(f"After deduplication         : {self.r1_total}")
        lines.append(f"Round 1 excluded            : {self.r1_excluded}")
        lines.append(f"Round 1 included            : {self.r1_included}")
        lines.append("")
        lines.append(f"Snowball candidates         : {self.snowball_candidates}")
        lines.append(f"Snowball excluded           : {self.snowball_excluded}")
        lines.append(f"Snowball included           : {self.snowball_included}")
        lines.append("")
        lines.append(f"Round 2 pool                : {self.r2_total}")
        lines.append(f"Round 2 excluded            : {self.r2_excluded}")
        if self.r2_exclusion_reasons:
            for reason, count in self.r2_exclusion_reasons.items():
                lines.append(f"    {reason}: {count}")
        lines.append(f"FINAL INCLUDED              : {self.final}")

        errors = self.validate()
        if errors:
            lines.append("")
            lines.append("Validation messages:")
            for msg in errors:
                lines.append(f"  {msg}")
        else:
            lines.append("")
            lines.append("✓ All counts are internally consistent.")

        return "\n".join(lines)


# ---------------------------------------------------------------------------
# LaTeX / tikz generation
# ---------------------------------------------------------------------------

LATEX_TEMPLATE = r"""\documentclass[border=10pt]{standalone}
\usepackage{tikz}
\usetikzlibrary{shapes.geometric, arrows.meta, positioning, calc}

\tikzset{
  prisma/.style={
    rectangle, rounded corners=4pt,
    draw=black, thick,
    text width=#1, align=center,
    minimum height=1.2cm,
    font=\small
  },
  prismabox/.style={prisma=6.5cm},
  exclusionbox/.style={
    rectangle, rounded corners=4pt,
    draw=gray, thick, dashed,
    text width=5.2cm, align=left,
    minimum height=1cm,
    font=\small, text=gray
  },
  arrow/.style={-{Stealth[length=6pt]}, thick},
  dashed arrow/.style={-{Stealth[length=6pt]}, thick, dashed, gray},
}

\begin{document}
\begin{tikzpicture}[node distance=0.9cm and 2.8cm]

%% ── Database search boxes ────────────────────────────────────────────────
%(db_nodes)s
%% ── Merge / deduplication ────────────────────────────────────────────────
\node[prismabox, below=1.4cm of db_anchor] (dedup)
  {Records after deduplication\\(\textbf{%(r1_total)s} records)};

%% ── Round 1 ─────────────────────────────────────────────────────────────
\node[prismabox, below=of dedup] (r1screen)
  {Round 1: Title \& abstract screening\\(\textbf{%(r1_total)s} records screened)};

\node[exclusionbox, right=of r1screen] (r1excl)
  {Records excluded\\(\textbf{%(r1_excluded)s})};

\node[prismabox, below=of r1screen] (r1included)
  {Included after Round 1\\(\textbf{%(r1_included)s} records)};

%% ── Snowballing ──────────────────────────────────────────────────────────
\node[prismabox, below=of r1included] (snowball)
  {Backward snowballing\\(\textbf{%(snowball_candidates)s} candidates identified)};

\node[exclusionbox, right=of snowball] (snowexcl)
  {Excluded at pre-screening\\(\textbf{%(snowball_excluded)s})};

\node[prismabox, below=of snowball] (r2pool)
  {Round 2 full-text pool\\(\textbf{%(r2_total)s} articles)};

%% ── Round 2 ─────────────────────────────────────────────────────────────
\node[prismabox, below=of r2pool] (r2screen)
  {Round 2: Full-text screening\\(\textbf{%(r2_total)s} articles assessed)};

\node[exclusionbox, right=of r2screen] (r2excl)
  {Articles excluded\\(\textbf{%(r2_excluded)s})%(r2_reasons_tex)s};

%% ── Final ────────────────────────────────────────────────────────────────
\node[prismabox, below=of r2screen, fill=black!5] (final)
  {Studies included in review\\(\textbf{%(final)s} studies)};

%% ── Arrows ───────────────────────────────────────────────────────────────
%(db_arrows)s
\draw[arrow] (dedup)     -- (r1screen);
\draw[arrow] (r1screen)  -- (r1included);
\draw[dashed arrow] (r1screen) -- (r1excl);
\draw[arrow] (r1included) -- (snowball);
\draw[dashed arrow] (snowball) -- (snowexcl);
\draw[arrow] (snowball)  -- (r2pool);
\draw[arrow] (r2pool)    -- (r2screen);
\draw[arrow] (r2screen)  -- (final);
\draw[dashed arrow] (r2screen) -- (r2excl);

\end{tikzpicture}
\end{document}
"""


def _build_db_nodes(flow: PRISMAFlow) -> tuple[str, str]:
    """Return (db_nodes_tex, db_arrows_tex)."""
    if not flow.db_counts:
        # Single placeholder node
        nodes = (
            r"\node[prismabox] (db0) "
            r"{Database search\\(\textbf{" + str(flow.r1_total) + r"} records)};"
            "\n\\coordinate (db_anchor) at (db0);"
        )
        arrows = r"\draw[arrow] (db0) -- (dedup);"
        return nodes, arrows

    dbs   = list(flow.db_counts.items())
    n     = len(dbs)
    nodes: list[str] = []
    arrows: list[str] = []

    # First node
    name, count = dbs[0]
    nodes.append(
        f"\\node[prismabox] (db0) {{{name}\\\\(\\textbf{{{count}}} records)}};"
    )
    for i, (db_name, db_count) in enumerate(dbs[1:], 1):
        prev = f"db{i-1}"
        nodes.append(
            f"\\node[prismabox, right=0.4cm of {prev}] (db{i}) "
            f"{{{db_name}\\\\(\\textbf{{{db_count}}} records)}};"
        )

    # Anchor in centre of db row
    mid = n // 2
    nodes.append(f"\\coordinate (db_anchor) at (db{mid});")

    # Arrows from all db nodes to dedup
    for i in range(n):
        arrows.append(f"\\draw[arrow] (db{i}) -- (dedup);")

    return "\n".join(nodes), "\n".join(arrows)


def _build_r2_reasons(flow: PRISMAFlow) -> str:
    if not flow.r2_exclusion_reasons:
        return ""
    lines = ["\\\\[4pt]\\small"]
    for reason, count in flow.r2_exclusion_reasons.items():
        safe_reason = reason.replace("&", r"\&").replace("%", r"\%")
        lines.append(f"\\quad {safe_reason}: {count}\\\\")
    return "\n  ".join(lines)


def generate_latex(flow: PRISMAFlow) -> str:
    db_nodes, db_arrows = _build_db_nodes(flow)
    r2_reasons_tex = _build_r2_reasons(flow)
    return LATEX_TEMPLATE % {
        "db_nodes":             db_nodes,
        "db_arrows":            db_arrows,
        "r1_total":             flow.r1_total,
        "r1_excluded":         flow.r1_excluded,
        "r1_included":         flow.r1_included,
        "snowball_candidates": flow.snowball_candidates,
        "snowball_excluded":   flow.snowball_excluded,
        "r2_total":             flow.r2_total,
        "r2_excluded":         flow.r2_excluded,
        "r2_reasons_tex":      r2_reasons_tex,
        "final":                flow.final,
    }


# ---------------------------------------------------------------------------
# Charting spreadsheet reader
# ---------------------------------------------------------------------------

STATUS_INCLUDE = {"include", "included", "yes", "y", "1", "keep"}
STATUS_EXCLUDE = {"exclude", "excluded", "no", "n", "0", "reject", "rejected"}

STATUS_VARIANTS = {"status", "decision", "screening decision", "include/exclude",
                   "r1 decision", "r2 decision", "round 1", "round 2"}
STAGE_VARIANTS  = {"stage", "screening stage", "round", "phase"}


def read_charting_counts(path: Path) -> dict[str, int]:
    """
    Try to extract screening counts from a charting spreadsheet.
    Returns a dict with whatever could be inferred.
    """
    if not HAS_PANDAS:
        print("Warning: pandas not installed — charting file will be ignored.", file=sys.stderr)
        return {}

    suffix = path.suffix.lower()
    if suffix in {".xlsx", ".xls"}:
        df = pd.read_excel(path, dtype=str)
    else:
        df = pd.read_csv(path, dtype=str, encoding="utf-8-sig")
    df.columns = [str(c).strip().lower() for c in df.columns]

    counts: dict[str, int] = {}

    # Look for status/stage columns
    status_col = next((c for c in df.columns if c in STATUS_VARIANTS), None)
    stage_col  = next((c for c in df.columns if c in STAGE_VARIANTS), None)

    if status_col:
        status_lower = df[status_col].str.strip().str.lower()
        included = status_lower.isin(STATUS_INCLUDE).sum()
        excluded = status_lower.isin(STATUS_EXCLUDE).sum()
        counts["charting_included"] = int(included)
        counts["charting_excluded"] = int(excluded)
        counts["charting_total"]    = int(included + excluded)
        print(f"From charting file: {included} included, {excluded} excluded")

    if stage_col and status_col:
        for stage in df[stage_col].dropna().unique():
            stage_df = df[df[stage_col].str.strip() == stage]
            n = len(stage_df)
            counts[f"stage_{stage.strip().replace(' ', '_')}"] = n

    if not counts:
        counts["charting_rows"] = len(df)
        print(f"From charting file: {len(df)} total rows (no status column detected)")

    return counts


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_exclusion_reasons(value: str) -> dict[str, int]:
    """Parse 'Reason A:5,Reason B:3' into {'Reason A': 5, 'Reason B': 3}."""
    result: dict[str, int] = {}
    for part in value.split(","):
        part = part.strip()
        if ":" in part:
            reason, _, count_str = part.rpartition(":")
            try:
                result[reason.strip()] = int(count_str.strip())
            except ValueError:
                pass
    return result


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate PRISMA flow counts and generate LaTeX tikz diagram.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )

    # Database counts
    db = parser.add_argument_group("Database search counts")
    db.add_argument("--db-acm",     type=int, default=0, metavar="N")
    db.add_argument("--db-scopus",  type=int, default=0, metavar="N")
    db.add_argument("--db-scholar", type=int, default=0, metavar="N")
    db.add_argument("--db-ieee",    type=int, default=0, metavar="N")
    db.add_argument("--db-wos",     type=int, default=0, metavar="N",
                    help="Web of Science")
    db.add_argument("--db-extra", nargs=2, action="append",
                    metavar=("NAME", "N"),
                    help="Additional database: --db-extra 'PsycINFO' 42")

    # Round 1
    r1 = parser.add_argument_group("Round 1 — title/abstract screening")
    r1.add_argument("--r1-total",    type=int, default=0, metavar="N",
                    help="Records after deduplication entering Round 1.")
    r1.add_argument("--r1-excluded", type=int, default=0, metavar="N")

    # Snowballing
    sb = parser.add_argument_group("Snowballing")
    sb.add_argument("--snowball-candidates", type=int, default=0, metavar="N")
    sb.add_argument("--snowball-excluded",   type=int, default=0, metavar="N")

    # Round 2
    r2 = parser.add_argument_group("Round 2 — full-text screening")
    r2.add_argument("--r2-excluded", type=int, default=0, metavar="N")
    r2.add_argument("--r2-exclusion-reasons", default="", metavar="'Reason:N,...'",
                    help="Comma-separated reason:count pairs, e.g. 'Wrong domain:8,No full text:5'")

    # Final
    parser.add_argument("--final", type=int, default=0, metavar="N",
                        help="Final number of included studies.")

    # Optional charting file
    parser.add_argument("--charting", metavar="FILE",
                        help="Charting spreadsheet (.csv or .xlsx) to infer counts from.")

    # Output
    parser.add_argument("--output", "-o", metavar="FILE",
                        help="Output .tex file path. If omitted, prints LaTeX to stdout.")
    parser.add_argument("--validate-only", action="store_true",
                        help="Only validate counts; do not generate LaTeX.")
    parser.add_argument("--summary", action="store_true",
                        help="Print plain-text summary of the flow.")

    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)

    # Build database counts dict
    db_counts: dict[str, int] = {}
    if args.db_acm:     db_counts["ACM Digital Library"] = args.db_acm
    if args.db_scopus:  db_counts["Scopus"]              = args.db_scopus
    if args.db_scholar: db_counts["Google Scholar"]      = args.db_scholar
    if args.db_ieee:    db_counts["IEEE Xplore"]         = args.db_ieee
    if args.db_wos:     db_counts["Web of Science"]      = args.db_wos
    if args.db_extra:
        for name, n_str in args.db_extra:
            try:
                db_counts[name] = int(n_str)
            except ValueError:
                print(f"Error: --db-extra count must be integer, got '{n_str}'", file=sys.stderr)
                return 1

    # Optionally read charting file
    if args.charting:
        charting_path = Path(args.charting)
        if not charting_path.exists():
            print(f"Error: charting file not found: {charting_path}", file=sys.stderr)
            return 1
        charting_counts = read_charting_counts(charting_path)
        # If final not set but charting has included count, suggest it
        if args.final == 0 and "charting_included" in charting_counts:
            suggested = charting_counts["charting_included"]
            print(f"Suggestion: --final may be {suggested} (from charting file included count)")

    # Parse exclusion reasons
    r2_reasons: dict[str, int] = {}
    if args.r2_exclusion_reasons:
        r2_reasons = parse_exclusion_reasons(args.r2_exclusion_reasons)

    flow = PRISMAFlow(
        db_counts=db_counts,
        r1_total=args.r1_total,
        r1_excluded=args.r1_excluded,
        snowball_candidates=args.snowball_candidates,
        snowball_excluded=args.snowball_excluded,
        r2_excluded=args.r2_excluded,
        r2_exclusion_reasons=r2_reasons,
        final=args.final,
    )

    # Validation
    errors = flow.validate()
    has_errors   = any(m.startswith("ERROR")   for m in errors)
    has_warnings = any(m.startswith("WARNING") for m in errors)

    if errors:
        for msg in errors:
            print(msg, file=sys.stderr if has_errors else sys.stdout)

    if args.summary or args.validate_only:
        print(flow.summary())

    if args.validate_only:
        return 1 if has_errors else 0

    if has_errors:
        print("\nFix the errors above before generating LaTeX.", file=sys.stderr)
        return 1

    # Generate LaTeX
    latex = generate_latex(flow)

    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(latex, encoding="utf-8")
        print(f"LaTeX written to: {out}")
        if has_warnings:
            print("(warnings above — review before submission)")
    else:
        print(latex)

    if not args.summary and not args.validate_only:
        print(flow.summary(), file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
