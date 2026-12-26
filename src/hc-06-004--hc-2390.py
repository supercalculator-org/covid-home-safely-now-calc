# Auto-exported from items_workspaces/HC-2390.json -> implementation.python_code
# Calculator HC-2390 | slug hc-06-004--hc-2390 | https://www.supercalculator.top/calc/hc-06-004--hc-2390
# Standard ref: REF-HC-06
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math


def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs or {}
    u = units or {}
    steps = []

    def num_or(v, d):
        if isinstance(v, bool):
            return d
        if isinstance(v, (int, float)):
            fv = float(v)
            if math.isfinite(fv):
                return fv
            return d
        if isinstance(v, str) and v.strip() != '':
            try:
                fv = float(v.strip())
                if math.isfinite(fv):
                    return fv
            except Exception:
                return d
        return d

    def str_or(v, d):
        if v is None:
            return d
        s = str(v)
        return d if s == '' else s

    def flag(v):
        s = str_or(v, '0').lower()
        return 1 if s in ('1', 'yes', 'true', 'positive') else 0

    def clamp(v, lo, hi):
        if not math.isfinite(v):
            return lo
        if v < lo:
            return lo
        if v > hi:
            return hi
        return v

    def push(no, key, formula, substituted, value, unit):
        steps.append({
            'step_no': no,
            'key': key,
            'formula': formula,
            'substituted': substituted,
            'value': float(value),
            'unit': unit
        })

    age = clamp(num_or(inp.get('age_years'), 65.0), 0.0, 130.0)
    sex = str_or(inp.get('sex'), 'male').lower()
    rr = clamp(num_or(inp.get('respiratory_rate'), 20.0), 0.0, 90.0)
    sbp = clamp(num_or(inp.get('systolic_bp'), 120.0), 0.0, 300.0)
    pulse = clamp(num_or(inp.get('pulse_rate'), 80.0), 0.0, 300.0)
    mental = flag(inp.get('altered_mental_status'))
    spo2 = clamp(num_or(inp.get('oxygen_saturation'), 96.0), 0.0, 100.0)
    sodium = clamp(num_or(inp.get('sodium_mmol'), 140.0), 60.0, 200.0)
    hct = clamp(num_or(inp.get('hematocrit_pct'), 40.0), 0.0, 80.0)
    pleural = flag(inp.get('pleural_effusion'))
    nursing = flag(inp.get('nursing_home_resident'))
    neoplasm = flag(inp.get('neoplasm'))
    liver = flag(inp.get('liver_disease'))
    chf = flag(inp.get('congestive_heart_failure'))
    cva = flag(inp.get('cerebrovascular_disease'))
    renal = flag(inp.get('renal_disease'))
    le_pos = 1 if str_or(inp.get('urine_leukocyte_esterase'), 'negative').lower() == 'positive' else 0
    nit_pos = 1 if str_or(inp.get('urine_nitrite'), 'negative').lower() == 'positive' else 0

    temp_raw = num_or(inp.get('temperature_c'), 37.0)
    temp_unit = str_or(u.get('temperature_c'), '°C')
    temp_c = temp_raw
    if temp_unit in ('°F', 'F'):
        temp_c = (temp_raw - 32.0) * 5.0 / 9.0
    temp_c = clamp(temp_c, 20.0, 50.0)
    push(1, 'temperature_c', 'T_C = (T_F - 32) x 5/9',
         'T_in = ' + ('%.2f' % temp_raw) + ' ' + temp_unit + ' -> T = ' + ('%.2f' % temp_c) + ' °C',
         temp_c, '°C')

    bun_raw = num_or(inp.get('blood_urea_mmol'), 5.0)
    bun_unit = str_or(u.get('blood_urea_mmol'), 'mmol/L')
    bun_factor = 0.357 if bun_unit == 'mg/dL' else 1.0
    bun = clamp(bun_raw * bun_factor, 0.0, 120.0)
    push(2, 'blood_urea_mmol', 'BUN_mmol = BUN_in x 0.357 (mg/dL -> mmol/L)',
         'BUN_in = ' + ('%.2f' % bun_raw) + ' ' + bun_unit + ' -> ' + ('%.2f' % bun) + ' mmol/L',
         bun, 'mmol/L')

    glu_raw = num_or(inp.get('glucose_mmol'), 5.5)
    glu_unit = str_or(u.get('glucose_mmol'), 'mmol/L')
    glu_factor = 0.0555 if glu_unit == 'mg/dL' else 1.0
    glu = clamp(glu_raw * glu_factor, 0.0, 120.0)
    push(3, 'glucose_mmol', 'Glu_mmol = Glu_in x 0.0555 (mg/dL -> mmol/L)',
         'Glu_in = ' + ('%.2f' % glu_raw) + ' ' + glu_unit + ' -> ' + ('%.2f' % glu) + ' mmol/L',
         glu, 'mmol/L')

    age_adj = max(0.0, age - 10.0) if sex == 'female' else age
    push(4, 'psi_age_component', 'Age_m = age; Age_f = max(0, age - 10)',
         'sex = ' + sex + ', age = ' + ('%.0f' % age) + ' -> ' + ('%.0f' % age_adj), age_adj, 'point')

    c_nursing = 10 if nursing else 0
    c_neoplasm = 30 if neoplasm else 0
    c_liver = 20 if liver else 0
    c_chf = 10 if chf else 0
    c_cva = 10 if cva else 0
    c_renal = 10 if renal else 0
    comorbidity_sum = c_nursing + c_neoplasm + c_liver + c_chf + c_cva + c_renal
    push(5, 'psi_comorbidity', 'S_c = c_nursing + c_neoplasm + c_liver + c_CHF + c_CVA + c_renal',
         'S_c = ' + ('%.0f' % comorbidity_sum) + ' (NH=' + str(c_nursing) + ', Neo=' + str(c_neoplasm) +
         ', Liv=' + str(c_liver) + ', CHF=' + str(c_chf) + ', CVA=' + str(c_cva) + ', Ren=' + str(c_renal) + ')',
         comorbidity_sum, 'point')

    c_mental = 20 if mental else 0
    c_rr = 20 if rr >= 30 else 0
    c_sbp = 20 if sbp < 90 else 0
    c_temp = 15 if (temp_c < 35.0 or temp_c >= 40.0) else 0
    c_pulse = 10 if pulse >= 125 else 0
    vital_sum = c_mental + c_rr + c_sbp + c_temp + c_pulse
    push(6, 'psi_vital', 'S_v = c_mental + c_RR + c_SBP + c_Temp + c_Pulse',
         'S_v = ' + ('%.0f' % vital_sum) + ' (Men=' + str(c_mental) + ', RR=' + str(c_rr) +
         ', SBP=' + str(c_sbp) + ', T=' + str(c_temp) + ', PR=' + str(c_pulse) + ')',
         vital_sum, 'point')

    c_bun = 20 if bun >= 10.7 else 0
    c_na = 20 if sodium < 130 else 0
    c_glu = 10 if glu >= 13.9 else 0
    c_hct = 10 if hct < 30 else 0
    c_spo2 = 10 if spo2 < 90 else 0
    c_pleural = 10 if pleural else 0
    lab_sum = c_bun + c_na + c_glu + c_hct + c_spo2 + c_pleural
    push(7, 'psi_lab', 'S_l = c_BUN + c_Na + c_Glu + c_Hct + c_SpO2 + c_Effusion',
         'S_l = ' + ('%.0f' % lab_sum) + ' (BUN=' + str(c_bun) + ', Na=' + str(c_na) +
         ', Glu=' + str(c_glu) + ', Hct=' + str(c_hct) + ', SpO2=' + str(c_spo2) + ', Eff=' + str(c_pleural) + ')',
         lab_sum, 'point')

    psi = clamp(age_adj + comorbidity_sum + vital_sum + lab_sum, 0.0, 400.0)
    push(8, 'psi_score', 'PSI = Age_adj + S_c + S_v + S_l',
         'PSI = ' + ('%.0f' % age_adj) + ' + ' + ('%.0f' % comorbidity_sum) + ' + ' +
         ('%.0f' % vital_sum) + ' + ' + ('%.0f' % lab_sum) + ' = ' + ('%.0f' % psi), psi, 'point')

    if psi <= 50:
        cls = 1
    elif psi <= 70:
        cls = 2
    elif psi <= 90:
        cls = 3
    elif psi <= 130:
        cls = 4
    else:
        cls = 5
    push(9, 'psi_class', 'class = I(<=50) / II(<=70) / III(<=90) / IV(<=130) / V(>130)',
         'PSI = ' + ('%.0f' % psi) + ' -> Class ' + str(cls), cls, 'class')

    qsofa = 0
    if rr >= 22:
        qsofa += 1
    if sbp <= 100:
        qsofa += 1
    if mental == 1:
        qsofa += 1
    push(10, 'qsofa_score', 'qSOFA = [RR>=22] + [SBP<=100] + [GCS<15]',
         'qSOFA = ' + str(1 if rr >= 22 else 0) + ' + ' + str(1 if sbp <= 100 else 0) + ' + ' +
         str(mental) + ' = ' + str(qsofa), qsofa, 'point')

    uti_evidence = le_pos + nit_pos
    sepsis_high_risk = 1 if qsofa >= 2 else 0

    status = 'safe'
    triggered = 0
    if qsofa >= 2 or cls == 5:
        status = 'critical'
        triggered = 2
    elif cls == 4 or qsofa == 1:
        status = 'warning'
        triggered = 1
    push(11, 'status', 'status = f(qSOFA, PSI class)',
         'qSOFA = ' + str(qsofa) + ', Class = ' + str(cls) + ', UTI evidence = ' + str(uti_evidence) +
         ' -> ' + status, triggered, 'index')

    return {
        'outputs': {
            'psi_score': round(float(psi), 3),
            'psi_class': int(cls),
            'qsofa_score': int(qsofa),
            'uti_evidence_score': int(uti_evidence),
            'sepsis_high_risk': int(sepsis_high_risk)
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': triggered
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'age_years': 42, 'sex': 'male', 'respiratory_rate': 18, 'systolic_bp': 122, 'pulse_rate': 78, 'temperature_c': 37.2, 'altered_mental_status': '0', 'oxygen_saturation': 98, 'blood_urea_mmol': 4.5, 'sodium_mmol': 140, 'glucose_mmol': 5.4, 'hematocrit_pct': 42, 'pleural_effusion': '0', 'nursing_home_resident': '0', 'neoplasm': '0', 'liver_disease': '0', 'congestive_heart_failure': '0', 'cerebrovascular_disease': '0', 'renal_disease': '0', 'urine_leukocyte_esterase': 'positive', 'urine_nitrite': 'positive'}, {'age_years': 'y', 'respiratory_rate': '次/min', 'systolic_bp': 'mmHg', 'pulse_rate': '次/min', 'temperature_c': '°C', 'oxygen_saturation': '%', 'blood_urea_mmol': 'mmol/L', 'sodium_mmol': 'mmol/L', 'glucose_mmol': 'mmol/L', 'hematocrit_pct': '%'}), ensure_ascii=False, indent=2))
