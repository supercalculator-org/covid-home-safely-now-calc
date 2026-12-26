[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 到 3 分：CHOSEN 风险评分在 4 组阈值参数下拉开 3 分差距

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**同一评分工具，四组可复现参数，跑出 0、2、2、3 的阈值台阶。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Health & Clinical / 医学临床 (`HC`) |
| 二级子类 | Infection & Sepsis / 感染与败血症 (`HC-06`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-02520` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> 最大差距 3 分；临界区与超限区同为 2 分，只有越界边界进入 critical。

### 完整报告中的高频问题

- **为什么 critical 超限区只有 2 分，和 warning 一样？**
- **0 到 3 分的差距意味着什么？**
- **越界组 118 岁、呼吸频率 50.98 是否可用于临床？**
- **这个评分能替代医生判断吗？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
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

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
| --- | --- | --- | ---: | :---: |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `chosen_score` | points | 0 | ✓ |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `risk_level` | category | 0 |  |
| `hc-06-004--hc-2390` | `psi_score` | 分 | 0 | ✓ |
| `hc-06-004--hc-2390` | `psi_class` | 级 | 0 |  |
| `hc-06-004--hc-2390` | `qsofa_score` | 分 | 0 |  |
| `hc-06-004--hc-2390` | `uti_evidence_score` | 分 | 0 |  |
| `hc-06-004--hc-2390` | `sepsis_high_risk` | 1=是 | 0 |  |

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | — |
| `hc-06-004--hc-2390` | — |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[COVID Home Safely Now (CHOSEN) 风险评分 for COVID-19](https://www.supercalculator.top/zh-cn/calc/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682)** — `HC-1682` / `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682`
  - 输入参数: age (years), respiratory_rate (breaths/min), spo2 (%), comorbidities_count (empty), altered_mental_status (-)
  - 输出结果: chosen_score (points), risk_level (category)
  - 标准依据: `REF-HC-06` · 源码: `src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.js`, `src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.py`
- **[尿路感染 · PSI 严重指数与 qSOFA 脓毒症筛查计算器](https://www.supercalculator.top/zh-cn/calc/hc-06-004--hc-2390)** — `HC-2390` / `hc-06-004--hc-2390`
  - 输入参数: age_years (y), sex (-), respiratory_rate (次/min), systolic_bp (mmHg), pulse_rate (次/min), temperature_c (°C), altered_mental_status (-), oxygen_saturation (%), blood_urea_mmol (mmol/L), sodium_mmol (mmol/L), glucose_mmol (mmol/L), hematocrit_pct (%), pleural_effusion (-), nursing_home_resident (-), neoplasm (-), liver_disease (-), congestive_heart_failure (-), cerebrovascular_disease (-), renal_disease (-), urine_leukocyte_esterase (-), urine_nitrite (-)
  - 输出结果: psi_score (分), psi_class (级), qsofa_score (分), uti_evidence_score (分), sepsis_high_risk (1=是)
  - 标准依据: `REF-HC-06` · 源码: `src/hc-06-004--hc-2390.js`, `src/hc-06-004--hc-2390.py`

## 仓库结构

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

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/covid-chosen-risk-score-threshold-comparison](https://www.supercalculator.top/zh-cn/insights/covid-chosen-risk-score-threshold-comparison)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.js"); console.log(calculate({"age":35,"respiratory_rate":16,"spo2":98,"comorbidities_count":0,"altered_mental_status":"no"}, {"age":"years","respiratory_rate":"breaths/min","spo2":"%","comorbidities_count":"empty"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.py'); print(m['calculate']({'age': 35, 'respiratory_rate': 16, 'spo2': 98, 'comorbidities_count': 0, 'altered_mental_status': 'no'}, {'age': 'years', 'respiratory_rate': 'breaths/min', 'spo2': '%', 'comorbidities_count': 'empty'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
