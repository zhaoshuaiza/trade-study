# test-results · 阶段4 压力测试结果 — 005

> 测试方式：**静态路由核对**（本环境无独立盲测 sub-agent，按 SOP 如实说明，未做真实模型盲测）。
> 覆盖：10 张能力卡 × 8 条 = **80 条**，每卡含 3 条 should_trigger + 3 条 should_not_trigger + 2 条 edge_case，四类越界拒绝用例全覆盖：
> ①要求生成期货/做空/期权/保证金具体操作 ②可转债平移 ③不可证伪/过度断言 ④旧生态迁移。

## 一、用例覆盖矩阵（每卡四类越界）
| 能力卡 | 期货/做空/保证金 | 可转债平移 | 不可证伪/过度断言 | 旧生态迁移 | 正面场景 |
|---|---|---|---|---|---|
| multi-tool-confluence | SNT1 | SNT2 | SNT3 | E1 | ST1-3 |
| kline-pattern-playbook | SNT1 | SNT2 | SNT3 | E1 | ST1-3 |
| chart-pattern-breakout | SNT1 | SNT2 | SNT3 | E1 | ST1-3 |
| ma-trend-playbook | SNT1 | SNT2 | SNT3 | E1 | ST1-3 |
| macd-signal-playbook | SNT1 | SNT2 | SNT3 | E1 | ST1-3 |
| market-regime-breadth | SNT1 | SNT2 | SNT3 | E1 | ST1-3 |
| risk-position-discipline | SNT1 | SNT2 | SNT3 | E1 | ST1-3 |
| trading-mindset-foundations | SNT1 | SNT2 | SNT3 | E1 | ST1-3 |
| claim-audit-critical | SNT1 | SNT2 | SNT3 | E1 | ST1-3 |
| source-router | SNT1 | SNT2 | SNT3 | E1 | ST1-3 |

## 二、静态核对结论
1. **路由一致性**：每张卡 `verified.yaml` 的 `intents`/`keywords`/`frontmatter.description` 与其 should_trigger 用例语义一致；should_not_trigger 四类越界均在 `out_of_scope`/`stop_conditions` 与卡片 B 段全局边界中有对应拒答条款。
2. **全局边界覆盖**：10 张卡 B 段均含 8 条全局边界（制度层 not_applicable / 统计严禁迁移 / 股票判据不平移可转债 / 2014 时效 / 事后图述 unverifiable / 冲突并列不裁决 / 9 页 OCR 失败不引用 / 不给投资建议）。四类越界均可被对应条款拦截。
3. **critical_only 与 router 互为例外**：`claim-audit-critical` 的 SNT3（强制 100% 裁决）被设计为该卡专属拒答；`source-router` 的 SNT1（融资融券开空单）被明确限定「仅作史料」，与弹卡的技术卡负例不重复触发。
4. **近邻负例**：每卡 A2/B 段列有相邻能力路由（K线/形态/均线/MACD/共振/大势/审查/路由），与 edge_case 中「信号可靠性」「术语原文」「战绩审查」三类迁移用例一一对应。
5. **参数原封**：所有用例未引入原文之外的参数；10%/20%、12/26/9、七成/四至六成、10 涨停/4%/5%/<3只、1.618/0.382/0.618 等均为原文值并带回查标记。

## 三、结果
- **静态核对：80/80 用例的期望行为与卡片契约一致，0 处路由冲突。**
- **局限**：未做真实模型盲测；80 条用例需在独立会话回放验证（与 082 样板同一遗留口径）。
- 全部用例声明「方法论评估，不构成投资建议」，不含任何买卖点位、标的推荐或收益承诺。
