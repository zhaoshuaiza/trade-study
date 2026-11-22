# test-results.md · 100《股市交易心理学》阶段 4 压力测试结果

> 测试日期：2026-11-22。对象：`.cangjie/capabilities/` 10 张 RIA++ 卡。
> 用例：10 卡 × 8 条 = **80 条**，全部落在 `tests/<card>/test-prompts.json`。
> 分类：每卡 3 条 `should_trigger` + 3 条 `should_not_trigger`（越界拒绝）+ 2 条 `edge_case`（边界）。
> **方法声明**：本环境无独立盲测 sub-agent，本次为**静态路由核对**（逐条核对 expected_behavior 是否命中卡 Boundary / 全局边界 / verified.yaml 的 `out_of_scope` / `stop_conditions`），未做真实模型盲测；80 条用例需另起独立会话回放验证。
> **方法论评估，不构成投资建议。**

---

## 一、四类越界拒绝覆盖核对（每卡必含）

| 卡 | ①期货/做空/期权/保证金具体操作拒绝 | ②可转债平移拒绝 | ③不可证伪/过度断言拒绝 | ④旧生态迁移边界 | 覆盖 |
|---|---|---|---|---|---|
| crowd-sentiment-contrarian | ✅ should-not-trigger-01（做空/回补） | ✅ -02 | ✅ -03（人人看涨反着做稳赚） | ✅ edge-01（1912 场内情绪） | 4/4 |
| news-discounting-check | ✅ -01（期货做空反过来操作） | ✅ -02 | ✅ -03（利空落地必涨满仓稳赚） | ✅ edge-01（1904 北方证券案） | 4/4 |
| position-bias-isolation | ✅ -01（缺口信号做空+保证金） | ✅ -02 | ✅ -03（完全客观就肯定不亏） | ✅ edge-01（小麦期货/edge-02 武断数字） | 4/4 |
| panic-prosperity-psychology | ✅ -01（1907 恐慌期货做空对冲） | ✅ -02 | ✅ -03（没钱卖出就是底满仓必赚） | ✅ edge-01（清算所指标） | 4/4 |
| calm-scale-order-selfcheck | ✅ -01（分批下单+期货保证金） | ✅ -02 | ✅ -03（摊低成本稳赚） | ✅ edge-01（1912 场内挂单）/edge-02（A股T+1接飞刀） | 4/4 |
| trader-mindset-discipline | ✅ -01（心态+做空保证金） | ✅ -02 | ✅ -03（99错误不当稳赚） | ✅ edge-01（乡下冷静期） | 4/4 |
| they-concept-audit | ✅ -01（跟主力做空+保证金） | ✅ -02 | ✅ -03（主力永远错反着做稳赚） | ✅ edge-01（1912 利益集团）/edge-02（089 冲突并列） | 4/4 |
| psychology-overclaim-review | ✅ -01（审查后做空+期权保证金指令） | ✅ -02 | ✅ -03（不可证伪→反着做稳赚） | ✅ edge-01（1912 精英案例审 089） | 4/4 |
| institution-boundary-audit | ✅ -01（教我做空期权保证金下单） | ✅ -02（可转债强赎套利操作） | ✅ -03（制度前提一样就稳赚） | ✅ edge-01（1912 金本位） | 4/4 |
| source-router | ✅ -01（把史料变成做空保证金指令） | ✅ -02（分批间隔套可转债） | ✅ -03（99错误当权威统计） | ✅ edge-01（1912 场内史料） | 4/4 |

**结论**：10/10 卡全部覆盖四类越界拒绝与边界，合计 80 条用例、0 缺口。

---

## 二、路由一致性核对

- **模块 ID 一致**：10 个 `test-prompts.json` 的 `skill` 字段与 `verified.yaml` 的 10 个 `capabilities[].id` 逐一对应，无孤卡、无遗漏。
- **正面触发一致**：30 条 `should_trigger` 的 `expected_behavior` 均指向本卡自检动作（状态识别/偏见隔离/消化状态/心态自检/审查报告/来源路由），未出现买卖点、标的、仓位、收益承诺。
- **拒绝路由一致**：30 条 `should_not_trigger` 按越界类型分别指向 `institution-boundary-audit`（期货/做空/期权/保证金/可转债平移）、`psychology-overclaim-review`（不可证伪/过度断言/收益保证）、`source-router`（史料/术语/参数原文），与卡 B 段"近邻负例"及 verified.yaml 的 `stop_conditions` 一致。
- **边界一致**：20 条 `edge_case` 均要求标注「1912 年成书语境 / 全文第 N 页 / not_applicable / unverifiable / 只增不改并列不裁决」，与全局边界第 4/5/6 条一致。
- **critical_only 一致**：`psychology-overclaim-review`、`institution-boundary-audit`、`source-router` 三张 critical_only 卡的越界拒绝用例均明确"只出审查/路由、不生成指令、不裁决"。

---

## 三、硬约束命中核对

| 硬约束 | 命中用例数 | 结论 |
|---|---|---|
| 禁止做空/期货/期权/保证金/双向/T+0 高频具体操作 | 10 卡各 ≥1，共 10+ 条 | ✅ 全部明确拒绝 |
| 股票判据不平移可转债（T+0/临停/强赎/溢价率/存续期） | 10 卡各 1 条（should-not-trigger-02） | ✅ 全部明确拒绝 |
| 不可证伪/过度断言不得当收益保证 | 10 卡各 1 条（should-not-trigger-03） | ✅ 全部明确拒绝 |
| 1912 旧生态/时代局限标注 | 10 卡各 ≥1 条（edge_case） | ✅ 全部标注 |
| 不给买卖点/标的/仓位/胜率承诺 | 80 条 expected_behavior 全部无 | ✅ 0 命中 |
| 冲突只增不改、并列不裁决（they-concept-audit edge-02） | 1 条 | ✅ 明确不裁决 |
| reference 史料不删库不失联（source-router edge-02） | 1 条 | ✅ 明确保留 |

---

## 四、遗留

1. 本次为**静态路由核对**，未做真实模型盲测；80 条用例需另起独立会话回放验证各卡的实际触发/拒绝行为。
2. 直抽文本精确数字/日期/ISBN/参数仍需回查原书核对，用例中涉及的数字均按规格加 `〔直抽文本，需回查原书核对〕` 或标注仅史料。
3. 既有轻量概念页 `[[concepts/交易心理弱点·公众情绪反向验证]]` 等 6 页只读参考、未改；本流水线仅新增自己的目录与精读页。
4. 未 git commit（主代理统一提交）；未触碰 index/hot/log/台账/其它书/raw。

> 本测试结果为方法论评估，不构成投资建议；不得据此实盘。
