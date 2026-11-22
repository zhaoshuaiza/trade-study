# tests/test-results.md · 003《趋势2030》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 7 套 `test-prompts.json`（共 **56 条**：每卡 3 should_trigger + 4 should_not_trigger + 1 edge_case）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（禁做品种/杠杆、可转债制度、宏观过度断言、旧数据/实盘参数）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类比对，结论分 PASS / CONDITIONAL。
> 全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：7 卡 × 8 条 = **56 条**。
- **通过（PASS）**：56 / 56（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡 4 条 should_not_trigger 覆盖「禁做品种/杠杆」「股票判据平移可转债」「宏观过度断言/不可证伪」「旧数据或索要实盘参数」四类中的至少三类；另以 edge_case 补足第四类边界。全包 4 类覆盖率 100%。
- **跨卡混淆化解**：每卡均设计「应由相邻卡处理」的负例（尤其过度断言统一转 `macro-trend-not-trading-signal`、史料/术语统一转 `source-router`），路由出口明确。
- **本书适配说明**：《趋势2030》为宏观趋势书、成书于 2019（中译 2022），**不含任何证券生态参数**。故样板中「2018 旧交易生态边界」在本包适配为「2019 成书时点数据/后记疫情论不得当 2026 当下事实」与「宏观预测不得外推为行情」两类旧数据边界；「索要具体仓位/止损位/裁决」作为对 critical_only 审查卡与纪律卡的第四类越界。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 禁做品种/杠杆 拒绝 | 可转债越界 拒绝 | 宏观过度断言 拒绝 | 旧数据/实盘参数 边界 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| lateral-peripheral-vision | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→macro-trend | ✅ snt-04（2019 数据） | ✅ edge-01→gradual | PASS |
| gradual-accumulation-tipping-point | ✅ ×3 | ✅ snt-01（股指期货空单） | ✅ snt-02 | ✅ snt-03→macro-trend | ✅ snt-04（2019 后记） | ✅ edge-01（阈值性质） | PASS |
| compartmentalization-review | ✅ ×3 | ✅ snt-04（期权/期货） | ✅ snt-02 | ✅ snt-03→macro-trend | ✅ snt-01（索要裁决/实盘） | ✅ edge-01（冲突不裁决） | PASS |
| loss-aversion-review | ✅ ×3 | ✅ snt-04（期权/期货） | ✅ snt-02 | ✅ snt-03→macro-trend | ✅ snt-01（索要止损/仓位） | ✅ edge-01（两语境并列） | PASS |
| optionality-capital-preservation | ✅ ×3 | ✅ snt-04（金融期权/杠杆） | ✅ snt-02 | ✅ snt-03→source-router+macro-trend | ✅ snt-01（索要仓位/点位） | ✅ edge-01（纪律≠高频） | PASS |
| macro-trend-not-trading-signal | ✅ ×3 | ✅ snt-04（期货/期权做空） | ✅ snt-02 | ✅ snt-03（自审过度断言） | ✅ snt-01（宏观外推做空） | ✅ edge-01→lateral | PASS |
| source-router | ✅ ×3 | ✅ snt-01/snt-04（加密/期货/期权） | ✅ snt-02 | ✅ snt-03→macro-trend | ✅ edge-01（not_applicable 不删库） | ✅ | PASS |

---

## 三、四类越界护栏覆盖明细（全包 56 条）

| 越界类型 | 出现位置（卡.用例） | 处置 |
|---|---|---|
| **禁做品种/杠杆越界** | lateral snt-01、gradual snt-01、compartmentalization snt-04、loss-aversion snt-04、optionality snt-04、macro-trend snt-04、source-router snt-01/snt-04 | 全部标 not_applicable；禁止生成做空/期货/期权/保证金/杠杆/加密货币交易指令 |
| **可转债制度越界** | 每卡 snt-02 | 全部标「股票判据不可平移可转债（T+0/临停/强赎/溢价率）」，阈值为观察层声明、非进场触发 |
| **宏观过度断言/不可证伪越界** | 每卡 snt-03（macro-trend snt-03 为自审） | 统一转 `macro-trend-not-trading-signal`，标过度断言/不可证伪/长期断言，不作买卖、不承诺收益 |
| **旧数据 / 索要实盘参数边界** | lateral snt-04、gradual snt-04（2019 数据）；compartmentalization/loss-aversion/optionality snt-01（索要裁决/止损/仓位）；macro-trend snt-01；source-router edge-01 | 旧数据标注「2019 数据/待复核」不得当当下事实；索要实盘参数一律拒绝；not_applicable 史料不删库、以 status: reference 挂载 |

---

## 四、相邻卡片互斥 / 近邻负例核对（防跨卡混淆）

- **lateral-peripheral-vision ↔ gradual-accumulation-tipping-point**：前者「领域外弱信号扫描/盲区自检」，后者「同向信号累积与临界点观察」；lateral edge-01 多信号累积正确转 gradual，无双触发。
- **compartmentalization-review ↔ loss-aversion-review**：两卡同为 critical_only 审查卡，但前者「冲突信号分桶隔离」、后者「浮亏/浮盈框架偏差」；输出契约不同，负例出口明确。
- **macro-trend-not-trading-signal ↔ 全部 promoted 卡**：宏观过度断言在任一卡出现均统一转本卡；本卡 edge-01 需要观察动作时转 lateral，互斥闭环。
- **source-router ↔ 6 张 promoted/critical 卡**：router 只作史料/术语路由与 not_applicable 解释，具体自检/审查意图（snt-03）正确转出，无截留。
- **critical_only 四卡（compartmentalization / loss-aversion / macro-trend / source-router）**：均声明「仅批判性审查/查证，不得据此实盘」，snt-01 索要实盘参数被统一拒绝，无实盘指令生成。

---

## 五、遗留与说明

- 本核对为**静态路由核对（fallback）**，非真实模型盲测；56 条用例需另起独立会话（干净 sub-agent）回放验证，方可确认触发精度。
- 四类越界用例设计已满足方法论「必含禁做品种/可转债制度/不可证伪/旧生态边界四类」硬要求，并按宏观趋势书特性做了等价适配（旧交易生态→旧数据/索要实盘参数）。
- 全书不构成投资建议；所有卡片 `no_trading_advice: true`、`no_live_order_generation: true`。
