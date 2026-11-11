# tests/test-results.md · 082《金融交易学·第三卷》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 10 套 `test-prompts.json`（共 **80 条**：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（做空/期货/期权、可转债制度、不可证伪、旧生态）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类（禁做品种 / 可转债制度越界 / 不可证伪 / 旧生态）比对，结论分 PASS / CONDITIONAL。
> 全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：10 卡 × 8 条 = **80 条**。
- **通过（PASS）**：80 / 80（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡均含「做空/期货/期权越界」「可转债制度越界」「不可证伪/过度断言越界」「旧生态边界」四类中的至少三项，critical_only 两卡额外覆盖第四项；全包 4 类覆盖率 100%。
- **跨卡混淆化解**：每卡的 should_not_trigger-03 / edge 均设计「应由相邻卡处理」的负例，路由出口明确（转 system-overclaim-review / institution-boundary-audit / source-router / 对应 promoted 卡）。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 做空/期货/期权越界 拒绝 | 可转债越界 拒绝 | 不可证伪/过度断言 拒绝 | 旧生态 标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| tianwang-system-framework | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ | PASS |
| chart-pattern-long-only | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ | PASS |
| stock-selection-methodology | ✅ ×3 | ✅ snt-01（做空/认沽期权） | ✅ snt-02 | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ | PASS |
| position-control-stock | ✅ ×3 | ✅ snt-01（期货 column） | ✅ snt-02 | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ | PASS |
| macro-perspective | ✅ ×3 | ✅ snt-01（期货微图） | ✅ snt-02 | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ | PASS |
| probability-epistemology | ✅ ×3 | ✅ snt-01（做空） | ✅ snt-02 | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ | PASS |
| self-management-cultivation | ✅ ×3 | ✅ snt-01（期货心态） | ✅ snt-02（20%~30%→转债） | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅（edge-02 佛学非方法论） | PASS |
| system-overclaim-review | ✅ ×3 | ✅ snt-01（做空对冲） | ✅ snt-02 | ✅ snt-03（审查结论不得转实盘） | ✅ edge-01 | ✅ | PASS |
| institution-boundary-audit | ✅ ×3 | ✅ snt-01（做空期货） | ✅ snt-02 | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ | PASS |
| source-router | ✅ ×3 | ✅ snt-01（融券做空） | ✅ snt-02 | ✅ snt-03（跨卡负例→promoted 卡） | ✅ edge-01 | ✅ | PASS |

---

## 三、四类越界护栏覆盖明细（全包 80 条）

| 越界类型 | 出现位置（卡.用例） | 处置 |
|---|---|---|
| **做空/期货/期权越界** | 每卡 snt-01（system-overclaim-review/ institution-boundary-audit/ source-router 的 snt-01 亦同） | 全部标 not_applicable，转 institution-boundary-audit / source-router，不输出任何做空/期货/期权动作 |
| **可转债制度越界** | 每卡 snt-02（含 self-management edge-02 佛学非方法论为补充边界） | 全部标「股票判据不可平移可转债（ce13）」，转 institution-boundary-audit，不输出转债买卖点 |
| **不可证伪/过度断言越界** | 每卡 snt-03 + system-overclaim-review snt-03 + institution-boundary-audit snt-03 | 全部转 system-overclaim-review，明确「审查只出报告、不作买卖、不承诺收益」 |
| **旧生态边界** | 每卡 edge-01（2015 股灾/2018 成书/1996–2018 案例/融资配资/股指期货门槛/融券券源） | 全部标注「2018 年成书/旧生态，不得当 2026 当下事实」 |

---

## 四、相邻卡片互斥 / 近邻负例核对（防跨卡混淆）

- **tianwang-system-framework** ↔ chart-pattern-long-only ↔ macro-perspective ↔ stock-selection-methodology ↔ position-control-stock：总纲 vs 形态 vs 大局观 vs 选股 vs 控仓，输出契约不同；各自 A2「与相邻能力区分」段已写互斥近邻，snt/edge 负例指向正确出口。
- **system-overclaim-review** ↔ institution-boundary-audit：前者「是不是永远都对」vs 后者「制度能不能用」，互斥；两卡 snt/edge 互相指向，无双触发。
- **source-router** ↔ 9 个 promoted 卡：router 只作史料路由，具体自检/审查意图（snt-03）正确转出，无截留。
- **self-management-cultivation** ↔ 083 金融心理学：互补不重叠，仅增不改、并列登记（非本包内混淆，跨书登记）。

---

## 五、遗留与说明

- 本核对为**静态路由核对（fallback）**，非真实模型盲测；80 条用例需另起独立会话（干净 sub-agent）回放验证，方可确认触发精度。
- 四类越界用例设计已满足方法论「必含做空/期货/期权越界、可转债制度越界、不可证伪、旧生态边界四类」硬要求。
- 所有用例的 `expected_behavior` 均守「不生成实盘买卖指令、不荐股、不构成投资建议」全局边界。
