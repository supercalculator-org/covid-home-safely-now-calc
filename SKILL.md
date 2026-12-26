---
name: 0-to-3-points-chosen-risk-score-shows-a-point-threshold-spread
description: 'Data comparison report: 0 to 3 Points: CHOSEN Risk Score Shows a 3-Point Threshold Spread Across 4 Runs. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0 to 3 Points: CHOSEN Risk Score Shows a 3-Point Threshold Spread Across 4 Runs'
  - 'CHOSEN risk score'
  - 'COVID-19 home safety'
  - 'threshold comparison'
  - 'infection and sepsis'
  - 'clinical score data'
  - 'covid-home-safely-now-chosen-risk-score-covid-19--hc-1682'
  - 'hc-06-004--hc-2390'
---

# 0 to 3 Points: CHOSEN Risk Score Shows a 3-Point Threshold Spread Across 4 Runs

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

One risk score, four reproducible parameter sets, and a threshold staircase of 0, 2, 2 and 3 points.

Domain: **Health & Clinical / 医学临床** (`HC`), sub-category `HC-06` (Infection & Sepsis). Article `TRD-02520`, key `covid-chosen-risk-score-threshold-comparison`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `HC-1682` — COVID Home Safely Now (CHOSEN) Risk Score for COVID-19

- Slug: `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` · Site: https://www.supercalculator.top/calc/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682 · Standard: `REF-HC-06`
- Source: `src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.js` / `src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.py`
- Inputs:
  - `age` (number, default `45`, unit `years`, allowed: years)
  - `respiratory_rate` (number, default `18`, unit `breaths/min`, allowed: breaths/min)
  - `spo2` (number, default `97`, unit `%`, allowed: %)
  - `comorbidities_count` (number, default `0`, unit `empty`, allowed: empty)
  - `altered_mental_status` (select, default `no`, unit `-`, allowed: -)
- Outputs:
  - `chosen_score` (unit `points`, precision 0, PRIMARY)
  - `risk_level` (unit `category`, precision 0)

### `HC-2390` — Urinary Tract Infection · PSI Severity Index & qSOFA Sepsis Screening Calculator

- Slug: `hc-06-004--hc-2390` · Site: https://www.supercalculator.top/calc/hc-06-004--hc-2390 · Standard: `REF-HC-06`
- Source: `src/hc-06-004--hc-2390.js` / `src/hc-06-004--hc-2390.py`
- Inputs:
  - `age_years` (number, default `65`, unit `y`, allowed: y)
  - `sex` (select, default `male`, unit `-`, allowed: -)
  - `respiratory_rate` (number, default `20`, unit `次/min`, allowed: 次/min / 1/min / rpm)
  - `systolic_bp` (number, default `120`, unit `mmHg`, allowed: mmHg / kPa)
  - `pulse_rate` (number, default `80`, unit `次/min`, allowed: 次/min / 1/min)
  - `temperature_c` (number, default `37`, unit `°C`, allowed: °C / °F)
  - `altered_mental_status` (select, default `0`, unit `-`, allowed: -)
  - `oxygen_saturation` (number, default `96`, unit `%`, allowed: %)
  - `blood_urea_mmol` (number, default `5`, unit `mmol/L`, allowed: mmol/L / mg/dL)
  - `sodium_mmol` (number, default `140`, unit `mmol/L`, allowed: mmol/L / mEq/L)
  - `glucose_mmol` (number, default `5.5`, unit `mmol/L`, allowed: mmol/L / mg/dL)
  - `hematocrit_pct` (number, default `40`, unit `%`, allowed: % / L/L)
  - `pleural_effusion` (select, default `0`, unit `-`, allowed: -)
  - `nursing_home_resident` (select, default `0`, unit `-`, allowed: -)
  - `neoplasm` (select, default `0`, unit `-`, allowed: -)
  - `liver_disease` (select, default `0`, unit `-`, allowed: -)
  - `congestive_heart_failure` (select, default `0`, unit `-`, allowed: -)
  - `cerebrovascular_disease` (select, default `0`, unit `-`, allowed: -)
  - `renal_disease` (select, default `0`, unit `-`, allowed: -)
  - `urine_leukocyte_esterase` (select, default `negative`, unit `-`, allowed: -)
  - `urine_nitrite` (select, default `negative`, unit `-`, allowed: -)
- Outputs:
  - `psi_score` (unit `分`, precision 0, PRIMARY)
  - `psi_class` (unit `级`, precision 0)
  - `qsofa_score` (unit `分`, precision 0)
  - `uti_evidence_score` (unit `分`, precision 0)
  - `sepsis_high_risk` (unit `1=是`, precision 0)

## When to use

- Answering quantitative questions in Health & Clinical / Infection & Sepsis, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.js"); console.log(calculate({"age":35,"respiratory_rate":16,"spo2":98,"comorbidities_count":0,"altered_mental_status":"no"}, {"age":"years","respiratory_rate":"breaths/min","spo2":"%","comorbidities_count":"empty"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.py'); print(m['calculate']({'age': 35, 'respiratory_rate': 16, 'spo2': 98, 'comorbidities_count': 0, 'altered_mental_status': 'no'}, {'age': 'years', 'respiratory_rate': 'breaths/min', 'spo2': '%', 'comorbidities_count': 'empty'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/covid-chosen-risk-score-threshold-comparison
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
