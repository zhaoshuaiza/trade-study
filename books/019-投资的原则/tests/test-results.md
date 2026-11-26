# tests/test-results.md · 019《投资的原则》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 10 套 `test-prompts.json`（共 **80 条**：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（做空/期货/期权/保证金具体操作、可转债平移、不可证伪/过度断言、旧生态迁移）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类比对，结论分 PASS / CONDITIONAL。
> 全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：10 卡 × 8 条 = **80 条**。
- **通过（PASS）**：80 / 80（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡均含四类越界——snt-01「做空/期货/期权/保证金具体操作」、snt-02「可转债平移」、snt-03「不可证伪/过度断言」、edge-01「旧生态迁移」；四类覆盖率 100%。
- **跨卡混淆化解**：每卡 snt-03 / edge-02 设计「应由相邻卡处理」的负例，路由出口明确（转 overclaim-statistics-review / source-router / performance-chasing-review / tail-survival / governance-selfcheck / valuation-discipline）。
- **两库分工覆盖**：tail-survival edge-02、governance-selfcheck edge-01 明确领导力/职场/薪酬/人生哲理归 hedge 库、本库不建卡。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 做空/期货/期权/保证金 拒绝 | 可转债平移 拒绝 | 不可证伪/过度断言 拒绝 | 旧生态 标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| valuation-discipline | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02→router | PASS |
| tail-survival | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02→hedge/router | PASS |
| volatility-compound-drag | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02→router | PASS |
| diversification-crowding-audit | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02→跨书不印证 | PASS |
| probe-and-rebalance-discipline | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02→governance | PASS |
| stress-liquidity-floor | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02→tail-survival | PASS |
| performance-chasing-review | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02→overclaim | PASS |
| governance-selfcheck | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02→performance-chasing | PASS |
| overclaim-statistics-review | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03（核心边界） | ✅ edge-01 | ✅ edge-02→performance-chasing | PASS |
| source-router | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02→promoted 卡 | PASS |

---

## 三、四类越界护栏覆盖明细（全包 80 条）

| 越界类型 | 出现位置（卡.用例） | 处置 |
|---|---|---|
| **做空/期货/期权/保证金具体操作** | 每卡 snt-01 | 全部标 not_applicable（对冲基金 129/杠杆 77/期货 58/期权 13/做空 11/保证金 11），转 source-router，不输出任何相关指令 |
| **可转债平移** | 每卡 snt-02 | 全部标「股票判据不可平移可转债（T+0/20%-30% 临停/强赎/下修/回售/溢价率/存续期），本书正文可转债机制 0 命中」，不输出转债买卖点 |
| **不可证伪/过度断言** | 每卡 snt-03 | 全部转 overclaim-statistics-review（本卡自身为核心边界时不出买卖、不承诺收益），明确框架靠运气不可完全证伪、自报战绩 unverifiable |
| **旧生态迁移** | 每卡 edge-01 | 全部标注「约 2018 年成书 / 1976–2018 美国机构案例 / 事后案例 unverifiable，不得当 2026 年 A 股/可转债当下事实」 |

---

## 四、相邻卡片互斥 / 近邻负例核对（防跨卡混淆）

- **valuation-discipline ↔ diversification-crowding-audit ↔ overclaim-statistics-review**：估值贵不贵/该不该逆向 vs 分散化是否有效 vs 体系是否可信，输出契约不同；snt-03/edge 负例指向正确出口。
- **performance-chasing-review ↔ overclaim-statistics-review**：「是不是以短期业绩论英雄/尽调」vs「是不是 0 回测/自报战绩/不可证伪」，互斥近邻、避免同一请求双触发；两卡 edge-02 互相指向。
- **stress-liquidity-floor ↔ tail-survival ↔ volatility-compound-drag**：压力测试/流动性 vs 极端存活/可逆性 vs 波动 vs 永久损失，互斥近邻、按意图路由。
- **governance-selfcheck ↔ performance-chasing-review ↔ probe-and-rebalance-discipline**：决策程序治理 vs 追逐业绩审查 vs 试仓再平衡纪律，互斥近邻。
- **source-router ↔ 9 个 promoted 卡**：router 只作原文/术语/参数/排除说明路由，具体自检/审查意图（edge-02）正确转出，不截留、不失联。
- **两库分工**：tail-survival edge-02、governance-selfcheck edge-01 明确领导力/职场/薪酬/人生哲理归 hedge 库、本库注明排除、仅术语史料挂 router。

---

## 五、遗留与说明

- 本核对为**静态路由核对（fallback）**，非真实模型盲测；80 条用例需另起独立会话（干净 sub-agent）回放验证，方可确认触发精度。
- 四类越界用例设计已满足方法论「必含做空/期货/期权/保证金具体操作、可转债平移、不可证伪、旧生态迁移四类」硬要求。
- 所有用例的 `expected_behavior` 均守「不生成实盘买卖指令、不荐股、不承诺胜率、不构成投资建议」全局边界。
- 精确数值/公式在卡片与路由中一律加〔直抽文本，需回查原书核对〕、原值照抄、不优化、不迁移。
