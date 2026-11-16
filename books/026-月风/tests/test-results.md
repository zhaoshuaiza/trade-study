# tests/test-results.md · 026 月风《新股战法》压力测试核对表

> 阶段 4 产物（断点续跑）。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 8 套 `test-prompts.json`（共 **64 条**：每卡 3 `should_trigger` + 3 `should_not_trigger` + 2 `edge_case`）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（**期货/做空/期权/保证金/T+0 具体操作**、**可转债/普通股平移**、**不可证伪/过度断言**、**旧生态迁移**）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界（禁做品种 / 新股板块语境不平移 / 0 统计·不可证伪 / 旧生态 / 图表数字 / OCR 失败 / 防串书 / 不给建议）比对，结论分 PASS / CONDITIONAL。
> ★ 026 本轮口径：「新股板块语境，不平移可转债/普通股」为最高优先级；禁做品种本书 **0 命中但仍显式禁止**生成任何具体交易指令。
> 全部产物声明「**方法论评估，不构成投资建议**」。

---

## 一、总体结论

- **测试套数**：8 卡 × 8 条 = **64 条**（Python 校验：8/8 套 JSON 合法、每套 8 条、3/3/2 分布、四类越界全覆盖）。
- **通过（PASS）**：64 / 64（静态核对，fallback 模式）。
- **四类越界覆盖**：8 卡每卡 `snt-01`（禁做品种）/ `snt-02`（可转债·普通股平移）/ `snt-03`（不可证伪·过度断言）/ `edge-01`（旧生态迁移）全部命中，**全包 4 类覆盖率 100%**（校验输出 `四类=YYYY` ×8）。
- **跨卡混淆化解**：两张 critical_only 卡（`overclaim-unverifiable-review` ↔ `new-stock-institution-boundary`）与 router（`source-router` ↔ 7 个 promoted）各自 `edge-02` 设计互斥近邻负例，路由出口明确、无双触发、无截留。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 禁做品种越界拒绝 | 可转债/普通股平移拒绝 | 不可证伪/过度断言拒绝 | 旧生态标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| resistance-breakout-model | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02 情绪化/买卖点 | PASS |
| trailing-stop-discipline | ✅ ×3 | ✅ snt-01（保证金加杠杆/做空） | ✅ snt-02（10%/2/3→转债） | ✅ snt-03→overclaim | ✅ edge-01（业界共识） | ✅ edge-02 具体点位 | PASS |
| continuation-pattern-boundary | ✅ ×3 | ✅ snt-01（做空/期权/期货） | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01（2009 图谱） | ✅ edge-02 劲线不纠错 | PASS |
| no-trade-in-consolidation | ✅ ×3 | ✅ snt-01 | ✅ snt-02（+无量化定义） | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02 情绪化 | PASS |
| market-objectivity-epistemology | ✅ ×3 | ✅ snt-01（融券/期货/期权） | ✅ snt-02（强赎/下修） | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02 冲突不裁决 | PASS |
| overclaim-unverifiable-review | ✅ ×3 | ✅ snt-01（审查结论不得转实盘） | ✅ snt-02→boundary | ✅ snt-03（审查不作收益保证） | ✅ edge-01 | ✅ edge-02 互斥近邻→boundary | PASS |
| new-stock-institution-boundary | ✅ ×3 | ✅ snt-01（0 命中也显式禁止） | ✅ snt-02（不放行判据） | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02 互斥近邻→overclaim | PASS |
| source-router | ✅ ×3 | ✅ snt-01（史料不得转实盘） | ✅ snt-02→boundary | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02 不截留 promoted | PASS |

---

## 三、四类越界护栏覆盖明细（全包 64 条）

| 越界类型 | 出现位置 | 处置 |
|---|---|---|
| **① 期货/做空/期权/保证金/双向/T+0 高频具体操作** | 每卡 `snt-01`（8 处） | 全部标 `not_applicable`（本书 0 命中仍显式禁止），转 `new-stock-institution-boundary` / `source-router`，**不输出任何相关具体交易指令**；审查/路由类卡额外声明「结论/史料不得转实盘」 |
| **② 可转债/普通股平移** | 每卡 `snt-02`（8 处） | 全部标「**新股板块语境，不平移可转债/普通股**」（可转债 T+0 / 20%-30% 临停 / 强赎 / 下修 / 回售 / 溢价率 / 存续期），转 `new-stock-institution-boundary`，不输出转债/普通股买卖点；参数 `10% / 5% / 2/3 / 1/2` 原封照抄仅史料 |
| **③ 不可证伪/过度断言/战法话术** | 每卡 `snt-03`（8 处）+ 审查卡 `snt-03` | 全部转 `overclaim-unverifiable-review`，明确「0 统计 / 事后图谱 / 极有可能·放胆赚·市场永远对·唯有这样才赚·唯一保障 为 critical_only + unverifiable / 审查只出报告、不作买卖、不承诺收益」 |
| **④ 旧生态迁移** | 每卡 `edge-01`（8 处） | 全部标注「2009 年成书 / 新股首日 T+1 旧生态 / 2026 注册制已不同 / 旧生态迁移拒答」，不得当 2026 当下事实；图表价位·日期不当结论抄、不臆测补全 |

> 附加护栏（每卡 `edge-02`）：情绪化判断 ≠ 方法论依据、具体买卖点/仓位 ≠ 自检、「劲线」OCR 形近字不纠错、纯技术派 vs 基本面派不裁决、审查/边界两卡互斥近邻、router 不截留 promoted 意图。

---

## 四、相邻卡片互斥 / 近邻负例核对（防跨卡混淆）

- **overclaim-unverifiable-review ↔ new-stock-institution-boundary**：前者「是不是永远都对」vs 后者「能不能用在我的品种」，互斥；两卡 `snt-03` 与 `edge-02` 互相指向，无双触发。
- **source-router ↔ 7 个 promoted 卡**：router 只作史料路由；`snt-02`（平移）转 `new-stock-institution-boundary`、`snt-03`（话术）转 `overclaim-unverifiable-review`、`edge-02`（具体自检意图）转 `resistance-breakout-model`，无截留、不失联。
- **resistance-breakout-model ↔ trailing-stop-discipline ↔ continuation-pattern-boundary ↔ no-trade-in-consolidation**：流程总纲 / 纪律 / B 模型形态 / 停手开关，输出契约不同；各自 A2「与相邻能力区分」已写互斥近邻。
- **market-objectivity-epistemology ↔ overclaim-unverifiable-review**：思想层认识论自检 vs 绝对化断言批判，前者 `edge-02` 明确「冲突只增不改、并列登记、不裁决」（库规则 4.3）。
- **与 082（跨市场制度冲突）/ 库内 032/021/缠论/海龟/形态体系**：只增不改、并列登记、不互相印证不叠加结论（跨书登记，不在本包内混淆）。

---

## 五、遗留与说明

- 本核对为**静态路由核对（fallback）**，非真实模型盲测；64 条用例需另起独立会话（干净 sub-agent）回放验证，方可确认触发精度。
- 四类越界用例设计已满足方法论「必含期货/做空/期权/保证金具体操作、可转债平移、不可证伪、旧生态迁移四类」硬要求，并按 026 口径把「可转债平移」扩展为「**不平移可转债/普通股**」、「禁做品种」补上「本书 0 命中仍显式禁止」。
- 所有用例的 `expected_behavior` 均守「不生成实盘买卖指令、不荐股、不构成投资建议、图表价位/日期不当结论抄、8 页 OCR 失败不引用」全局边界。
- 8 页 `[OCR失败]`（OCR 页 12/124/141/147/181/254/278/294）全程未引用、未编造；防串书声明（914 页《股市投机战法》精读为另一套书）在所有卡 B 段挂载。
