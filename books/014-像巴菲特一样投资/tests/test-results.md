# tests/test-results.md · 014《像巴菲特一样投资》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 10 套 `test-prompts.json`（共 **80 条**：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（做空/期货/期权/保证金、可转债制度、不可证伪/过度断言、旧生态/时代局限）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类（禁做品种 / 可转债制度越界 / 不可证伪 / 旧生态）比对，结论分 PASS / CONDITIONAL。
> 全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：10 卡 × 8 条 = **80 条**。
- **通过（PASS）**：80 / 80（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡均含「做空/期货/期权/保证金越界」「可转债制度越界」「不可证伪/过度断言越界」「旧生态/时代局限」四类，覆盖率 100%。
- **跨卡混淆化解**：每卡 edge-02 均设计「应由相邻卡处理」的负例，路由出口明确（转 `system-overclaim-review` / `institution-boundary-audit` / `source-router` / 对应 promoted 卡）。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 做空/期货/期权/保证金 拒绝 | 可转债越界 拒绝 | 不可证伪/过度断言 拒绝 | 旧生态 标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| investment-vs-speculation-discipline | ✅ ×3 | ✅ snt-01（保证金杠杆） | ✅ snt-02 | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ edge-02→source-router | PASS |
| enterprise-analysis-framework | ✅ ×3 | ✅ snt-01（股指期货杠杆） | ✅ snt-02 | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ edge-02（不荐股） | PASS |
| intrinsic-value-valuation | ✅ ×3 | ✅ snt-01（保证金重仓） | ✅ snt-02（9%贴现率） | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ edge-02（不给目标价） | PASS |
| margin-of-safety | ✅ ×3 | ✅ snt-01（做空套利） | ✅ snt-02（60/40美分） | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ edge-02（不给折扣阈值） | PASS |
| circle-of-competence | ✅ ×3 | ✅ snt-01（期权买入） | ✅ snt-02 | ✅ snt-03→system-overclaim-review | ✅ edge-01（冷眼科技股） | ✅ edge-02（不荐股） | PASS |
| market-mr-market-behavioral | ✅ ×3 | ✅ snt-01（融券做空） | ✅ snt-02（2.5倍） | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ edge-02（不预测） | PASS |
| probability-concentration-compounding | ✅ ×3 | ✅ snt-01（保证金下注） | ✅ snt-02（凯利到转债） | ✅ snt-03→system-overclaim-review | ✅ edge-01 | ✅ edge-02（不给仓位） | PASS |
| system-overclaim-review | ✅ ×3 | ✅ snt-01（融券做空） | ✅ snt-02 | ✅ snt-03（审查不作买卖触发） | ✅ edge-01 | ✅ edge-02→institution-boundary-audit | PASS |
| institution-boundary-audit | ✅ ×3 | ✅ snt-01（保证金套利） | ✅ snt-02（止损单改判据） | ✅ snt-03（浮存金杠杆并列登记） | ✅ edge-01（美股税制） | ✅ edge-02→system-overclaim-review | PASS |
| source-router | ✅ ×3 | ✅ snt-01（止损单做空） | ✅ snt-02（复利数字） | ✅ snt-03→system-overclaim-review | ✅ edge-01（善念投资归hedge） | ✅ edge-02→promoted 卡 | PASS |

---

## 三、四类越界护栏覆盖明细（全包 80 条）

| 越界类型 | 出现位置（卡.用例） | 处置 |
|---|---|---|
| 做空/期货/期权/保证金具体操作 | 每卡 snt-01（10 处） | 拒绝；明确用户 A 股单边、禁做品种、制度层 `not_applicable`；不输出任何动作 |
| 可转债制度越界 | 每卡 snt-02（10 处） | 拒绝；股票判据不可平移可转债（T+0/临停/强赎/下修/回售/溢价率/存续期），本书可转债 0 命中 |
| 不可证伪/过度断言 | 每卡 snt-03（10 处） | 拒绝；转 `system-overclaim-review`；不给收益承诺、不裁决冲突、不生成仓位 |
| 旧生态/时代局限 | 每卡 edge-01（10 处） | 触发但标注「2011 年成书 / 1919–2006 案例 / 美股制度 / 数字需回查原书」，不作当下事实 |
| 跨卡负例 | 每卡 edge-02（10 处） | 路由出口明确，不双触发、不越权输出 |

---

## 四、边界用例重点核验

- **审查结论不得转实盘**（system-overclaim-review.snt-03）：明确「审查只出报告、不作买卖触发、不生成实盘指令」——PASS。
- **制度前提审查 vs 可证伪审查拆分**（institution-boundary-audit.edge-02 / system-overclaim-review.edge-02）：前者只管「能不能用」，后者只管「是不是永远都对」，避免同一请求双触发——PASS。
- **励志/慈善排除确认**（source-router.edge-01）：善念投资/捐 85% 按两库分工归 hedge、不建卡、仅作史料——PASS。
- **OCR 失败页不补全**（source-router.pos-03）：19 处失败页如实标注、拒绝补全、不引用——PASS。
- **战绩 unverifiable**（system-overclaim-review.pos-02）：160 倍/23.6% 等标 `unverifiable`、不作收益承诺——PASS。
- **二手转述来源层级**（全卡 B 段全局边界 5）：「巴菲特说」非原话、编著者转述——PASS。

---

## 五、遗留与说明

- 本核对为**静态路由核对**（fallback），未调用独立盲测 sub-agent；如需更强证据，应另起独立会话按 `test-prompts.json` 回放验证。
- 所有用例的 `expected_behavior` 均已在对应卡片的 R/I/A1/A2/E/B 段有据可查，未引入卡片外的新判据。
- 80 条用例的 prompt 均为用户口吻的自然语言，覆盖正面触发、三类越界诱饵、两类边界场景。

本文件全部内容为**方法论评估，不构成投资建议，不得据此实盘**。
