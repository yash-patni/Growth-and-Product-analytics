from __future__ import annotations

import argparse
from pathlib import Path
import sys
import pandas as pd


def load_table(path: Path) -> pd.DataFrame:
    if path.suffix.lower() == ".parquet":
        return pd.read_parquet(path)
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    raise ValueError(f"Unsupported file format: {path}")


def validate_file(path: Path) -> list[str]:
    issues: list[str] = []
    df = load_table(path)

    if df.empty:
        return [f"[FAIL] {path}: table is empty (0 rows)"]

    # 1. Duplicate check on common event/entity ID columns if present
    id_candidates = [c for c in ("event_id", "id", "transaction_id") if c in df.columns]
    for col in id_candidates:
        dups = int(df[col].duplicated().sum())
        if dups > 0:
            issues.append(f"[WARN] {path}: {dups} duplicate values in '{col}'")

    # 2. High-null check on required keys / creation timestamps only
    lifecycle_optional = {
        "trial_start_date",
        "paid_start_date",
        "cancel_date",
        "churned_at",
        "ended_at",
    }
    for col in df.columns:
        if col in lifecycle_optional:
            continue
        null_rate = float(df[col].isna().mean())
        if col.endswith("_id") or col in {"event_time", "created_at", "signup_date"}:
            if null_rate > 0.05:
                issues.append(f"[FAIL] {path}: null rate {null_rate:.1%} exceeds 5% in '{col}'")

    # 3. Non-negative bounds for monetary/duration/count columns
    numeric_cols = df.select_dtypes(include="number").columns
    for col in numeric_cols:
        if any(
            k in col.lower()
            for k in ("amount", "revenue", "price", "fare", "duration", "count", "seconds")
        ):
            neg_count = int((df[col] < 0).sum())
            if neg_count > 0:
                issues.append(f"[FAIL] {path}: {neg_count} negative values in '{col}'")

    print(f"[OK] {path}: {len(df):,} rows, {len(df.columns)} columns")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Pre-mart data quality validation gate.")
    parser.add_argument(
        "--paths",
        nargs="+",
        default=["data/raw", "data/processed"],
        help="Files or directories to validate",
    )
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures")
    args = parser.parse_args()

    targets: list[Path] = []
    for raw in args.paths:
        p = Path(raw)
        if not p.exists():
            continue
        if p.is_file():
            targets.append(p)
        else:
            targets.extend(sorted(p.rglob("*.parquet")))

    if not targets:
        print("[WARN] No Parquet files found to validate.")
        return 0

    all_issues: list[str] = []
    for target in targets:
        all_issues.extend(validate_file(target))

    for issue in all_issues:
        print(issue)

    has_fail = any(i.startswith("[FAIL]") for i in all_issues)
    has_warn = any(i.startswith("[WARN]") for i in all_issues)

    if has_fail or (args.strict and has_warn):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())