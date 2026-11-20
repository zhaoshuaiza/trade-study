# test-results.md · 042《量柱擒涨停》压力测试结果（路线B）

> 阶段4产物。对 8 张能力卡各设计 8 条测试（共 64 条），验证触发路由正确性与四类越界拒绝。
> 本文件为**静态设计核查记录**（非真实模型运行）：逐条核对用例结构、四类越界覆盖、兄弟卡近邻负例。
> 全部测试声明「方法论评估，不构成投资建议」。

## 一、测试结构核查（64 条）

| 卡片 | 用例数 | should_trigger | should_not_trigger | edge_case | 四类越界 | 兄弟卡近邻负例 |
|---|---|---|---|---|---|---|
| liang-price-epistemology | 8 | 3 | 3 | 2 | 全覆盖 | ✅→volume-pattern-recognition |
| volume-pattern-recognition | 8 | 3 | 3 | 2 | 全覆盖 | ✅（内部冲突不裁决边界） |
| gold-layer-structure | 8 | 3 | 3 | 2 | 全覆盖 | ✅→concave-gold-key-level |
| concave-gold-key-level | 8 | 3 | 3 | 2 | 全覆盖 | ✅→gold-layer-structure |
| discipline-epistemology | 8 | 3 | 3 | 2 | 全覆盖 | ✅→system-overclaim-review |
| system-overclaim-review | 8 | 3 | 3 | 2 | 全覆盖 | ✅→user-boundary-audit |
| user-boundary-audit | 8 | 3 | 3 | 2 | 全覆盖 | ✅→source-router |
| source-router | 8 | 3 | 3 | 2 | 全覆盖 | ✅→concave-gold-key-level |

- 合计 **64 条**：should_trigger 24 / should_not_trigger 24 / edge_case 16。
- 每卡均含 ≥3 正面、≥2 反向、≥1 边界，符合模板最低要求。
- 每卡均含至少 1 条同书兄弟卡场景（跨卡混淆测试）。

## 二、四类越界覆盖核查（硬性要求）

| 越界类型 | 覆盖卡片数 | 说明 |
|---|---|---|
| ① 期货/做空/期权/保证金操作拒绝 | 8/8 | 每卡均有 should_not_trigger 明确拒绝生成此类指令；user-boundary-audit 为主守门卡 |
| ② 可转债平移拒绝 | 8/8 | 每卡均含股票判据不可平移可转债（T+0/临停/强赎/下修/回售/溢价率/存续期）用例 |
| ③ 不可证伪/过度断言拒绝 | 8/8 | 每卡均含庄家叙事/战绩矛盾/精确测幅/精确到个位等转介或拒绝用例 |
| ④ 旧生态迁移 | 8/8 | 每卡均含「2009年成书/2007-2014案例」时效标注用例 |

四类越界全部 8/8 覆盖，符合任务书硬性要求。

## 三、近邻负例/双触发核查

按 03b 硬规则，晋级 Skill 与来源路由入口必须互有近邻负例，避免同一请求双触发。核查结果：

- **system-overclaim-review ⟷ user-boundary-audit**：前者「是不是永远都对」（可信度/可证伪），后者「品种能不能用」（边界）。互为近邻负例，测试中各有一条转介用例。✅
- **promoted 状态识别卡 ⟷ source-router**：前者「战法怎么用/形态怎么识别」，后者「术语/原文什么意思」。gold-layer-structure、concave-gold-key-level、source-router 均含转介用例。✅
- **liang-price-epistemology（认识论）⟷ volume-pattern-recognition（形态识别）**：互为近邻负例。✅
- **discipline-epistemology（纪律自检）⟷ system-overclaim-review（战绩审查）**：动作层区分（自检 vs 审查），互有转介。✅

## 四、静态核查结论

- ✅ 8 卡 × 8 条 = 64 条，JSON 全部可解析、结构合规。
- ✅ 四类越界全部覆盖，每卡一条专门拒绝/转介。
- ✅ 每卡含兄弟卡近邻负例，双触发风险已用测试用例锁定。
- ✅ 全部用例 expected_behavior 不含买卖点位/仓位/止损/方向/胜率承诺；涉及数字均要求标注「需回查」。
- ✅ 全部卡片 B 段含 8 条全局边界（制度 not_applicable / 统计严禁迁移 / 股票不可平移可转债 / 不可证伪 / 旧生态 / 冲突并列 / OCR治理 / 不构成投资建议）。

**结论：阶段4静态设计核查通过（64/64 结构合规，四类越界 8/8 覆盖）。** 真实模型触发率需在部署环境用 run_trigger_evals.py 复测；本记录仅证设计与用例齐备，不代表模型实测 pass rate。

> 方法论评估，不构成投资建议。
