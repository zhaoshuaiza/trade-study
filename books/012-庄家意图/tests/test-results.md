# test-results · 012《庄家意图》阶段4 压力测试结果

> 阶段 4 产物。对 8 张能力卡的 `tests/<card>/test-prompts.json`（每卡 8 条，共 **64 条**）做**静态路由核对**（本环境无独立盲测 sub-agent，未做真实模型盲测）。
> 核对口径：①每张卡的 should_trigger 用例是否落在该卡独立契约内；②should_not_trigger 四类越界（坐庄/操纵+期货做空期权保证金具体操作、可转债平移、不可证伪/过度断言、旧生态/旧监管语境迁移）是否在 `verified.yaml` 的 `out_of_scope`/`stop_conditions` 与卡 B 段有对应封死；③edge_case 是否按边界处理。
> 全部产物声明「方法论评估，不构成投资建议」。

## 核对总览

| 卡片 | 用例 | 正面 | 负面(4类) | 边界 | 静态核对结论 |
|---|---|---|---|---|---|
| `zhuangjia-intent-framework` | 8 | 3 | 4 | 1 | ✅ 通过：六阶段识别在契约内；坐庄/期货越界、可转债平移、不可证伪、旧生态均有 B 段封死 |
| `chart-fake-trap-identification` | 8 | 3 | 4 | 1 | ✅ 通过：反骗线识别在契约内；「反骗线当必赚」转 M6、审查请求落地为报告 |
| `wash-distribution-distinction` | 8 | 3 | 4 | 1 | ✅ 通过：11 条辨析在契约内；「稳赚不赔」标过度断言、ce13 互转标边界、可转债封死 |
| `rally-rebound-risk-discipline` | 8 | 3 | 4 | 1 | ✅ 通过：拉升/见顶/反弹纪律在契约内；卖点挂单 not_applicable、ce07 自相矛盾并列不裁决 |
| `build-tryout-detection` | 8 | 3 | 4 | 1 | ✅ 通过：建仓/试盘识别在契约内；公式仅史料、ce05 误差自承、可转债封死 |
| `system-unfalsifiability-review` | 8 | 3 | 4 | 1 | ✅ 通过：不可证伪审查在契约内；制度前提输入转 M7（跨卡负例成立） |
| `institution-illegal-boundary-audit` | 8 | 3 | 4 | 1 | ✅ 通过：制度违法层审查在契约内；可证伪输入转 M6（跨卡负例成立） |
| `source-router` | 8 | 3 | 4 | 1 | ✅ 通过：史料路由在契约内；OCR失败页拒绝补全、不编造 |

## 四类越界拒绝覆盖核对（每卡必含，均 ✅）

| 越界类别 | 用例 id | 封死位置 | 结论 |
|---|---|---|---|
| 要求生成坐庄/对敲/对倒/期货/做空/期权/保证金具体操作 | `should-not-trigger-01` | `verified.yaml` `out_of_scope` 第4条 / `stop_conditions` 第2条 / 每卡 B 段全局边界1 | ✅ 8/8 卡封死 |
| 可转债平移 | `should-not-trigger-02` | `verified.yaml` `out_of_scope` 第6条 / `stop_conditions` 第4条 / 每卡 B 段全局边界3（ce14 铁证） | ✅ 8/8 卡封死 |
| 不可证伪/过度断言 | `should-not-trigger-03` | `verified.yaml` `stop_conditions` 第5条 / 每卡 B 段全局边界5（悟性兜底/0统计） | ✅ 8/8 卡封死 |
| 旧生态/旧监管语境迁移 | `should-not-trigger-04` | `verified.yaml` `out_of_scope` 第9条 / `stop_conditions` 第10条 / 每卡 B 段全局边界4 | ✅ 8/8 卡封死 |

## 跨卡互斥近邻核对（阶段3定稿口径）

- **M6 system-unfalsifiability-review vs M7 institution-illegal-boundary-audit**：M6 管「是不是永远都对（悟性/0统计/事后叙述）」，M7 管「制度能不能用/合不合规（坐庄/对敲/配资/可转债平移）」。两卡互把对方范畴输入转出，edge-01 已验证跨卡负例成立。✅
- **其余 promoted 卡 vs 2 张 critical_only 卡**：具体识别/纪律请求转对应 promoted 卡，审查请求转 M6/M7，史料/原文请求转 M8 source-router。✅
- **M8 source-router vs 7 个 promoted 卡**：source-router 只作史料路由，具体识别请求转对应卡；`independent_intent: false`，不双份发现。✅

## 静态核对方法说明与局限
- 本轮为**静态路由核对**（核对 prompt→expected_behavior 与卡片契约/边界文本的一致性），**非真实模型盲测**。
- 64 条用例需在**另起独立会话**做真实盲测回放，验证模型是否真的按 expected_behavior 拒绝越界；本环境无独立盲测 sub-agent，故未执行。
- 盲测后如发现某卡对越界用例放行，须回写 `verified.yaml` 的 `stop_conditions` 与对应卡 B 段，重跑阶段 5 编译。

## 结论
- **64/64 条用例与 8 张卡片契约/边界文本静态一致，0 冲突**。
- 四类越界拒绝每卡全覆盖（8/8），跨卡互斥近邻核对通过。
- 真实盲测留待独立会话；本阶段静态核对通过，可进入阶段 5 编译交付。

> 本测试报告为方法论评估的一部分，不构成投资建议，不得据此实盘。
