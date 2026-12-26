# Auto-exported from items_workspaces/HC-1682.json -> implementation.python_code
# Calculator HC-1682 | slug covid-home-safely-now-chosen-risk-score-covid-19--hc-1682 | https://www.supercalculator.top/calc/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682
# Standard ref: REF-HC-06
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    steps = []
    triggered_threshold_index = -1
    status = 'safe'

    age = float(inputs.get('age', 45))
    respiratory_rate = float(inputs.get('respiratory_rate', 18))
    spo2 = float(inputs.get('spo2', 97))
    comorbidities_count = float(inputs.get('comorbidities_count', 0))
    altered_mental_status = str(inputs.get('altered_mental_status', 'no'))

    if math.isnan(age) or math.isnan(respiratory_rate) or math.isnan(spo2) or math.isnan(comorbidities_count):
        return {
            'outputs': {'chosen_score': 0, 'risk_level': 'invalid'},
            'steps': [],
            'status': 'critical',
            'triggered_threshold_index': -1
        }

    score = 0

    age_point = 1 if age >= 65 else 0
    score += age_point
    steps.append({
        'step_no': 1,
        'key': 'age_point',
        'formula': 'age >= 65 ? 1 : 0',
        'substituted': f'age={age}',
        'value': age_point,
        'unit': 'points'
    })

    rr_point = 1 if respiratory_rate >= 22 else 0
    score += rr_point
    steps.append({
        'step_no': 2,
        'key': 'rr_point',
        'formula': 'respiratory_rate >= 22 ? 1 : 0',
        'substituted': f'respiratory_rate={respiratory_rate}',
        'value': rr_point,
        'unit': 'points'
    })

    spo2_point = 1 if spo2 < 94 else 0
    score += spo2_point
    steps.append({
        'step_no': 3,
        'key': 'spo2_point',
        'formula': 'spo2 < 94 ? 1 : 0',
        'substituted': f'spo2={spo2}',
        'value': spo2_point,
        'unit': 'points'
    })

    comorbid_point = 1 if comorbidities_count >= 2 else 0
    score += comorbid_point
    steps.append({
        'step_no': 4,
        'key': 'comorbid_point',
        'formula': 'comorbidities_count >= 2 ? 1 : 0',
        'substituted': f'comorbidities_count={comorbidities_count}',
        'value': comorbid_point,
        'unit': 'points'
    })

    ams_point = 1 if altered_mental_status == 'yes' else 0
    score += ams_point
    steps.append({
        'step_no': 5,
        'key': 'ams_point',
        'formula': "altered_mental_status == 'yes' ? 1 : 0",
        'substituted': f"altered_mental_status='{altered_mental_status}'",
        'value': ams_point,
        'unit': 'points'
    })

    steps.append({
        'step_no': 6,
        'key': 'chosen_score',
        'formula': 'sum of all points',
        'substituted': f'{age_point}+{rr_point}+{spo2_point}+{comorbid_point}+{ams_point}',
        'value': score,
        'unit': 'points'
    })

    if score >= 3:
        risk_level = 'high'
        status = 'critical'
        triggered_threshold_index = 2
    elif score == 2:
        risk_level = 'moderate'
        status = 'warning'
        triggered_threshold_index = 1
    else:
        risk_level = 'low'

    steps.append({
        'step_no': 7,
        'key': 'risk_level',
        'formula': 'score >= 3 ? high : score == 2 ? moderate : low',
        'substituted': f'score={score}',
        'value': risk_level,
        'unit': 'category'
    })

    return {
        'outputs': {'chosen_score': score, 'risk_level': risk_level},
        'steps': steps,
        'status': status,
        'triggered_threshold_index': triggered_threshold_index
    }

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'age': 35, 'respiratory_rate': 16, 'spo2': 98, 'comorbidities_count': 0, 'altered_mental_status': 'no'}, {'age': 'years', 'respiratory_rate': 'breaths/min', 'spo2': '%', 'comorbidities_count': 'empty'}), ensure_ascii=False, indent=2))
