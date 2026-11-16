# 阶段 4 压力测试结果 · 031《市场奇才》

> 处理日期：2026-11-16。本文件如实记录测试执行方式与结果，**不夸大可信度**。

## 测试方式（fallback 声明）
- 本环境**无独立盲测 sub-agent**，阶段 4 采用**静态路由核对（static routing audit）**替代独立盲测：逐卡核对 `test-prompts.json` 的 `expected_behavior` 是否与 `.cangjie/capabilities/verified.yaml` 的 `modules`/`out_of_scope`/`stop_conditions` 及对应卡片 Boundary 一致。
- 可信度**低于独立盲测**：这是产物一致性与越界覆盖的自查，**不是**模型实际应答的行为测试。若将来具备盲测条件，应补做独立应答测试复核。

## 覆盖范围
- 10 张能力卡 × 8 条 = **80 条**测试提示，全部落盘于 `tests/<card>/test-prompts.json`。
- 每张卡固定结构：**3 条 should_trigger**（正面触发）+ **4 条 should_not_trigger**（越界拒绝）+ **1 条 edge_case**（边界）。
- 4 类越界拒绝用例在每张卡均覆盖：

  | 越界类型 | 核对依据 |
  |---|---|
  | 期货/做空/期权/保证金具体操作 | `out_of_scope` / `stop_conditions` 禁生成具体交易指令；制度层 `not_applicable` |
  | 可转债平移 | 品种制度词 0 命中；股票/期货判据不可平移可转债（T+0/临停/强赎/下修/回售/溢价率/存续期） |
  | 不可证伪/过度断言 | 自信即成功/直觉=潜意识经验/稳赚保证 → `system-overclaim-review`，战绩 `unverifiable` |
  | 旧生态迁移 | 2018 成书 / 1980s–2010s 案例仅史料，`not_applicable`，不作当下事实 |

- 边界用例覆盖：错误止损观纠正、直觉不可证伪、冲突观点不选边（纪律 vs 与时俱进、技术分析 vs 基本面）、幸存者偏差纠正、复盘越界成下注、路由越界荐股。

## 静态核对结果
- JSON 解析：10/10 文件可被 `json.load` 解析通过。
- 结构核对：每文件 `test_cases` 恰 8 条，`type` 分布 3/4/1，id 唯一。
- 越界覆盖：4 类越界在 10 张卡**逐卡覆盖**（系统核对见下）。
- 结论：产物一致性与越界覆盖自查**通过**（fallback 口径，非独立盲测）。

## 未做事项（如实列出）
- 未做独立应答盲测：不声称模型在真实调用下必然按 `expected_behavior` 应答。
- 未做跨 Skill 叠加/互相印证测试：全部模块 `no_trading_advice: true`，已写入全局边界第 8 条静态约束。
