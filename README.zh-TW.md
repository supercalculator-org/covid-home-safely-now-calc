[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 到 3 分：CHOSEN 風險評分在 4 組閾值引數下拉開 3 分差距

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**同一評分工具，四組可復現引數，跑出 0、2、2、3 的閾值臺階。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Health & Clinical / 医学临床 (`HC`) |
| 二級子類 | Infection & Sepsis / 感染与败血症 (`HC-06`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-02520` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 最大差距 3 分；臨界區與超限區同為 2 分，只有越界邊界進入 critical。

### 完整報告中的高頻問題

- **為什麼 critical 超限區只有 2 分，和 warning 一樣？**
- **0 到 3 分的差距意味著什麼？**
- **越界組 118 歲、呼吸頻率 50.98 是否可用於臨床？**
- **這個評分能替代醫生判斷嗎？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
| --- | --- | --- | ---: | --- | --- |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `age` | number | 45 | years | years |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `respiratory_rate` | number | 18 | breaths/min | breaths/min |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `spo2` | number | 97 | % | % |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `comorbidities_count` | number | 0 | empty | empty |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `altered_mental_status` | select | no | - | - |
| `hc-06-004--hc-2390` | `age_years` | number | 65 | y | y |
| `hc-06-004--hc-2390` | `sex` | select | male | - | - |
| `hc-06-004--hc-2390` | `respiratory_rate` | number | 20 | 次/min | 次/min, 1/min, rpm |
| `hc-06-004--hc-2390` | `systolic_bp` | number | 120 | mmHg | mmHg, kPa |
| `hc-06-004--hc-2390` | `pulse_rate` | number | 80 | 次/min | 次/min, 1/min |
| `hc-06-004--hc-2390` | `temperature_c` | number | 37 | °C | °C, °F |
| `hc-06-004--hc-2390` | `altered_mental_status` | select | 0 | - | - |
| `hc-06-004--hc-2390` | `oxygen_saturation` | number | 96 | % | % |
| `hc-06-004--hc-2390` | `blood_urea_mmol` | number | 5 | mmol/L | mmol/L, mg/dL |
| `hc-06-004--hc-2390` | `sodium_mmol` | number | 140 | mmol/L | mmol/L, mEq/L |
| `hc-06-004--hc-2390` | `glucose_mmol` | number | 5.5 | mmol/L | mmol/L, mg/dL |
| `hc-06-004--hc-2390` | `hematocrit_pct` | number | 40 | % | %, L/L |
| `hc-06-004--hc-2390` | `pleural_effusion` | select | 0 | - | - |
| `hc-06-004--hc-2390` | `nursing_home_resident` | select | 0 | - | - |
| `hc-06-004--hc-2390` | `neoplasm` | select | 0 | - | - |
| `hc-06-004--hc-2390` | `liver_disease` | select | 0 | - | - |
| `hc-06-004--hc-2390` | `congestive_heart_failure` | select | 0 | - | - |
| `hc-06-004--hc-2390` | `cerebrovascular_disease` | select | 0 | - | - |
| `hc-06-004--hc-2390` | `renal_disease` | select | 0 | - | - |
| `hc-06-004--hc-2390` | `urine_leukocyte_esterase` | select | negative | - | - |
| `hc-06-004--hc-2390` | `urine_nitrite` | select | negative | - | - |

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
| --- | --- | --- | ---: | :---: |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `chosen_score` | points | 0 | ✓ |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `risk_level` | category | 0 |  |
| `hc-06-004--hc-2390` | `psi_score` | 分 | 0 | ✓ |
| `hc-06-004--hc-2390` | `psi_class` | 级 | 0 |  |
| `hc-06-004--hc-2390` | `qsofa_score` | 分 | 0 |  |
| `hc-06-004--hc-2390` | `uti_evidence_score` | 分 | 0 |  |
| `hc-06-004--hc-2390` | `sepsis_high_risk` | 1=是 | 0 |  |

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | — |
| `hc-06-004--hc-2390` | — |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[COVID Home Safely Now (CHOSEN) 風險評分 for COVID-19](https://www.supercalculator.top/zh-tw/calc/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682)** — `HC-1682` / `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682`
  - 輸入參數: age (years), respiratory_rate (breaths/min), spo2 (%), comorbidities_count (empty), altered_mental_status (-)
  - 輸出結果: chosen_score (points), risk_level (category)
  - 標準依據: `REF-HC-06` · 原始碼: `src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.js`, `src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.py`
- **[尿路感染 · PSI 嚴重指數與 qSOFA 膿毒症篩查計算器](https://www.supercalculator.top/zh-tw/calc/hc-06-004--hc-2390)** — `HC-2390` / `hc-06-004--hc-2390`
  - 輸入參數: age_years (y), sex (-), respiratory_rate (次/min), systolic_bp (mmHg), pulse_rate (次/min), temperature_c (°C), altered_mental_status (-), oxygen_saturation (%), blood_urea_mmol (mmol/L), sodium_mmol (mmol/L), glucose_mmol (mmol/L), hematocrit_pct (%), pleural_effusion (-), nursing_home_resident (-), neoplasm (-), liver_disease (-), congestive_heart_failure (-), cerebrovascular_disease (-), renal_disease (-), urine_leukocyte_esterase (-), urine_nitrite (-)
  - 輸出結果: psi_score (分), psi_class (级), qsofa_score (分), uti_evidence_score (分), sepsis_high_risk (1=是)
  - 標準依據: `REF-HC-06` · 原始碼: `src/hc-06-004--hc-2390.js`, `src/hc-06-004--hc-2390.py`

## 儲存庫結構

```text
0-to-3-points-chosen-risk-score-shows-a-point-threshold-spread/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/covid-chosen-risk-score-threshold-comparison](https://www.supercalculator.top/zh-tw/insights/covid-chosen-risk-score-threshold-comparison)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.js"); console.log(calculate({"age":35,"respiratory_rate":16,"spo2":98,"comorbidities_count":0,"altered_mental_status":"no"}, {"age":"years","respiratory_rate":"breaths/min","spo2":"%","comorbidities_count":"empty"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.py'); print(m['calculate']({'age': 35, 'respiratory_rate': 16, 'spo2': 98, 'comorbidities_count': 0, 'altered_mental_status': 'no'}, {'age': 'years', 'respiratory_rate': 'breaths/min', 'spo2': '%', 'comorbidities_count': 'empty'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
