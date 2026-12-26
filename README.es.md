[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# De 0 a 3 puntos: CHOSEN muestra una brecha de umbral de 3 puntos en 4 corridas

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**Un mismo score, cuatro conjuntos reproducibles y una escalera de umbral de 0, 2, 2 y 3 puntos.**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | Health & Clinical / 医学临床 (`HC`) |
| Subcategoría | Infection & Sepsis / 感染与败血症 (`HC-06`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-02520` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> La brecha máxima es de 3 puntos; warning y critical empatan en 2, y solo la frontera llega a critical.

### Preguntas respondidas en el informe completo

- **¿Por qué el grupo crítico solo obtiene 2 puntos, igual que warning?**
- **¿Qué significa la brecha de 0 a 3?**
- **¿El caso frontera de 118 años y 50,98 respiraciones/min es clínicamente usable?**
- **¿Este score reemplaza el juicio clínico?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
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

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
| --- | --- | --- | ---: | :---: |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `chosen_score` | points | 0 | ✓ |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `risk_level` | category | 0 |  |
| `hc-06-004--hc-2390` | `psi_score` | 分 | 0 | ✓ |
| `hc-06-004--hc-2390` | `psi_class` | 级 | 0 |  |
| `hc-06-004--hc-2390` | `qsofa_score` | 分 | 0 |  |
| `hc-06-004--hc-2390` | `uti_evidence_score` | 分 | 0 |  |
| `hc-06-004--hc-2390` | `sepsis_high_risk` | 1=是 | 0 |  |

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | — |
| `hc-06-004--hc-2390` | — |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[Puntuación de Riesgo COVID Home Safely Now (CHOSEN) para COVID-19](https://www.supercalculator.top/es/calc/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682)** — `HC-1682` / `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682`
  - Entradas: age (years), respiratory_rate (breaths/min), spo2 (%), comorbidities_count (empty), altered_mental_status (-)
  - Salidas: chosen_score (points), risk_level (category)
  - Referencia normativa: `REF-HC-06` · Código fuente: `src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.js`, `src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.py`
- **[Infección urinaria · Índice de gravedad PSI y cribado de sepsis qSOFA](https://www.supercalculator.top/es/calc/hc-06-004--hc-2390)** — `HC-2390` / `hc-06-004--hc-2390`
  - Entradas: age_years (y), sex (-), respiratory_rate (次/min), systolic_bp (mmHg), pulse_rate (次/min), temperature_c (°C), altered_mental_status (-), oxygen_saturation (%), blood_urea_mmol (mmol/L), sodium_mmol (mmol/L), glucose_mmol (mmol/L), hematocrit_pct (%), pleural_effusion (-), nursing_home_resident (-), neoplasm (-), liver_disease (-), congestive_heart_failure (-), cerebrovascular_disease (-), renal_disease (-), urine_leukocyte_esterase (-), urine_nitrite (-)
  - Salidas: psi_score (分), psi_class (级), qsofa_score (分), uti_evidence_score (分), sepsis_high_risk (1=是)
  - Referencia normativa: `REF-HC-06` · Código fuente: `src/hc-06-004--hc-2390.js`, `src/hc-06-004--hc-2390.py`

## Estructura del repositorio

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

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/covid-chosen-risk-score-threshold-comparison](https://www.supercalculator.top/es/insights/covid-chosen-risk-score-threshold-comparison)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.js"); console.log(calculate({"age":35,"respiratory_rate":16,"spo2":98,"comorbidities_count":0,"altered_mental_status":"no"}, {"age":"years","respiratory_rate":"breaths/min","spo2":"%","comorbidities_count":"empty"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.py'); print(m['calculate']({'age': 35, 'respiratory_rate': 16, 'spo2': 98, 'comorbidities_count': 0, 'altered_mental_status': 'no'}, {'age': 'years', 'respiratory_rate': 'breaths/min', 'spo2': '%', 'comorbidities_count': 'empty'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
