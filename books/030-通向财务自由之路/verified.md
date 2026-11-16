# verified.md · 030《通向财务自由之路》三重验证记录

> 阶段 1.5 产物。对阶段 1 五类候选（principles 25 / frameworks 12 / cases 18 / counter-examples 15 / glossary 22，共 **92 条**）做三重验证：
> **V1 跨域可迁移性**（脱离原书语境仍可独立复用）、**V2 预测力/可证伪性**（作为方法可被样本外/失败率检验，或仅事后叙述）、**V3 独特性/排他性**（是否与库内既有资产重复或被覆盖）。
> 通过者进入阶段 1.6 晋级门；不通过者若仍可作证据则登记 `rejected/` 保留不失联，否则弃。制度层候选按 03b 硬规则**不进 rejected/**，降级 `status:reference` 挂 source-router。

## 验证总览（9 模块）

| 模块/候选 | V1 跨域 | V2 预测力/可证伪 | V3 独特性 | 处置 |
|---|---|---|---|---|
| **M1 expectancy-rmultiple**（p03-08/f07/c02-06,c13/g01-03,05-06） | ✅ | ✅（R 乘数分布可证伪；期望值有样本下限） | ✅（撒普独有 R 乘数体系） | **promoted**（state-recognition-only） |
| **M2 position-sizing**（p09-14/f05-06/c01,c07,c10/ce03/g04,08-12） | ✅ | ⚠️（思想层可迁移；期货回测参数 unverifiable） | ✅（本书第1版首创术语、核心贡献） | **promoted**（state-recognition-only） |
| **M3 risk-stop-exit**（p15-17/f04/c09/ce07/g13-14,19） | ✅ | ⚠️（止损可自检；具体倍数属曲线拟合） | ✅ | **promoted**（state-recognition-only） |
| **M4 consistency-psychology**（p01,p18-21,p25/c17-18/ce06,08,14/g15-17） | ✅ | ✅（纪律/责任自检，非收益承诺） | ✅（与 082 自我管理互补，不重叠） | **promoted**（state-recognition-only） |
| **M5 system-design-process**（p02,p22-23/f01-03,f09-11/c12/ce11方法层） | ✅ | ✅（流程自检；具体大环境预测 unverifiable） | ✅ | **promoted**（state-recognition-only） |
| **M6 cognitive-bias-check**（f08/c08/ce02/g18） | ✅ | ✅（认知自检） | ✅（本书第2章判断捷径清单独有） | **promoted**（state-recognition-only） |
| **M7 claim-audit**（p24/f12/c05,c11,c16/ce01,04,05,09,10,15/g07,20） | ✅ | ✅（批判/审查，非方法） | ✅（预测无效+unverifiable 战绩审查） | **promoted**（critical_only） |
| **M8 institution-boundary-audit**（ce12-13） | ✅ | ✅（制度前提审查） | ✅（可转债 0 命中的硬边界出口） | **promoted**（critical_only） |
| **M9 source-router**（制度层史料：c15/g21-22/ce11史料层等） | ✅ | n/a（路由兜底） | ✅ | **router**（critical_only） |
| c14 2003 年 4 只票战绩 | ✅ | ❌（纯时代个案/事后叙述/无样本量） | ⚠️ | **rejected**（作素材，保留不失联） |
| ce11 具体大环境预测（PE-通胀区间/长期熊市） | ✅ | ❌（作为独立预测方法不通过/作者自称会变） | ⚠️ | **rejected**（作全局边界注脚，保留不失联） |

> 说明：制度层候选（期货 93 / 期权 83 / 套利 58 / 做空 35 / 卖空 49 / 保证金 19 / 做市商 20 等语境，见 ce12/g21-22/c15）通过知识验证，但 `not_applicable`，按 03b 硬规则降级 `status:reference` 挂 M9 source-router，不进 rejected/、不失联。完整 92 条去向见 `destinations.json`（书根 + `.cangjie/capabilities/` 各一份）。

## 各模块三重验证纪要

### M1 expectancy-rmultiple
- V1：R 乘数、期望收益、机会因素、样本量下限、90% 胜率陷阱——脱离撒普原书仍可作任何交易系统的期望值自检框架；独立意图强（用户问「怎么算期望值 / 胜率高为什么还亏」）。
- V2：R 乘数分布可被样本外/失败率检验；作者给出样本量下限（≥30、100 更好），有可证伪空间；但书中业绩样本（弗雷德 21 笔、埃塞尔 18 笔）低于自身下限，`unverifiable`，须标注。
- V3：032/021/海龟为具体推演系统，030 是「R 乘数分布 + 期望值」认识论，独立；与 082 概率思维互补不重叠（082 是必要条件/充分条件，030 是期望值量化）。
- 结论：promoted（idea，state-recognition-only，公式原封照抄、参数仅史料）。

### M2 position-sizing
- V1：P=C/R、亏损恢复数学、风险百分比、martingale 必败、四模型——脱离期货语境仍可作风险/头寸自检；本书第 1 版首创该术语。
- V2：思想层（亏损恢复数学是硬事实、martingale 必败可证伪）；但四模型的 10 商品 10 年回测（表 14-2/4/6）为历史数据、无样本外，`unverifiable`，仅史料。
- V3：082 的控仓是 A 股具体 column（止损 10%/杠杆 0.01-0.04），030 是通用头寸规模哲学（百分比风险/波动幅度），不重叠、独立。
- 结论：promoted（idea，state-recognition-only；期货/黄金合约参数 not_applicable）。

### M3 risk-stop-exit
- V1：黄金法则、R=初始止损、止损超越噪声、MAE、四类退出——可迁移为风险保护自检。
- V2：作者自承 MAE 推「2ATR 优于 3ATR」属事后曲线拟合；紧密止损降低可靠度/增加成本——须标注，以「自检框架」而非「盈利参数」通过。
- V3：与 082 止损（具体 10% 宽度）不同，030 是「R 定义 + 噪声 + 退出分类」的认识论，独立。
- 结论：promoted（idea，state-recognition-only；ATR 倍数/百分比仅史料、不可平移可转债）。

### M4 consistency-psychology
- V1：负责、十大特征、七步纪律、错误代价、心理成本、七交易商原型——纯心理/纪律层，可迁移。
- V2：纪律自检/责任清单，非收益方法；心理成本「每周 1 错每错 2R」为作者假设、非研究，须标注。
- V3：与 083 金融心理学、082 自我管理互补不重叠——030 是「结果=期望−错误 + 七步纪律」的撒普体系，只增不改、并列登记。
- 结论：promoted（idea，state-recognition-only）。

### M5 system-design-process
- V1：14 步、六要素、入市五步骤、系统构成清单、多元系统、方法各异——流程框架可迁移。
- V2：流程自检，非收益方法；大环境具体预测（ce11）作者自承「会随新情况改变」，作为独立预测 V2 不通过（见 rejected/ce11-era.md），方法层「每月跟踪大环境 + 2-3 适配系统」晋级。
- V3：与 082 天网系统（具体技术系统）不同，030 是系统设计的方法论流程，独立。
- 结论：promoted（idea，state-recognition-only）。

### M6 cognitive-bias-check
- V1：判断捷径/偏好 13 条、前景理论两例、赌徒谬论、90% 胜率陷阱——认知自检可迁移。
- V2：认知自检，非收益方法；前景理论为心理学实验引述，可证伪空间为「是否落入偏好」。
- V3：082 是必要条件/充分条件/接受不精确，030 是撒普第 2 章的判断捷径清单（表述/可靠性/彩票/小数定律/保守主义/随机性/理解需要 + 自由度上限），独立。
- 结论：promoted（idea，state-recognition-only）。

### M7 claim-audit（critical_only）
- V1：预测无效、unverifiable 战绩、软件优化陷阱、统计假设局限、样本不足、圣杯不存在的独立审查意图强。
- V2：作为批判/审查，非方法，天然可证伪空间为「有无样本外 + 失败率 + 可复核对账」。
- V3：030 独有（R 乘数业绩全 unverifiable + 预测者业绩最差 + 样本自相矛盾），可审查任何「以案例代统计」叙事，独立。
- 结论：promoted（critical_only）。

### M8 institution-boundary-audit（critical_only）
- V1：审查任一体系的制度前提与用户 A 股单边/可转债品种冲突，独立意图强。
- V2：批判/审查，非方法；可转债 0 命中（词频实测）为硬证据。
- V3：与 M7 为「制度能不能用」vs「是不是可证伪/战绩真不真」互斥近邻，不双触发。
- 结论：promoted（critical_only）。

### M9 source-router（router，critical_only）
- 承载全部 `status:reference` 制度层史料（期货/期权/套利/做空/卖空/保证金/做市商/外汇/T+0）、历史语境、unverifiable 具体战绩、术语原文；按 03b 硬规则不进 rejected/、不失联。
- 与 8 个 promoted 模块互斥（近邻负例阶段 4 验证）。

## 不通过候选明细（rejected/）

- **c14 2003 年 4 只票 9 周 +86.25%**：V2 不通过（纯时代个案、事后叙述、无样本量、无可复核对账），V1 弱（无可迁移方法）；作素材保留不失联 → `rejected/c14-2003value.md`。
- **ce11 具体大环境预测（PE-通胀区间/长期熊市）**：V2 不通过（作为独立预测方法不可证伪、作者自称「会随新情况改变」），V3 弱（历史语境）；方法层「跟踪大环境」晋级 M5、具体数字作全局边界注脚 → `rejected/ce11-era.md`。

> 全部 92 条候选去向：promoted 8 模块 + router 1 + rejected 2（其中 ce11 方法层同时晋级 M5、史料层挂 router，属「一部分 rejected 保留不失联」允许情形，与 082 的 ce03/p20 同构）。
