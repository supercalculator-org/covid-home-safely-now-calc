/* eslint-disable */
// Auto-exported from items_workspaces/HC-2390.json -> implementation.js_code
// Calculator HC-2390 | slug hc-06-004--hc-2390 | https://www.supercalculator.top/calc/hc-06-004--hc-2390
// Standard ref: REF-HC-06
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};
  const steps = [];

  const numOr = function (v, d) {
    if (typeof v === 'number' && isFinite(v)) { return v; }
    if (typeof v === 'string' && v.trim() !== '' && isFinite(Number(v))) { return Number(v); }
    return d;
  };
  const strOr = function (v, d) {
    if (v === undefined || v === null) { return d; }
    const s = String(v);
    return s === '' ? d : s;
  };
  const flag = function (v) {
    const s = strOr(v, '0').toLowerCase();
    return (s === '1' || s === 'yes' || s === 'true' || s === 'positive') ? 1 : 0;
  };
  const clamp = function (v, lo, hi) {
    if (!isFinite(v)) { return lo; }
    return v < lo ? lo : (v > hi ? hi : v);
  };
  const push = function (no, key, formula, substituted, value, unit) {
    steps.push({
      step_no: no,
      key: key,
      formula: formula,
      substituted: substituted,
      value: Number(value),
      unit: unit
    });
  };

  const age = clamp(numOr(inp.age_years, 65), 0, 130);
  const sex = strOr(inp.sex, 'male').toLowerCase();
  const rr = clamp(numOr(inp.respiratory_rate, 20), 0, 90);
  const sbp = clamp(numOr(inp.systolic_bp, 120), 0, 300);
  const pulse = clamp(numOr(inp.pulse_rate, 80), 0, 300);
  const mental = flag(inp.altered_mental_status);
  const spo2 = clamp(numOr(inp.oxygen_saturation, 96), 0, 100);
  const sodium = clamp(numOr(inp.sodium_mmol, 140), 60, 200);
  const hct = clamp(numOr(inp.hematocrit_pct, 40), 0, 80);
  const pleural = flag(inp.pleural_effusion);
  const nursing = flag(inp.nursing_home_resident);
  const neoplasm = flag(inp.neoplasm);
  const liver = flag(inp.liver_disease);
  const chf = flag(inp.congestive_heart_failure);
  const cva = flag(inp.cerebrovascular_disease);
  const renal = flag(inp.renal_disease);
  const lePos = strOr(inp.urine_leukocyte_esterase, 'negative').toLowerCase() === 'positive' ? 1 : 0;
  const nitPos = strOr(inp.urine_nitrite, 'negative').toLowerCase() === 'positive' ? 1 : 0;

  const tempRaw = numOr(inp.temperature_c, 37.0);
  const tempUnit = strOr(u.temperature_c, '°C');
  let tempC = tempRaw;
  if (tempUnit === '°F' || tempUnit === 'F') { tempC = (tempRaw - 32) * 5 / 9; }
  tempC = clamp(tempC, 20, 50);
  push(1, 'temperature_c', 'T_C = (T_F - 32) x 5/9', 'T_in = ' + tempRaw.toFixed(2) + ' ' + tempUnit + ' -> T = ' + tempC.toFixed(2) + ' °C', tempC, '°C');

  const bunRaw = numOr(inp.blood_urea_mmol, 5.0);
  const bunUnit = strOr(u.blood_urea_mmol, 'mmol/L');
  const bunFactor = (bunUnit === 'mg/dL') ? 0.357 : 1.0;
  const bun = clamp(bunRaw * bunFactor, 0, 120);
  push(2, 'blood_urea_mmol', 'BUN_mmol = BUN_in x 0.357 (mg/dL -> mmol/L)', 'BUN_in = ' + bunRaw.toFixed(2) + ' ' + bunUnit + ' -> ' + bun.toFixed(2) + ' mmol/L', bun, 'mmol/L');

  const gluRaw = numOr(inp.glucose_mmol, 5.5);
  const gluUnit = strOr(u.glucose_mmol, 'mmol/L');
  const gluFactor = (gluUnit === 'mg/dL') ? 0.0555 : 1.0;
  const glu = clamp(gluRaw * gluFactor, 0, 120);
  push(3, 'glucose_mmol', 'Glu_mmol = Glu_in x 0.0555 (mg/dL -> mmol/L)', 'Glu_in = ' + gluRaw.toFixed(2) + ' ' + gluUnit + ' -> ' + glu.toFixed(2) + ' mmol/L', glu, 'mmol/L');

  const ageAdj = (sex === 'female') ? Math.max(0, age - 10) : age;
  push(4, 'psi_age_component', 'Age_m = age; Age_f = max(0, age - 10)', 'sex = ' + sex + ', age = ' + age.toFixed(0) + ' -> ' + ageAdj.toFixed(0), ageAdj, 'point');

  const cNursing = nursing ? 10 : 0;
  const cNeoplasm = neoplasm ? 30 : 0;
  const cLiver = liver ? 20 : 0;
  const cCHF = chf ? 10 : 0;
  const cCVA = cva ? 10 : 0;
  const cRenal = renal ? 10 : 0;
  const comorbiditySum = cNursing + cNeoplasm + cLiver + cCHF + cCVA + cRenal;
  push(5, 'psi_comorbidity', 'S_c = c_nursing + c_neoplasm + c_liver + c_CHF + c_CVA + c_renal', 'S_c = ' + comorbiditySum.toFixed(0) + ' (NH=' + cNursing + ', Neo=' + cNeoplasm + ', Liv=' + cLiver + ', CHF=' + cCHF + ', CVA=' + cCVA + ', Ren=' + cRenal + ')', comorbiditySum, 'point');

  const cMental = mental ? 20 : 0;
  const cRR = (rr >= 30) ? 20 : 0;
  const cSBP = (sbp < 90) ? 20 : 0;
  const cTemp = ((tempC < 35) || (tempC >= 40)) ? 15 : 0;
  const cPulse = (pulse >= 125) ? 10 : 0;
  const vitalSum = cMental + cRR + cSBP + cTemp + cPulse;
  push(6, 'psi_vital', 'S_v = c_mental + c_RR + c_SBP + c_Temp + c_Pulse', 'S_v = ' + vitalSum.toFixed(0) + ' (Men=' + cMental + ', RR=' + cRR + ', SBP=' + cSBP + ', T=' + cTemp + ', PR=' + cPulse + ')', vitalSum, 'point');

  const cBUN = (bun >= 10.7) ? 20 : 0;
  const cNa = (sodium < 130) ? 20 : 0;
  const cGlu = (glu >= 13.9) ? 10 : 0;
  const cHct = (hct < 30) ? 10 : 0;
  const cSpO2 = (spo2 < 90) ? 10 : 0;
  const cPleural = pleural ? 10 : 0;
  const labSum = cBUN + cNa + cGlu + cHct + cSpO2 + cPleural;
  push(7, 'psi_lab', 'S_l = c_BUN + c_Na + c_Glu + c_Hct + c_SpO2 + c_Effusion', 'S_l = ' + labSum.toFixed(0) + ' (BUN=' + cBUN + ', Na=' + cNa + ', Glu=' + cGlu + ', Hct=' + cHct + ', SpO2=' + cSpO2 + ', Eff=' + cPleural + ')', labSum, 'point');

  const psi = clamp(ageAdj + comorbiditySum + vitalSum + labSum, 0, 400);
  push(8, 'psi_score', 'PSI = Age_adj + S_c + S_v + S_l', 'PSI = ' + ageAdj.toFixed(0) + ' + ' + comorbiditySum.toFixed(0) + ' + ' + vitalSum.toFixed(0) + ' + ' + labSum.toFixed(0) + ' = ' + psi.toFixed(0), psi, 'point');

  let cls;
  if (psi <= 50) { cls = 1; }
  else if (psi <= 70) { cls = 2; }
  else if (psi <= 90) { cls = 3; }
  else if (psi <= 130) { cls = 4; }
  else { cls = 5; }
  push(9, 'psi_class', 'class = I(<=50) / II(<=70) / III(<=90) / IV(<=130) / V(>130)', 'PSI = ' + psi.toFixed(0) + ' -> Class ' + cls, cls, 'class');

  let qsofa = 0;
  if (rr >= 22) { qsofa += 1; }
  if (sbp <= 100) { qsofa += 1; }
  if (mental === 1) { qsofa += 1; }
  push(10, 'qsofa_score', 'qSOFA = [RR>=22] + [SBP<=100] + [GCS<15]', 'qSOFA = ' + ([rr >= 22 ? 1 : 0].join('')) + ' + ' + (sbp <= 100 ? 1 : 0) + ' + ' + mental + ' = ' + qsofa, qsofa, 'point');

  const utiEvidence = (lePos + nitPos);
  const sepsisHighRisk = (qsofa >= 2) ? 1 : 0;

  let status = 'safe';
  let triggered = 0;
  if (qsofa >= 2 || cls === 5) { status = 'critical'; triggered = 2; }
  else if (cls === 4 || qsofa === 1) { status = 'warning'; triggered = 1; }
  push(11, 'status', 'status = f(qSOFA, PSI class)', 'qSOFA = ' + qsofa + ', Class = ' + cls + ', UTI evidence = ' + utiEvidence + ' -> ' + status, triggered, 'index');

  return {
    outputs: {
      psi_score: Number(psi.toFixed(3)),
      psi_class: Number(cls),
      qsofa_score: Number(qsofa),
      uti_evidence_score: Number(utiEvidence),
      sepsis_high_risk: Number(sepsisHighRisk)
    },
    steps: steps,
    status: status,
    triggered_threshold_index: triggered
  };
}


module.exports = { calculate };
