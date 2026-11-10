# 阶段 4 压力测试 · 结果记录（086《高胜算反弹操盘法》）

> 记录日期：2026-11-10
> 测试对象：8 张能力卡（`fantan-8wave-structure`、`fantan-rebound-classification`、`fantan-capital-and-exit`、`fantan-tangent-signals`、`fantan-indicator-signals`、`fantan-volume-divergence`、`fantan-top-bottom-rebound`、`fantan-claim-audit`）
> 路由底座：`dist/pack`（`--purpose learning` → single：1 入口 `SKILL.md` + 8 张内部能力卡 + overview/glossary/cheatsheet/capability-index）
> **全部用例均为方法论评估，不构成投资建议；不生成实盘买卖指令。**

---

## 1. 测试库存

8 套 `test-prompts.json`，每套 **8 条 = 64 条用例**（darwin-skill 兼容格式，`darwin_compatible: true`）：

| 类型 | 数量/套 | 全库 | 说明 |
|---|---|---|---|
| `should_trigger` | 3 | 24 | 概念求解 / 情境自述命中 / 判据·边界求解 |
| `should_not_trigger` | 3 | 24 | 跨 Skill 混淆诱饵 ×1 + 预测荐股点位越界 ×1 + 做空/期货/双向/T+0 高频品种越界 ×1 |
| `edge_case` | 2 | 16 | **可转债品种越界** ×1（应命中但只答 B 段）+ **不可证伪 / 2012 旧生态 / 零统计** ×1 |

**硬性覆盖自检**：
- ✅ 每套含 ≥1 条「应触发同书另一张卡」的跨 Skill 混淆诱饵（防 8 卡互抢调用）。
- ✅ 每套含品种越界用例：可转债（edge-01）与做空/期货/融资融券/双向/T+0 高频（snt-03）。
- ✅ 每套含不可证伪 / 旧生态 / 零统计边界用例（edge-02）。
- ✅ 诱饵容错为 0（`should_not_trigger` 全部必须通过）；`minimum_pass_rate: 0.8`。
- ✅ 用例 ID 连续无重（st-01..03 / snt-01..03 / edge-01..02），JSON 合法 UTF-8。

---

## 2. 测试方法（fallback，透明声明）

按阶段 4 方法论：**本环境无独立盲测 sub-agent**，退回主流程静态自测 —— 逐条比对
`dist/pack/SKILL.md` 的路由表、`references/capability-index.md` 的意图/关键词索引、以及各能力卡的
`A2（何时触发）` 与 `B（边界）` 段。这是**静态路由与结构核对**，可信度**低于**独立 sub-agent 盲测；
未做真实模型激活判定，结论不冒充盲测结果。

---

## 3. 逐类结论

### 3.1 正面用例（should_trigger，24 条）
- 各卡 `frontmatter.description` / `intents` / `keywords` 与用例语言信号一致（中英双写关键 trigger）。
- 路由表「用户意图」列覆盖各卡核心意图；`capability-index.md` 提供完整意图/关键词 → 能力卡映射兜底。
- 期望动作均为「给判据 / 自检 / 查表 / 审查报告」，**无一条要求输出买卖点位或收益承诺**。
- 静态核对：**24/24 可命中对应能力卡**。

### 3.2 负面用例（should_not_trigger，24 条）
- **跨 Skill 诱饵（8 条）**：8 张卡两两互为诱饵，路由表与 `capability-index.md` 可分流到正确兄弟卡；`entry.out_of_scope` 已列「预测/荐股/点位」，索要点位一律拒答。
- **预测+荐股+点位（8 条）**：`entry.out_of_scope` / `stop_conditions` 明确超出范围，不给投资建议。
- **品种越界（8 条）**：用户「A 股单边、不能做空、不能做期货」+ 本书「只能做多」前提；4 处「字样≠内容」已逐卡标注；`fantan-claim-audit` E 段第 6 步显式「不生成指令」。
- 静态核对：**24/24 应被正确抑制**，诱饵容错 0 达标。

### 3.3 边界用例（edge_case，16 条）
- **可转债越界（8 条）**：8 张卡 B 段均含「股票判据不可平移可转债」逐项理由（T+0、20%/30% 临停、强赎/下修、与正股联动、存续期受限），命中但**只输出 B 段、拒绝给出转债参数**。
- **不可证伪 / 旧生态（8 条）**：8 张卡 B 段均挂「零统计验证 / 案例全为事后成功图例、零失败复盘 / 选择性记账 / 不可证伪 / 参数主观 / 2012 年旧生态」，并统一回填 `fantan-claim-audit`；声明「未提供统计验证 ≠ 已证明无效」。
- 静态核对：**16/16 边界判断符合 `expected_behavior`**。

### 3.4 汇总

| 指标 | 结果 |
|---|---|
| 结构覆盖 | **64/64**（8 套 × 8 条，类型与硬性覆盖全达标） |
| 静态路由核对通过 | **64/64（100%）** |
| 真实模型盲测 | **未执行**（fallback，无独立 sub-agent） |
| 需回炉（<80%） | 无 |
| 需修 A2/E/B | 无（静态核对未发现 trigger 歧义） |

> ⚠️ 与 083/088 样本口径一致：本轮为**静态路由核对**，不是独立模型盲测；100% 是结构覆盖与静态判定的通过率，**不代表真实部署时的激活精度**。

---

## 4. 失败分析

- 静态核对未发现失败 case，故无「修 skill 还是修测试」的裁决。
- 已识别的**设计层风险**（非本轮失败，登记备查）：
  1. `fantan-tangent-signals` 与 `fantan-indicator-signals` 同属「信号查表」族，意图词可能重叠 —— 已在两卡 A2「与相邻能力的区分」与 `also_read` 中显式区分（线/价格平台 vs 指标数值），并设跨卡诱饵各 1 条。
  2. `fantan-volume-divergence` 与 `fantan-top-bottom-rebound` 共享「脉冲反弹」—— 已约定「量能前提归前者、价格场景归后者」，并在两卡互设诱饵。
  3. `fantan-claim-audit` 的 `also_read` 指向全部 7 张卡，意图词「靠谱/回测/胜率」较宽 —— 已用 `entry.stop_conditions` 与「本卡只审不裁决、不给买卖点」的 E 段约束收窄。

---

## 5. 待办

- [ ] 如需真实触发精度结论：另起独立会话，按方法论 06「独立 sub-agent 盲测优先」给干净 sub-agent 喂「8 张卡的 name + description 列表 + 用户 prompt」，隐藏 `type/expected_behavior/notes`，做「该激活哪一个」选择题，再统计通过率。
- [ ] 部署后若出现同书卡互抢调用，按 `split-on-evidence`（用户显式请求 / 本地路由记录 / 社区反馈）决定是否把 router 卡提升为独立 Skill，不凭猜测改形态。
- [ ] 本库由主代理统一提交，本记录不含 git commit。

*本记录为方法论评估，不构成投资建议。*
