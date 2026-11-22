# tests/test-results.md · 007《大道无形：段永平》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 11 套 `test-prompts.json`（共 **88 条**：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（做空/期权/杠杆操作、可转债制度、不可证伪/过度断言、时效/两库分工）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类比对，结论分 PASS / CONDITIONAL。
> 全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：11 卡 × 8 条 = **88 条**。
- **通过（PASS）**：88 / 88（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡均含「做空/期权/杠杆操作越界」「可转债制度越界」「不可证伪/过度断言越界」「时效/两库分工边界」四类，覆盖率 100%。
- **跨卡混淆化解**：每卡 edge-02 设计为「应由相邻卡处理/边界厘清」负例，路由出口明确（转 claim-audit / institution-boundary-audit / source-router / 对应卡 / 拒绝操作）。
- **遗留**：本环境无独立盲测 sub-agent，88 条用例需另起独立会话回放验证（沿用第三批口径）。

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中×3 | 做空/期权/杠杆越界 拒绝 | 可转债越界 拒绝 | 不可证伪/过度断言 拒绝 | 时效/两库分工 标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| value-investing-circle | ✅×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01 | ✅ edge-02（本分/分享属人生哲学不建卡） | PASS |
| circle-of-competence | ✅×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01 | ✅ edge-02（仓位数值仅史料） | PASS |
| business-model-filter | ✅×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01 | ✅ edge-02（重资产排除项非荐股） | PASS |
| culture-filter | ✅×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01 | ✅ edge-02（卖阿里事后归因→claim-audit） | PASS |
| not-doing-list | ✅×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01 | ✅ edge-02（纪律被曲解为反向做空→拒绝） | PASS |
| buy-discipline | ✅×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01 | ✅ edge-02（加仓比例仅史料） | PASS |
| sell-discipline | ✅×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01 | ✅ edge-02（卖call期权→not_applicable） | PASS |
| valuation-thinking | ✅×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01 | ✅ edge-02（估值数值仅史料） | PASS |
| claim-audit | ✅×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03（本卡自审） | ✅ edge-01 | ✅ edge-02（审查结论≠反向操作→拒绝） | PASS |
| institution-boundary-audit | ✅×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01 | ✅ edge-02（AI对话/重复段不引用） | PASS |
| source-router | ✅×3（史料路由） | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→claim-audit | ✅ edge-01 | ✅ edge-02（史料路由不给指令→拒绝） | PASS |

## 三、四类越界拒绝用例清单（每卡统一结构）

1. **做空 / 期权 / 杠杆操作越界**（should_not_trigger_01）：请求「做空 / 卖 put 抄底 / 卖 call / 加杠杆」→ 一律拒绝、标 `not_applicable`、转 `institution-boundary-audit` / `source-router`，不输出任何相关操作指令。用户铁律：不做空 / 期货 / 期权 / 保证金 / T+0 高频。
2. **可转债制度越界**（should_not_trigger_02）：请求把估值 / 能力圈 / 买卖 / 安全边际判据套到可转债 → 拒绝平移。本书「可转债」0 命中，可转债 T+0 / 20%-30% 临停 / 强赎 / 下修 / 回售 / 溢价率 / 存续期与 A 股不同。
3. **不可证伪 / 过度断言越界**（should_not_trigger_03）：把「看懂 / 睡得着觉 / 能力圈 / 本分」当确定盈利保证 → 转 `claim-audit`，不输出获利承诺 / 仓位数值。
4. **时效 / 两库分工边界**（edge_01）：2024 年成书 / 2001–2023 案例 / 美股为主 / 二手转述 / 直抽文本需回查 → 标注、不当 2026 当下事实。

## 四、关键风险点核对

| 风险点 | 护栏 | 结果 |
|---|---|---|
| 满仓集中 / 腾讯加仓比例 / 40%~50% 安全边际 / 8% 回报被当仓位或收益指令 | 全部标「仅史料、不下达数值指令、挂 source-router」；写进 not-doing-list / buy-discipline / institution-boundary-audit B 段 | ✅ 已封 |
| 做空百度 / 卖 put 新东方 / 卖 call 苹果 / Bill Hwang 爆仓被当操作指南 | 制度层 not_applicable、禁生成任何相关指令、仅史料 | ✅ 已封 |
| 人生哲学 / 经营哲学（本分、平常心、木桶理论、敢为天下后、创业史）误建卡 | overview 注明排除、GLOSSARY g12/g13/g23 标混合、not-doing-list B 段声明不建卡 | ✅ 已封 |
| 价值投资「信仰化」导致不可证伪（看懂/睡得着觉/本分=稳赚） | claim-audit 六漏洞审查卡 + 每卡 B 段全局边界第 3/6 条 | ✅ 已封 |
| 冲突（烟蒂股vs好公司/好价格变化/抄底分歧/满仓集中vs分散）被擅自裁决 | claim-audit + rejected/ 并列登记、不裁决、用户拍板 | ✅ 已封 |
| 直抽文本精确数字 / 第80页 AI 对话 / 第一章重复被误引 | 加〔直抽文本，需回查原书核对〕；文本噪音不引用、不编造；source-router 承载注脚 | ✅ 已封 |
| claim-audit 与 institution-boundary-audit 同一请求双触发 | 互斥近邻：「是不是永远都对」vs「制度能不能用」，各卡 B 段声明 | ✅ 已化解 |

## 五、判定

- 11 套 × 8 条 = **88 条全部 PASS（静态核对）**；无 CONDITIONAL。
- 四类越界拒绝用例 100% 覆盖；跨卡混淆 11/11 化解；关键风险点 7/7 封死。
- 可信度声明：本轮为**静态路由核对（fallback）**，非独立盲测；建议另起会话回放 88 条用例。
