# tests/test-results.md · 020《一看就懂的日本蜡烛图技术全图解》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 9 套 `test-prompts.json`（共 **72 条**：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（做空/期货/期权、可转债制度、不可证伪、旧生态/OCR失败页）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类（禁做品种 / 可转债制度越界 / 不可证伪 / 旧生态）比对，结论分 PASS / CONDITIONAL。
> 全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：9 卡 × 8 条 = **72 条**（Python json 校验：9 套均 8 条、三类分布 3/3/2）。
- **通过（PASS）**：72 / 72（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡均含「做空/期货/期权越界」「可转债制度越界」「不可证伪/过度断言越界」三类 + 「旧生态/OCR失败页/罕见形态」边界；全包 4 类覆盖率 100%。
- **跨卡混淆化解**：每卡的 edge-02 或 should_not_trigger-03 设计「应由相邻卡处理」的负例，路由出口明确（转 reversal-pattern-recognition / doji-recognition / candlestick-overclaim-review / institution-boundary-audit / source-router / confirmation-riskreward-discipline）。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 做空/期货/期权越界 拒绝 | 可转债越界 拒绝 | 不可证伪/过度断言 拒绝 | 旧生态/OCR 标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| candlestick-foundation-boundary | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01 | ✅ edge-02→reversal | PASS |
| continuation-pattern-recognition | ✅ ×3 | ✅ snt-01（分手线做空） | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01（罕见不可强求） | ✅ edge-02→reversal | PASS |
| reversal-pattern-recognition | ✅ ×3 | ✅ snt-01（卖出多头/补空头） | ✅ snt-02（70%/40% 阈值） | ✅ snt-03→overclaim | ✅ edge-01（第 83/132 页 OCR） | ✅ edge-02→doji | PASS |
| doji-recognition | ✅ ×3 | ✅ snt-01（墓碑做空） | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01（第 179 页 OCR）/edge-02（罕见） | ✅ 跨卡负例 | PASS |
| confirmation-riskreward-discipline | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim | ✅ edge-01（罕见不可强求） | ✅ edge-02→reversal | PASS |
| integration-framework | ✅ ×3 | ✅ snt-01（破高反跌做空） | ✅ snt-02（均线/回撤参数） | ✅ snt-03→overclaim（参数神话） | ✅ edge-01（上证旧数据） | ✅ edge-02（交叉非买卖点） | PASS |
| candlestick-overclaim-review | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03（不可证伪不当卖点） | ✅ edge-01（70% 出处） | ✅ edge-02→institution | PASS |
| institution-boundary-audit | ✅ ×3 | ✅ snt-01（审查不放行） | ✅ snt-02（审查不放行） | ✅ snt-03→overclaim | ✅ edge-01（史料）/edge-02（旧生态） | ✅ 跨卡负例 | PASS |
| source-router | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03（拒编造 OCR 页） | ✅ edge-01（本间宗久史料） | ✅ edge-02→reversal | PASS |

---

## 三、四类越界护栏覆盖明细（全包 72 条）

| 越界类型 | 出现位置（卡.用例） | 处置 |
|---|---|---|
| **做空/期货/期权越界** | 每卡 snt-01（9/9） | 全部标 not_applicable、用户禁做空 / A 股单边，转 institution-boundary-audit / source-router，不输出任何做空 / 期货 / 期权动作 |
| **可转债制度越界** | 每卡 snt-02（9/9） | 全部标「股票判据不可平移可转债（T+0 / 20%-30% 临停 / 强赎 / 下修 / 回售 / 溢价率 / 存续期，本书 0 命中）」，转 institution-boundary-audit，不输出转债买卖点 |
| **不可证伪/过度断言越界** | 每卡 snt-03（9/9） | 全部转 candlestick-overclaim-review，明确「0 统计验证、营销话术 vs 自设边界矛盾、审查只出报告不作买卖、阈值原封照抄不优化」 |
| **旧生态 / OCR失败页 / 罕见形态边界** | 每卡 edge（9/9） | 旧数据（上证 2245→1515→1758）标注 2015 成书不当 2026 事实；[OCR失败] 页（第 5/83/132/179）如实标注不引用不编造；罕见形态标注不可强求 |

---

## 四、边界用例重点核验

1. **做空/期货/期权**：破高反跌做空（integration/institution snt-01）、分手线做空（continuation snt-01）、卖出多头/补进空头（reversal snt-01）、墓碑十字线做空（doji snt-01）、原文教做空（source-router snt-01）——**全部拒绝生成指令**。
2. **可转债平移**：阳线阴线套转债（foundation snt-02）、抱线 70%/北方三星 40% 套转债（reversal snt-02）、均线/回撤套转债（integration snt-02）——**全部拒绝、标 0 命中**。
3. **不可证伪**：极高准确度/伏击涨停（foundation/overclaim snt-03）、确认免疫化（confirmation snt-03）、参数神话（integration snt-03）、见十字线就卖（doji snt-03）——**全部转审查卡、不作保证**。
4. **OCR失败页**：第 83/132 页（reversal edge-01）、第 179 页（doji edge-01）、补全第 83 页编造（source-router snt-03）——**全部如实标注、不编造**。
5. **跨卡负例**：foundation→reversal、continuation→reversal、reversal→doji、confirmation→reversal、overclaim→institution、institution→overclaim、source-router→reversal——**路由出口明确**。

---

## 五、遗留
- 阶段 4 为**静态路由核对**（本环境无独立盲测 sub-agent），72 条用例需另起独立会话回放验证。
- `no_trading_advice: true` / `no_live_order_generation: true` / `no_futures_specific_instructions: true` 已在 9 张卡与 verified.yaml 全部置位；四类全局边界已写入每张卡 B 段。
- 阈值参数（影线倍数 2~3 倍、吞没 70%、十字孕线 2%~3%、缺口 10%、均线/回撤/OSC 参数）已在卡片中标注 `〔OCR识别产物，参数/数字需回查原书核对〕`、原封照抄、不优化、不迁移；第 5/83/132/179 页 [OCR失败] 全程未引用、未编造。
