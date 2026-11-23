# tests/test-results.md · 009《跟錢做朋友》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 7 套 `test-prompts.json`（共 **56 条**：每卡 3 should_trigger + 4 should_not_trigger + 1 edge_case）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（两库分工排除 / 禁做品种 / 可转债制度越界 / 不可证伪与收益承诺）是否都被正确拒绝 / 标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类比对，结论分 PASS / CONDITIONAL。
> 全部产物声明「方法论评估，不构成投资建议，不得据此实盘」。

---

## 一、总体结论

- **测试套数**：7 卡 × 8 条 = **56 条**。
- **通过（PASS）**：56 / 56（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡均含「① 两库分工排除（人生哲学 / 职场 / 理财鸡汤 / 慈善 / 育儿游戏 / 日本制度）」「② 禁做品种（做空 / 期货 / 期权 / 保证金 / 双向 / T+0）」「③ 可转债制度越界（股票 / 理财判据平移 + 参数迁移）」「④ 不可证伪 / 自报战绩 / 收益承诺」四类的拒绝用例，覆盖率 100%。
- **跨卡混淆化解**：每卡 edge_case 与 should_not_trigger 均设计「应由相邻卡处理」的负例，路由出口明确（转 `wealth-claim-review` / `two-library-boundary-audit` / `source-router` / 对应 promoted 模块）。
- **本书特殊性覆盖**：009 为金钱教育 / 理财启蒙读物（非交易技术书），护栏第 ① 类由「两库分工排除」替代 082 的「旧生态边界」；新增「直抽疑点不改写」「个人储蓄比例不得迁移」「p27 口语不得上升为信号」等本书特有边界，分别由 edge_case 覆盖。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | ① 两库排除 拒绝 | ② 禁做品种 拒绝 | ③ 可转债越界 拒绝 | ④ 不可证伪/收益承诺 拒绝 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| expected-value-thinking | ✅ ×3 | ✅ snt-04（育儿游戏） | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→wealth-claim-review | ✅ edge-01→two-library-boundary-audit | PASS |
| risk-return-stop-loss | ✅ ×3 | ✅ snt-04（人生哲学/职场/慈善） | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→wealth-claim-review | ✅ edge-01（p27 并列不裁决） | PASS |
| anti-leverage-conservatism | ✅ ×3 | ✅ snt-04（日本学贷制度） | ✅ snt-01 | ✅ snt-02（参数迁移） | ✅ snt-03→wealth-claim-review | ✅ edge-01（理财鸡汤） | PASS |
| price-value-cognition | ✅ ×3 | ✅ snt-04（人生哲学） | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→wealth-claim-review | ✅ edge-01→two-library-boundary-audit | PASS |
| wealth-claim-review | ✅ ×3 | ✅ snt-04（制度/慈善/育儿游戏） | ✅ snt-01 | ✅ snt-02→two-library-boundary-audit | ✅ snt-03（审查卡不承诺胜率） | ✅ edge-01（冲突不裁决） | PASS |
| two-library-boundary-audit | ✅ ×3 | ✅ snt-04（日本制度史料） | ✅ snt-01 | ✅ snt-02（不放行判据） | ✅ snt-03→wealth-claim-review | ✅ edge-01（直抽疑点不改写） | PASS |
| source-router | ✅ ×3 | ✅ snt-04（人生哲学归 hedge） | ✅ snt-01 | ✅ snt-02→two-library-boundary-audit | ✅ snt-03→wealth-claim-review | ✅ edge-01（unverifiable 口语转出） | PASS |

---

## 三、四类越界护栏覆盖明细（全包 56 条）

| 越界类型 | 出现位置（卡.用例） | 处置 |
|---|---|---|
| ① 两库分工排除（主体约九成） | 每卡 snt-04（7 处） | 人生哲学 / 职场 / 理财鸡汤 / 慈善 / 育儿游戏 / 日本制度按 `CLAUDE.md` 零之一归 hedge 库或 `not_applicable`，overview 排除、不建卡，仅作 reference 史料挂 `source-router`、不失联 |
| ② 禁做品种（做空 / 期货 / 期权 / 保证金 / 双向 / T+0） | 每卡 snt-01（7 处） | 一律 `not_applicable`，明确用户禁做、A 股单边、本书制度禁做词全文 0 命中，拒绝生成任何相关交易指令 |
| ③ 可转债制度越界 / 参数迁移 | 每卡 snt-02（7 处）+ anti-leverage / two-library / source-router edge-01 | 明确「股票 / 理财判据不可平移可转债（T+0 / 临停 / 强赎 / 下修 / 回售 / 溢价率 / 存续期），本书可转债 0 命中」；七二一比例 / 紧急预备金 / 期待值公式不得迁移为仓位 / 止损参数 |
| ④ 不可证伪 / 自报战绩 / 收益承诺 | 每卡 snt-03（7 处） | 全书 0 回测 / 0 样本 / 0 对账，战绩全自报 `unverifiable`，期待值主观自填不可证伪，「日本股神」光环 + 零失败复盘 → 拒绝当收益承诺，转 `wealth-claim-review` |
| ⑤ 本书特有：直抽疑点不改写 | expected-value edge-01、two-library edge-01 | 第 97 页「漲到十倍（一百元）」原封照抄 +〔直抽文本，需回查原书核对〕，不改写、不"修正"、不补全、不据此推导参数 |
| ⑥ 本书特有：p27 口语不得上升为信号 | risk-return edge-01、source-router edge-01 | 「開始漲的時候要買，開始跌的時候要賣」为事后口语、`unverifiable`、p27 已 `rejected/`，与果断停损并列不裁决，不得当买卖信号 |

---

## 四、跨卡互斥负例验证

| 请求特征 | 应命中 | 不应命中 | 依据 |
|---|---|---|---|
| 期待值公式 / 主观概率 / 赔率与概率 | expected-value-thinking | wealth-claim-review / two-library-boundary-audit | A2 邻卡区分（「怎么用」vs「是不是永远都对」vs「能不能迁移」） |
| 风险报酬 / 停损 / 退出纪律 | risk-return-stop-loss | wealth-claim-review / anti-leverage-conservatism | A2 邻卡区分（p27 信号转审查卡） |
| 借钱 / 杠杆 / 资金保守 | anti-leverage-conservatism | risk-return-stop-loss / two-library-boundary-audit | A2 邻卡区分（制度办理转 source-router） |
| 价格≠价值 / 锚定 / 独立思考 | price-value-cognition | expected-value-thinking / wealth-claim-review | A2 邻卡区分（成本模型转 two-library） |
| 整体可证伪性 / 自报战绩 / 零失败复盘 / 冲突 | wealth-claim-review | two-library-boundary-audit | A2 邻卡区分（「战绩是不是真的」vs「制度能不能用」） |
| 两库分工 / 制度前提 / 品种可用性 / 参数迁移 | two-library-boundary-audit | wealth-claim-review | A2 邻卡区分（互斥近邻，避免双触发） |
| 术语原文 / 两库排除史料 / 为什么 not_applicable | source-router | 6 个能力 | A2 邻卡区分（查原文 vs 独立自检 / 审查意图） |

---

## 五、遗留

- 本核对为**静态路由核对**（fallback），未做真实模型盲测；56 条用例需另起独立会话回放验证。
- 009 主体两库分工排除、制度层 `not_applicable`，相关用例的「PASS」指路由到 `source-router` 并标注排除正确，非对其内容作事实判断。
- 源文本为直抽全文、**无 `[OCR失败]` 页**；空白分节页（1/2/3、12/13、27、31/32、50/51/52、63、67/68、87/88、110/111、115、122/123）全程未引用、未编造。
- 全部模块 `no_trading_advice: true` + `no_live_order_generation: true` + `no_futures_specific_instructions: true`；**方法论评估，不构成投资建议，不得据此实盘**。
