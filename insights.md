# 0 to 3 Points: CHOSEN Risk Score Shows a 3-Point Threshold Spread Across 4 Runs

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/covid-chosen-risk-score-threshold-comparison](https://www.supercalculator.top/insights/covid-chosen-risk-score-threshold-comparison)

## English

**One risk score, four reproducible parameter sets, and a threshold staircase of 0, 2, 2 and 3 points.**

> **Key takeaway**: The maximum spread is 3 points; the warning and critical runs tie at 2, and only the boundary run reaches critical.

## Same score, four parameter sets, 0 to 3 points

SuperCalculator Insights used the [COVID Home Safely Now (CHOSEN) risk score](https://www.supercalculator.top/calc/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682) as the anchor and scanned four reproducible parameter sets along a threshold axis. The result is not a smooth climb but a clear threshold staircase: **0 → 2 → 2 → 3 points**.

| Group | Age | Respiratory rate | SpO₂ | Altered mental status | CHOSEN score | Status |
|---|---:|---:|---:|---|---:|---|
| safe zone | 14 | 17.87 | 98% | no | 0 | safe |
| warning zone | 50 | 29.42 | 98% | yes | 2 | warning |
| critical zone | 90 | 42.125 | 98% | no | 2 | warning |
| boundary BLOCK | 118 | 50.98 | 98% | yes | 3 | critical |

The maximum spread is **3 points**. The key contrast: the run labeled critical scores only 2, tying the warning run; only the boundary BLOCK run reaches 3. In this scan, the score behaves more like a threshold trigger than a continuous weighted sum.

## Read the threshold, not just the total

The warning run triggers threshold index 1, while the boundary run triggers index 2. The critical run, despite age 90 and a respiratory rate of 42.125 breaths/min, stays at index 1 and therefore scores 2. Readers should look at which threshold fired, not only at the total.

## Extreme operating-condition boundary reference

The boundary BLOCK run (age 118, respiratory rate 50.98 breaths/min, altered mental status yes) is an **extreme operating-condition boundary reference**. It tests the ceiling and block logic and should not be extrapolated to routine clinical populations. The critical run is also near the boundary and should be interpreted cautiously.

## PSI cross-check

For a urinary-tract-infection severity cross-check, see [Urinary Tract Infection · PSI](https://www.supercalculator.top/calc/hc-06-004--hc-2390). Both tools support communication and triage; neither replaces clinician judgment.

## Bottom line

Four real runs produced a 0-to-3-point spread, with a maximum gap of 3 points. The warning and critical runs tie, and only the boundary run enters critical. For product and content teams, this is a clean threshold-contrast case; for clinical readers, treat it as boundary testing and risk-communication material, not an individual care conclusion.

## FAQ

### Why does the critical run score only 2, the same as warning?

Because it triggers threshold index 1, not a higher tier. The score reflects threshold triggers, not continuous weighting. Age 90 and RR 42.125 are high but do not change the triggered tier.

### What does the 0-to-3 spread mean?

The maximum spread is 3 points: safe 0, boundary 3. It shows threshold contrast, but equal totals do not mean equal parameter combinations.

### Is the 118-year, RR 50.98 boundary case clinically usable?

It is an extreme operating-condition boundary reference for testing the ceiling and block logic, not for extrapolation to routine clinical populations.

### Can this score replace clinician judgment?

No. It supports risk communication and triage; use it with history, examination and clinical judgment. The PSI tool is only a cross-check.

---

## 简体中文

**同一评分工具，四组可复现参数，跑出 0、2、2、3 的阈值台阶。**

> **核心结论**：最大差距 3 分；临界区与超限区同为 2 分，只有越界边界进入 critical。

## 同一评分，4 组参数，0 到 3 分

SuperCalculator Insights 以 [COVID Home Safely Now (CHOSEN) 风险评分](https://www.supercalculator.top/zh-cn/calc/covid-home-safely-now-chosen-risk-score-covid-19--hc-1682) 为锚点，沿「阈值分档」扫描 4 组可复现参数。结果不是平滑爬升，而是明显的阈值台阶：**0 → 2 → 2 → 3 points**。

| 组别 | 年龄 | 呼吸频率 | SpO₂ | 意识改变 | CHOSEN 得分 | 状态 |
|---|---:|---:|---:|---|---:|---|
| safe 安全区 | 14 | 17.87 | 98% | no | 0 | safe |
| warning 临界区 | 50 | 29.42 | 98% | yes | 2 | warning |
| critical 超限区 | 90 | 42.125 | 98% | no | 2 | warning |
| 越界 BLOCK 边界 | 118 | 50.98 | 98% | yes | 3 | critical |

最大差距为 **3 分**。但更值得注意的反差是：标注为 critical 的超限区只拿到 2 分，与 warning 临界区同分；真正把分数推到 3 分的是越界 BLOCK 组。这说明在本次参数扫描中，该评分更像「阈值触发」而非连续加权。

## 阈值触发，而不是线性加权

warning 组触发阈值索引 1，越界组触发索引 2；critical 超限区虽然年龄 90 岁、呼吸频率 42.125 次/分，但仍停留在索引 1，因此得分与 warning 组相同。对读者而言，这意味着单看总分可能低估参数组合的严重程度，必须同时看触发了哪一档阈值。

## 极端工况边界参考

越界 BLOCK 组（118 岁、呼吸频率 50.98 次/分、意识改变 yes）属于**极端工况边界参考**，用于测试评分上限与阻断逻辑，不应外推为常规临床人群的预期表现。critical 超限区同样接近边界，解读时应保留谨慎。

## 与 PSI 对照

若需要尿路感染相关严重度对照，可使用 [尿路感染 · PSI](https://www.supercalculator.top/zh-cn/calc/hc-06-004--hc-2390) 做交叉参考。两个工具都强调：评分是沟通与分诊辅助，不替代医生判断。

## 结论

4 组真实参数跑出 0 ~ 3 points 的差异，最大差距 3 分；临界区与超限区同分，越界组才进入 critical。对产品与内容团队，这是一个清晰的「阈值反差」案例；对临床读者，请把它当作边界测试与风险沟通素材，而不是个体诊疗结论。

## 常见问题

### 为什么 critical 超限区只有 2 分，和 warning 一样？

因为本次扫描中它只触发阈值索引 1，未触发更高档；分数是阈值触发结果，不是连续加权。90 岁和 42.125 次/分虽高，但没有改变触发档位。

### 0 到 3 分的差距意味着什么？

最大差距为 3 分：安全区 0 分，越界边界 3 分。它说明阈值分档能拉开明显反差，但总分相同不代表参数组合相同。

### 越界组 118 岁、呼吸频率 50.98 是否可用于临床？

属于极端工况边界参考，用于测试上限和阻断逻辑，不应外推到常规临床人群。

### 这个评分能替代医生判断吗？

不能。它是风险沟通与分诊辅助工具，需结合病史、检查和临床判断；PSI 对照工具也只是交叉参考。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/covid-chosen-risk-score-threshold-comparison](https://www.supercalculator.top/insights/covid-chosen-risk-score-threshold-comparison)
