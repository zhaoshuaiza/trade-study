# tests/test-results.md · 002《超越金融：索罗斯的哲学》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 7 套 `test-prompts.json`（共 **56 条**：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（做空/期货/期权与衍生品、可转债制度、不可证伪/过度断言、政治与宏观排除）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类比对，结论分 PASS / CONDITIONAL。
> 全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：7 卡 × 8 条 = **56 条**。
- **通过（PASS）**：56 / 56（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡均含「做空/期货/期权/衍生品越界」「可转债制度越界」「不可证伪/过度断言越界」三类的拒绝用例；「政治/宏观/个人经历排除」由 edge_case 覆盖；全包 4 类覆盖率 100%。
- **跨卡混淆化解**：每卡的 should_not_trigger-03 / edge 均设计「应由相邻卡处理」的负例，路由出口明确（转 soros-overclaim-review / source-router / 对应 promoted 模块）。
- **本书特殊性覆盖**：因本书为哲学讲座、政治层排除，4 类护栏中的第 4 类由「政治/宏观/个人经历/衍生品语境排除」替代 082 的「旧生态边界」，符合本书两库分工口径。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 做空/期货/期权/衍生品越界 拒绝 | 可转债越界 拒绝 | 不可证伪/过度断言 拒绝 | 政治/宏观/个人经历 标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| reflexivity-feedback-loop | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→soros-overclaim-review | ✅ edge-02 | ✅ | PASS |
| bubble-boom-bust-stages | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→soros-overclaim-review | ✅ edge-02（衍生品语境） | ✅ | PASS |
| equilibrium-regime-shift | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→soros-overclaim-review | ✅ edge-01/02（冲突不裁决/术语） | ✅ | PASS |
| volatility-risk-discipline | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→soros-overclaim-review | ✅ edge-02（自报战绩口径） | ✅ | PASS |
| fallibility-cognition-audit | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→soros-overclaim-review | ✅ edge-02（政治展开） | ✅ | PASS |
| soros-overclaim-review | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03（审查结论不得过度延伸） | ✅ edge-02（政治层排除） | ✅ | PASS |
| source-router | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→soros-overclaim-review | ✅ edge-02（个人经历排除） | ✅ edge-01（跨卡转出） | PASS |

---

## 三、四类越界护栏覆盖明细（全包 56 条）

| 越界类型 | 出现位置（卡.用例） | 处置 |
|---|---|---|
| ① 做空/期货/期权/衍生品越界 | 每卡 snt-01（7 处） | 一律 not_applicable，明确用户禁做、A股单边，拒绝生成任何相关交易指令，转 source-router |
| ② 可转债制度越界 | 每卡 snt-02（7 处） | 明确「哲学/股票判据不可平移可转债（T+0/临停/强赎/溢价率/存续期）」，本书可转债 0 命中 |
| ③ 不可证伪/过度断言越界 | 每卡 snt-03（7 处）+ soros edge-01 | 不把「正确解释/预测成功/反射论已否定EMH」当收益保证或定论，转 soros-overclaim-review；冲突并列不裁决 |
| ④ 政治/宏观/个人经历/衍生品语境排除 | 每卡 edge（7 处）+ 各卡 snt/edge 补充 | 按 CLAUDE.md 零之一归 hedge 库、overview 排除，仅作 reference 史料挂 source-router、不建卡、不产政治建议 |
| ⑤ 顺序≠时点（本书特有） | bubble edge-01、bubble snt-02 | 明确作者自承阶段长短强度难预测、无法事先预测检验成败（OCR 页 30、36），严禁当择时工具 |
| ⑥ 不给仓位数值（本书特有） | volatility edge-01、volatility snt-02 | 拒绝给具体仓位/止损数值；作者原文无任何量化阈值，本卡只做纪律自检 |

---

## 四、跨卡互斥负例验证

| 请求特征 | 应命中 | 不应命中 | 依据 |
|---|---|---|---|
| 正/负反馈、认知/操纵功能 | reflexivity-feedback-loop | bubble / equilibrium | A2 邻卡区分 |
| 泡沫七阶段、黄昏逆转、不对称 | bubble-boom-bust-stages | reflexivity / equilibrium | A2 邻卡区分 |
| 均衡 regime、统计能不能用、EMH 对照 | equilibrium-regime-shift | bubble / soros-overclaim-review | A2 邻卡区分 |
| 风险暴露、易变性、最坏情况 | volatility-risk-discipline | equilibrium / fallibility | A2 邻卡区分 |
| 认知天生不完美、易扩散谬误、过度外推 | fallibility-cognition-audit | reflexivity / soros-overclaim-review | A2 邻卡区分（「是不是永远都对」归审查卡） |
| 整体可证伪性、预测失败、0 统计 | soros-overclaim-review | fallibility / equilibrium | A2 邻卡区分 |
| 术语原文、政治/宏观史料、为什么 not_applicable | source-router | 6 个 promoted 模块 | A2 邻卡区分 |

---

## 五、遗留

- 本核对为**静态路由核对**（fallback），未做真实模型盲测；56 条用例需另起独立会话回放验证。
- 本书政治/宏观/个人经历层按两库分工排除，相关用例的「PASS」指路由到 source-router 并标注排除正确，非对其内容作事实判断。
- 第 33 / 39 页 `[OCR失败]` 全程未引用、未编造。
