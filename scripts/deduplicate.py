#!/usr/bin/env python3
"""
deduplicate.py — Scoping Review Deduplication Tool
====================================================
Merges records exported from multiple databases (ACM, Scopus, Google Scholar,
or any CSV/Excel source) and removes duplicates based on DOI and title similarity.

Usage
-----
    python deduplicate.py --inputs acm.csv scopus.csv scholar.csv --output deduped.csv
    python deduplicate.py --inputs acm.xlsx scopus.xlsx --output deduped.xlsx --sources ACM Scopus
    python deduplicate.py --inputs records.csv --output deduped.csv --report

Input format
------------
Each input file must have at minimum a title column. DOI and year columns are
used for more accurate deduplication when present. Column names are detected
automatically (case-insensitive).

Recognised column name variants:
  title   : Title, title, TITLE, Paper Title, Article Title
  doi     : DOI, doi, Digital Object Identifier
  year    : Year, year, Publication Year, PY
  authors : Authors, Author, authors, AU
  venue   : Source, Source Title, Journal, Publication, Venue

Output
------
A single merged CSV or Excel file with a `source_db` column indicating which
database(s) each record came from, and a `duplicate_of` column where applicable.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

# ---------------------------------------------------------------------------
# Optional dependency handling
# ---------------------------------------------------------------------------

try:
    import pandas as pd
except ImportError:
    print("Error: pandas is required. Run: pip install pandas openpyxl", file=sys.stderr)
    sys.exit(1)

try:
    from rapidfuzz import fuzz  # type: ignore
    HAS_RAPIDFUZZ = True
except ImportError:
    HAS_RAPIDFUZZ = False


# ---------------------------------------------------------------------------
# Column name normalisation
# ---------------------------------------------------------------------------

TITLE_VARIANTS   = {"title", "paper title", "article title", "document title"}
DOI_VARIANTS     = {"doi", "digital object identifier", "doi/url"}
YEAR_VARIANTS    = {"year", "publication year", "py", "pub year", "year published"}
AUTHORS_VARIANTS = {"authors", "author", "au", "author names"}
VENUE_VARIANTS   = {"source", "source title", "journal", "publication", "venue",
                    "conference", "booktitle", "series"}
ABSTRACT_VARIANTS = {"abstract", "description", "summary"}


def find_column(df: pd.DataFrame, variants: set[str]) -> str | None:
    """Return the first column name matching any variant (case-insensitive)."""
    for col in df.columns:
        if col.strip().lower() in variants:
            return col
    return None


def normalise_title(title: Any) -> str:
    """Lowercase, strip punctuation and extra whitespace."""
    if pd.isna(title):
        return ""
    text = str(title).lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def normalise_doi(doi: Any) -> str:
    """Strip DOI URL prefix and lowercase."""
    if pd.isna(doi):
        return ""
    text = str(doi).strip().lower()
    text = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", text)
    return text.strip()


# ---------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------

def load_file(path: Path, source_label: str) -> pd.DataFrame:
    """Load a CSV or Excel file into a DataFrame with normalised column names."""
    suffix = path.suffix.lower()
    if suffix in {".xlsx", ".xls"}:
        df = pd.read_excel(path, dtype=str)
    elif suffix == ".csv":
        df = pd.read_csv(path, dtype=str, encoding="utf-8-sig")
    else:
        raise ValueError(f"Unsupported file format: {suffix}. Use .csv or .xlsx")

    df.columns = [str(c).strip() for c in df.columns]
    df["source_db"] = source_label
    return df


def standardise_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Add canonical columns (title_norm, doi_norm) used for deduplication."""
    title_col   = find_column(df, TITLE_VARIANTS)
    doi_col     = find_column(df, DOI_VARIANTS)
    year_col    = find_column(df, YEAR_VARIANTS)
    authors_col = find_column(df, AUTHORS_VARIANTS)
    venue_col   = find_column(df, VENUE_VARIANTS)

    if title_col is None:
        raise ValueError(
            f"No title column found. Columns present: {list(df.columns)}\n"
            f"Expected one of: {sorted(TITLE_VARIANTS)}"
        )

    df = df.copy()
    df["_title_col"]   = title_col
    df["_title"]       = df[title_col].fillna("")
    df["_title_norm"]  = df["_title"].apply(normalise_title)
    df["_doi_norm"]    = df[doi_col].apply(normalise_doi) if doi_col else ""
    df["_year"]        = df[year_col].fillna("") if year_col else ""
    df["_authors"]     = df[authors_col].fillna("") if authors_col else ""
    df["_venue"]       = df[venue_col].fillna("") if venue_col else ""

    return df


# ---------------------------------------------------------------------------
# Deduplication
# ---------------------------------------------------------------------------

FUZZY_THRESHOLD = 92  # title similarity threshold (0–100)


def titles_match(a: str, b: str) -> bool:
    """Return True if two normalised titles are considered the same record."""
    if not a or not b:
        return False
    if a == b:
        return True
    if HAS_RAPIDFUZZ:
        score = fuzz.token_sort_ratio(a, b)
        return score >= FUZZY_THRESHOLD
    # Fallback: exact match only
    return a == b


def deduplicate(df: pd.DataFrame) -> pd.DataFrame:
    """
    Mark duplicate rows. A record is a duplicate if:
      1. It has the same non-empty DOI as an earlier record, OR
      2. Its title is sufficiently similar to an earlier record.

    The first occurrence is kept; duplicates receive a `duplicate_of` index value.
    """
    df = df.copy()
    df["duplicate_of"] = pd.NA

    seen_dois:   dict[str, int] = {}   # doi_norm -> first row index
    seen_titles: dict[str, int] = {}   # title_norm -> first row index

    for idx, row in df.iterrows():
        doi   = row["_doi_norm"]
        title = row["_title_norm"]

        # --- DOI match ---
        if doi:
            if doi in seen_dois:
                df.at[idx, "duplicate_of"] = seen_dois[doi]
                continue
            seen_dois[doi] = idx  # type: ignore[assignment]

        # --- Title match ---
        if title:
            matched = False
            for seen_title, seen_idx in seen_titles.items():
                if titles_match(title, seen_title):
                    df.at[idx, "duplicate_of"] = seen_idx
                    matched = True
                    break
            if not matched:
                seen_titles[title] = idx  # type: ignore[assignment]
        # If no title, keep the record (cannot deduplicate safely)

    return df


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------

def print_report(merged: pd.DataFrame, kept: pd.DataFrame, removed: pd.DataFrame) -> None:
    sources = merged["source_db"].value_counts()
    print("\n=== Deduplication Report ===")
    print(f"\nInput records per database:")
    for src, count in sources.items():
        print(f"  {src}: {count}")
    print(f"\nTotal input records : {len(merged)}")
    print(f"Duplicates removed  : {len(removed)}")
    print(f"Unique records kept : {len(kept)}")

    if not HAS_RAPIDFUZZ:
        print(
            "\nNote: rapidfuzz not installed — using exact title matching only.\n"
            "For fuzzy matching: pip install rapidfuzz"
        )

    if len(removed):
        print(f"\nTop duplicate sources:")
        dup_sources = merged.loc[removed.index, "source_db"].value_counts().head(5)
        for src, count in dup_sources.items():
            print(f"  {src}: {count} duplicates")


def save_output(df: pd.DataFrame, path: Path, private_cols: list[str]) -> None:
    """Save to CSV or Excel, dropping internal helper columns."""
    export = df.drop(columns=[c for c in private_cols if c in df.columns])
    if path.suffix.lower() in {".xlsx", ".xls"}:
        export.to_excel(path, index=False)
    else:
        export.to_csv(path, index=False, encoding="utf-8-sig")
    print(f"\nOutput saved to: {path}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Merge and deduplicate scoping review records from multiple databases.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--inputs", "-i", nargs="+", required=True,
        help="Input files (CSV or Excel). Repeat for multiple databases.",
    )
    parser.add_argument(
        "--output", "-o", required=True,
        help="Output file path (.csv or .xlsx).",
    )
    parser.add_argument(
        "--sources", "-s", nargs="+",
        help="Source labels matching --inputs order (e.g. ACM Scopus Scholar). "
             "Defaults to filenames.",
    )
    parser.add_argument(
        "--threshold", type=int, default=FUZZY_THRESHOLD,
        help=f"Fuzzy title match threshold 0–100 (default: {FUZZY_THRESHOLD}). "
             "Only used if rapidfuzz is installed.",
    )
    parser.add_argument(
        "--report", "-r", action="store_true",
        help="Print a deduplication summary report.",
    )
    parser.add_argument(
        "--keep-duplicates-file",
        help="Optional path to save the removed duplicates as a separate file.",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)

    global FUZZY_THRESHOLD
    FUZZY_THRESHOLD = args.threshold

    input_paths = [Path(p) for p in args.inputs]
    for p in input_paths:
        if not p.exists():
            print(f"Error: input file not found: {p}", file=sys.stderr)
            return 1

    # Determine source labels
    if args.sources:
        if len(args.sources) != len(input_paths):
            print(
                f"Error: --sources count ({len(args.sources)}) must match "
                f"--inputs count ({len(input_paths)})",
                file=sys.stderr,
            )
            return 1
        labels = args.sources
    else:
        labels = [p.stem for p in input_paths]

    # Load and merge
    frames: list[pd.DataFrame] = []
    for path, label in zip(input_paths, labels):
        try:
            df = load_file(path, label)
            df = standardise_columns(df)
            frames.append(df)
            print(f"Loaded {len(df):>5} records from {label} ({path.name})")
        except Exception as exc:
            print(f"Error loading {path}: {exc}", file=sys.stderr)
            return 1

    merged = pd.concat(frames, ignore_index=True)

    # Deduplicate
    merged = deduplicate(merged)
    kept    = merged[merged["duplicate_of"].isna()].copy()
    removed = merged[merged["duplicate_of"].notna()].copy()

    if args.report:
        print_report(merged, kept, removed)

    # Private helper columns to drop from output
    private = ["_title_col", "_title_norm", "_doi_norm", "_year", "_authors", "_venue", "_title"]

    # Save outputs
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    save_output(kept, output_path, private)

    if args.keep_duplicates_file:
        dup_path = Path(args.keep_duplicates_file)
        save_output(removed, dup_path, private)
        print(f"Duplicates saved to: {dup_path}")

    print(f"\nSummary: {len(merged)} input → {len(removed)} duplicates removed → {len(kept)} unique records")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
