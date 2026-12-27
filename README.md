# Growth & Product Analytics Platform

**Activation, Retention, Churn, and Experimentation Analytics**

An end-to-end analytics project that models 1.4M+ product events, defines core growth KPIs, runs a statistically rigorous A/B test, and delivers an interactive Streamlit dashboard — all in SQL and Python.

---

## Executive Summary (Growth Insights)

- **Biggest Funnel Bottleneck:** 33% drop-off between invite/intent step and first core action — prime target for onboarding/UX friction removal.
- **Retention & Channel Signal:** Referral drives the strongest conversion; cohort retention and churn-risk scoring isolate where early engagement predicts repeat usage.
- **Recommended Action:** Prioritize targeted A/B experiments at the highest drop-off step and pair D7/D30 retention with guardrail metrics before scaling acquisition spend.

> **Marketplace / Logistics Framing:** See [`docs/logistics_event_mapping.md`](docs/logistics_event_mapping.md) for how this funnel, cohort, churn, and experimentation framework maps to on-demand last-mile delivery (e.g., Porter-style growth workflows).

---

## Business Problem

Growth teams often have strong top-of-funnel volume but uneven activation, repeat usage, or monetization. Leadership needs answers to five questions:

1. Which users activate?
2. Which onboarding/funnel steps cause the biggest drop-off?
3. Which behaviors predict conversion?
4. Did the new onboarding/flow experiment improve activation?
5. Which accounts are at risk of churning?

## Key Findings

| Finding | Detail |
| --- | --- |
| Funnel bottleneck | 33% drop-off between invite/intent step and first core action |
| Overall conversion | 15.7% of signups reach paid |
| Experiment lift | New onboarding flow lifts activation by **3.2%** (p < 0.001) |
| Churn risk | Logistic regression identifies at-risk accounts by recency and engagement depth |
| Best channel | Referral converts at the highest rate |

## Tech Stack

| Layer | Tool |
| --- | --- |
| Data generation | Python (NumPy, Faker) |
| SQL modeling | DuckDB (staging views + analytical marts) |
| Analysis | pandas, statsmodels, scikit-learn |
| Dashboard | Streamlit + Plotly |
| Data quality | Custom Python pre-mart validation gate (`python/src/validate_data.py`) |
| Documentation | Sphinx (reStructuredText) + Markdown notes |
| Environment | `venv` (Windows) / `pyenv` + hatchling |

## Architecture

```text
Synthetic Data (Parquet)
    ↓  generate_data.py
DuckDB SQL Staging Views
    ↓  stg_*.sql
Pre-Mart Data Quality Gate
    ↓  python/src/validate_data.py (row counts, duplicates, key nulls, bounds)
DuckDB SQL Mart Tables
    ↓  mart_*.sql → Parquet exports
Python Analysis
    ↓  analysis.py (funnel, cohort, A/B test, churn)
Streamlit Dashboard
    └  4 interactive pages (`streamlit_app/app.py`)

    