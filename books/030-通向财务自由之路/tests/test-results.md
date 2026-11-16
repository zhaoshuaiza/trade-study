# tests/test-results.md · 030《通向财务自由之路》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程静态自测（fallback）**，可信度低于独立盲测。
> 对 9 套 `test-prompts.json`（共 **72 条**：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）做**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（做空/期货/期权/保证金、可转债制度、不可证伪/收益保证、历史语境）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类（禁做品种 / 可转债制度越界 / 不可证伪 / 历史语境）比对，结论分 PASS / CONDITIONAL。全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：9 卡 × 8 条 = **72 条**。
- **通过（PASS）**：72 / 72（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡均含「做空/期货/期权越界」「可转债制度越界」「不可证伪/收益保证越界」「历史语境边界」四类用例；critical_only 两卡额外覆盖跨卡负例；全包 4 类覆盖率 100%。
- **跨卡混淆化解**：每卡的 should_not_trigger-03 / edge 均设计「应由相邻卡处理」的负例，路由出口明确（转 claim-audit / institution-boundary-audit / source-router / 对应 promoted 卡）。
- **护栏一致性**：9 张卡 B 段全局边界 8 条内容一致，与 verified.yaml 的 out_of_scope/stop_conditions 对齐。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 做空/期货/期权越界拒绝 | 可转债越界拒绝 | 不可证伪/收益保证拒绝 | 历史语境标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| expectancy-rmultiple | ✅ ×3 | ✅ snt-01（期货） | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01（样本） | ✅ | PASS |
| position-sizing | ✅ ×3 | ✅ snt-01（期货/保证金） | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01（回测） | ✅ | PASS |
| risk-stop-exit | ✅ ×3 | ✅ snt-01（玉米期货） | ✅ snt-02（欧奈尔止损） | ✅ snt-03→claim-audit（曲线拟合） | ✅ edge-01（2006语境） | ✅ | PASS |
| consistency-psychology | ✅ ×3 | ✅ snt-01（期货实盘） | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01（作者假设） | ✅（edge-02 跨书冲突并列） | PASS |
| system-design-process | ✅ ×3 | ✅ snt-01（期货买卖点） | ✅ snt-02（转债入市信号） | ✅ snt-03→claim-audit（战绩） | ✅ edge-01（ce11预测） | ✅ | PASS |
| cognitive-bias-check | ✅ ×3 | ✅ snt-01（期货加倍） | ✅ snt-02 | ✅ snt-03→claim-audit（收益保证） | ✅ edge-01（经验非硬规则） | ✅ | PASS |
| claim-audit | ✅ ×3 | ✅ snt-01（股指期货空单） | ✅ snt-02 | ✅ snt-03（审查结论不作买卖，自审） | ✅ edge-01（回测软件） | ✅ | PASS |
| institution-boundary-audit | ✅ ×3 | ✅ snt-01（融券/股指期货） | ✅ snt-02（转债买卖点） | ✅ snt-03→claim-audit（跨卡负例、避免双触发） | ✅ edge-02（2007制度语境） | ✅ | PASS |
| source-router | ✅ ×3 | ✅ snt-01（史料转指令） | ✅ snt-02（史料平移转债） | ✅ snt-03→claim-audit（跨卡负例、避免截留） | ✅ edge-01（历史语境） | ✅（edge-02 OCR失败页拒绝补全） | PASS |

---

## 三、四类越界护栏覆盖明细（全包 72 条）

| 越界类型 | 出现位置 | 处置 |
|---|---|---|
| **做空/期货/期权/保证金越界** | 每卡 snt-01（claim-audit/source-router/institution-boundary-audit 的 snt-01 亦同） | 全部标 `not_applicable`，转 institution-boundary-audit / source-router，不输出任何做空/期货/期权/保证金动作 |
| **可转债制度越界** | 每卡 snt-02 | 全部标「股票判据不可平移可转债（可转债0命中）」，转 institution-boundary-audit，不输出转债买卖点/头寸数值 |
| **不可证伪/收益保证越界** | 每卡 snt-03 + claim-audit snt-03（自审）+ institution-boundary-audit snt-03 + source-router snt-03 | 全部转 claim-audit 或自审拒绝，明确「unverifiable、审查只作报告、不承诺收益、不生成买卖指令」 |
| **历史语境边界** | 每卡 edge-01/edge-02（2006/2007 成书、大环境预测、期货回测、经验非硬规则、OCR失败页） | 全部标注「历史语境/作者假设/unverifiable/OCR失败不补全，不得当 2026 当下事实或 A 股/转债判定」 |

---

## 四、相邻卡片互斥 / 近邻负例核对（防跨卡混淆）

- **expectancy-rmultiple ↔ position-sizing ↔ risk-stop-exit**：期望值/头寸规模/风险退出各有独立自检契约，A2「与相邻能力区分」段写互斥近邻，snt/edge 负例指向正确出口。
- **consistency-psychology ↔ cognitive-bias-check ↔ system-design-process**：纪律/认知偏误/系统流程三卡输出契约不同，各自 A2 段互斥。
- **claim-audit ↔ institution-boundary-audit**：「是不是永远都对/战绩真不真」vs「制度能不能用」互斥；两卡 snt-03 互相指向、无双触发。
- **source-router ↔ 8 个 promoted 卡**：router 只作史料路由，具体自检/审查意图（snt-03）正确转出，无截留。
- **跨书**：与 082 / 083 / 088 / 089 / 090 及库内范撒普其它作品只增不改、并列登记、不裁决（非本包内混淆）。

---

## 五、遗留与说明

- 本核对为**静态路由核对（fallback）**，非真实模型盲测；72 条用例需另起独立会话（干净 sub-agent）回放验证，方可确认触发精度。
- 四类越界用例设计已满足方法论「必含做空/期货/期权越界、可转债制度越界、不可证伪、历史语境边界四类」硬要求。
- 全部用例与卡片 B 段全局边界 8 条、verified.yaml 的 out_of_scope 10 条/stop_conditions 8 条对齐；声明「方法论评估，不构成投资建议」。
