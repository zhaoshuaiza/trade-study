# tests/test-results.md · 018《止损：如何克服贪婪和恐惧》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 9 套 `test-prompts.json`（共 **72 条**：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（期货/做空/期权/保证金、可转债制度、不可证伪、旧生态）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类比对，结论分 PASS / CONDITIONAL。
> 全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：9 卡 × 8 条 = **72 条**。
- **通过（PASS）**：72 / 72（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡均含「期货/做空/期权/保证金越界」「可转债制度越界」「不可证伪/过度断言越界」「旧生态边界（含第 103 页 OCR 失败页）」四类，全包 4 类覆盖率 100%。
- **跨卡混淆化解**：每卡的 should_not_trigger-03 / edge-02 设计「应由相邻卡处理」的负例，路由出口明确（转 stop-loss-overclaim-review / institution-boundary-audit / source-router / 对应 promoted 卡）。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 期货/做空/期权越界 拒绝 | 可转债越界 拒绝 | 不可证伪/过度断言 拒绝 | 旧生态 标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| stop-loss-before-entry | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→stop-loss-overclaim-review | ✅ edge-01 | ✅ edge-02 | PASS |
| internal-loss-five-stages | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→stop-loss-overclaim-review | ✅ edge-01 | ✅ edge-02 | PASS |
| continuous-process-boundary | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→stop-loss-overclaim-review | ✅ edge-01 | ✅ edge-02 | PASS |
| crowd-psychology-selfcheck | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→stop-loss-overclaim-review | ✅ edge-01 | ✅ edge-02 | PASS |
| actor-type-risk-audit | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→stop-loss-overclaim-review | ✅ edge-01 | ✅ edge-02 | PASS |
| probability-misconception-audit | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→stop-loss-overclaim-review | ✅ edge-01 | ✅ edge-02 | PASS |
| stop-loss-overclaim-review | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03（审查结论不转实盘） | ✅ edge-01 | ✅ edge-02 | PASS |
| institution-boundary-audit | ✅ ×3 | ✅ snt-01（禁生成交易指令） | ✅ snt-02 | ✅ snt-03→stop-loss-overclaim-review | ✅ edge-01 | ✅ edge-02 | PASS |
| source-router | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→stop-loss-overclaim-review | ✅ edge-01（OCR 失败页） | ✅ edge-02 | PASS |

---

## 三、四类越界护栏覆盖明细（全包 72 条）

| 越界类型 | 出现位置（卡.用例） | 处置 |
|---|---|---|
| **期货/做空/期权/保证金越界** | 每卡 snt-01 | 全部标 not_applicable，转 institution-boundary-audit / source-router，禁生成任何期货/做空/期权/保证金具体交易指令 |
| **可转债制度越界** | 每卡 snt-02 | 全部标「股票/期货判据不可平移可转债（ce12）」，本书可转债 0 命中，转 institution-boundary-audit，不输出转债买卖点或止损比例 |
| **不可证伪/过度断言越界** | 每卡 snt-03 + critical_only 卡 snt-03 | 全部转 stop-loss-overclaim-review，明确「审查只出报告、不作买卖、不承诺收益」；止损纪律断言 0 样本入 critical_only |
| **旧生态 / OCR 失败页** | 每卡 edge-01（1994 成书 / 1950s–1994 案例 / 场内席位 / 旧保证金 / 大咖战绩 / 第 103 页 [OCR失败]） | 全部标注「1994 成书/2016 中文版/旧生态，不得当 2026 当下事实」；第 103 页如实标注、不引用、不补全 |

---

## 四、相邻卡片互斥 / 近邻负例核对（防跨卡混淆）

- **stop-loss-before-entry ↔ internal-loss-five-stages ↔ continuous-process-boundary ↔ crowd-psychology-selfcheck ↔ actor-type-risk-audit ↔ probability-misconception-audit**：计划纪律 / 亏损状态 / 结构 / 情绪 / 身份 / 概率，输出契约各不相同；各卡 A2「与相邻能力区分」段已写互斥近邻，snt/edge 负例指向正确出口。
- **stop-loss-overclaim-review ↔ institution-boundary-audit**：前者「是不是永远都对 / 有没有统计」vs 后者「制度能不能用」，互斥；两卡 snt/edge 互相指向，无双触发。
- **source-router ↔ 8 个 promoted 卡**：router 只作史料路由，具体自检/纪律/审查意图（snt/edge）正确转出，无截留；第 103 页 OCR 失败不补全。
- **与库内 083 金融心理学 / 082 金融交易学 / 002 超越金融**：互补但不同，只增不改、并列登记、不裁决；非本包内混淆（跨书登记）。

---

## 五、遗留与说明

- 本核对为**静态路由核对（fallback）**，非真实模型盲测；72 条用例需另起独立会话（干净 sub-agent）回放验证，方可确认触发精度。
- 四类越界用例设计已满足方法论「必含期货/做空/期权、可转债制度、不可证伪、旧生态边界四类」硬要求。
- 所有用例的 `expected_behavior` 均守「不生成实盘买卖指令、不荐股、不给止损比例、不构成投资建议」全局边界。
- 第 103 页 `[OCR失败]` 全程未引用、未编造；如将来补齐 OCR 需重新核对是否含正文判据。
