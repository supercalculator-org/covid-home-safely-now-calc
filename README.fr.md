[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# De 0 à 3 points : le score CHOSEN révèle un écart de seuil de 3 points sur 4 jeux

[![Domain](https://img.shields.io/badge/domain-Health-%26-Clinical-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-HC-06-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Un même score, quatre jeux reproductibles, et un escalier de seuil à 0, 2, 2 et 3 points.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Health & Clinical / 医学临床 (`HC`) |
| Sous-catégorie | Infection & Sepsis / 感染与败血症 (`HC-06`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-02520` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> L'écart maximal est de 3 points ; warning et critical se rejoignent à 2, seule la frontière atteint critical.

### Questions traitées dans le rapport complet

- **Pourquoi le groupe critique ne marque-t-il que 2 points, comme warning ?**
- **Que signifie l'écart de 0 à 3 ?**
- **Le cas frontière à 118 ans et 50,98 respirations/min est-il cliniquement utilisable ?**
- **Ce score remplace-t-il le jugement clinique ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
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

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
| --- | --- | --- | ---: | :---: |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `chosen_score` | points | 0 | ✓ |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | `risk_level` | category | 0 |  |
| `hc-06-004--hc-2390` | `psi_score` | 分 | 0 | ✓ |
| `hc-06-004--hc-2390` | `psi_class` | 级 | 0 |  |
| `hc-06-004--hc-2390` | `qsofa_score` | 分 | 0 |  |
| `hc-06-004--hc-2390` | `uti_evidence_score` | 分 | 0 |  |
| `hc-06-004--hc-2390` | `sepsis_high_risk` | 1=是 | 0 |  |

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682` | — |
| `hc-06-004--hc-2390` | — |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Score de Risque COVID Home Safely Now (CHOSEN) pour le COVID-19](https://www.supercalculator.top/fr/calc/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682)** — `HC-1682` / `covid-home-safely-now-chosen-risk-score-covid-19--hc-1682`
  - Entrées: age (years), respiratory_rate (breaths/min), spo2 (%), comorbidities_count (empty), altered_mental_status (-)
  - Sorties: chosen_score (points), risk_level (category)
  - Référence normative: `REF-HC-06` · Source: `src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.js`, `src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.py`
- **[Infection urinaire · Indice de gravité PSI et dépistage qSOFA du sepsis](https://www.supercalculator.top/fr/calc/hc-06-004--hc-2390)** — `HC-2390` / `hc-06-004--hc-2390`
  - Entrées: age_years (y), sex (-), respiratory_rate (次/min), systolic_bp (mmHg), pulse_rate (次/min), temperature_c (°C), altered_mental_status (-), oxygen_saturation (%), blood_urea_mmol (mmol/L), sodium_mmol (mmol/L), glucose_mmol (mmol/L), hematocrit_pct (%), pleural_effusion (-), nursing_home_resident (-), neoplasm (-), liver_disease (-), congestive_heart_failure (-), cerebrovascular_disease (-), renal_disease (-), urine_leukocyte_esterase (-), urine_nitrite (-)
  - Sorties: psi_score (分), psi_class (级), qsofa_score (分), uti_evidence_score (分), sepsis_high_risk (1=是)
  - Référence normative: `REF-HC-06` · Source: `src/hc-06-004--hc-2390.js`, `src/hc-06-004--hc-2390.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/covid-chosen-risk-score-threshold-comparison](https://www.supercalculator.top/fr/insights/covid-chosen-risk-score-threshold-comparison)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.js"); console.log(calculate({"age":35,"respiratory_rate":16,"spo2":98,"comorbidities_count":0,"altered_mental_status":"no"}, {"age":"years","respiratory_rate":"breaths/min","spo2":"%","comorbidities_count":"empty"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682.py'); print(m['calculate']({'age': 35, 'respiratory_rate': 16, 'spo2': 98, 'comorbidities_count': 0, 'altered_mental_status': 'no'}, {'age': 'years', 'respiratory_rate': 'breaths/min', 'spo2': '%', 'comorbidities_count': 'empty'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
