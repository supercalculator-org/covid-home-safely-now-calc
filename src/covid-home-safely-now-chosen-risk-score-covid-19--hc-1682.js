/* eslint-disable */
// Auto-exported from items_workspaces/HC-1682.json -> implementation.js_code
// Calculator HC-1682 | slug covid-home-safely-now-chosen-risk-score-covid-19--hc-1682 | https://www.supercalculator.top/calc/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682
// Standard ref: REF-HC-06
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const steps = [];
  let triggered_threshold_index = -1;
  let status = 'safe';

  const age = Number(inputs.age ?? 45);
  const respiratory_rate = Number(inputs.respiratory_rate ?? 18);
  const spo2 = Number(inputs.spo2 ?? 97);
  const comorbidities_count = Number(inputs.comorbidities_count ?? 0);
  const altered_mental_status = String(inputs.altered_mental_status ?? 'no');

  if (isNaN(age) || isNaN(respiratory_rate) || isNaN(spo2) || isNaN(comorbidities_count)) {
    return {
      outputs: { chosen_score: 0, risk_level: 'invalid' },
      steps: [],
      status: 'critical',
      triggered_threshold_index: -1
    };
  }

  let score = 0;

  // Step 1: Age scoring
  const age_point = age >= 65 ? 1 : 0;
  score += age_point;
  steps.push({
    step_no: 1,
    key: 'age_point',
    formula: 'age >= 65 ? 1 : 0',
    substituted: `age=${age}`,
    value: age_point,
    unit: 'points'
  });

  // Step 2: Respiratory rate scoring
  const rr_point = respiratory_rate >= 22 ? 1 : 0;
  score += rr_point;
  steps.push({
    step_no: 2,
    key: 'rr_point',
    formula: 'respiratory_rate >= 22 ? 1 : 0',
    substituted: `respiratory_rate=${respiratory_rate}`,
    value: rr_point,
    unit: 'points'
  });

  // Step 3: SpO2 scoring
  const spo2_point = spo2 < 94 ? 1 : 0;
  score += spo2_point;
  steps.push({
    step_no: 3,
    key: 'spo2_point',
    formula: 'spo2 < 94 ? 1 : 0',
    substituted: `spo2=${spo2}`,
    value: spo2_point,
    unit: 'points'
  });

  // Step 4: Comorbidities scoring
  const comorbid_point = comorbidities_count >= 2 ? 1 : 0;
  score += comorbid_point;
  steps.push({
    step_no: 4,
    key: 'comorbid_point',
    formula: 'comorbidities_count >= 2 ? 1 : 0',
    substituted: `comorbidities_count=${comorbidities_count}`,
    value: comorbid_point,
    unit: 'points'
  });

  // Step 5: Altered mental status scoring
  const ams_point = altered_mental_status === 'yes' ? 1 : 0;
  score += ams_point;
  steps.push({
    step_no: 5,
    key: 'ams_point',
    formula: "altered_mental_status === 'yes' ? 1 : 0",
    substituted: `altered_mental_status='${altered_mental_status}'`,
    value: ams_point,
    unit: 'points'
  });

  // Step 6: Total score
  steps.push({
    step_no: 6,
    key: 'chosen_score',
    formula: 'sum of all points',
    substituted: `${age_point}+${rr_point}+${spo2_point}+${comorbid_point}+${ams_point}`,
    value: score,
    unit: 'points'
  });

  // Step 7: Risk level classification
  let risk_level = 'low';
  if (score >= 3) {
    risk_level = 'high';
    status = 'critical';
    triggered_threshold_index = 2;
  } else if (score === 2) {
    risk_level = 'moderate';
    status = 'warning';
    triggered_threshold_index = 1;
  }

  steps.push({
    step_no: 7,
    key: 'risk_level',
    formula: 'score >= 3 ? high : score === 2 ? moderate : low',
    substituted: `score=${score}`,
    value: risk_level,
    unit: 'category'
  });

  return {
    outputs: { chosen_score: score, risk_level: risk_level },
    steps: steps,
    status: status,
    triggered_threshold_index: triggered_threshold_index
  };
}

module.exports = { calculate };
