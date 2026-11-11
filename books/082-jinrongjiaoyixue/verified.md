# verified.md · 082《金融交易学·第三卷》三重验证记录

> 阶段 1.5 产物。对阶段 1 的五类候选（87 条）做三重验证：
> **V1 跨域可迁移性**（是否脱离原书语境仍可独立复用）、**V2 预测力/可证伪性**（作为方法是否可被样本外/失败率检验、或仅事后叙述）、**V3 独特性/排他性**（是否与库内既有资产重复或可被其覆盖）。
> 通过者进入阶段 1.6 晋级门；不通过者若仍可作证据则登记于 `rejected/` 并保留不失联，否则弃。

## 验证总览

| 模块/候选 | V1 跨域 | V2 预测力/可证伪 | V3 独特性 | 处置 |
|---|---|---|---|---|
| **M1 tianwang-system-framework**（f01/p26/p18/p02/p05） | ✅ | ✅（认识论框架，非收益承诺） | ✅（082 独有总框架） | **promoted** |
| **M2 chart-pattern-long-only**（f03/f02/f05/g02/g03/g04/g18/p03/p04/p19） | ✅ | ⚠️（必要条件≠充分条件，作者自承） | ✅（A 股做多形态族） | **promoted**（state-recognition-only） |
| **M3 stock-selection-methodology**（f06/g06/p12/c12/c13） | ✅ | ⚠️（选股思路非公式，事后回溯） | ✅（黑马集中营思路） | **promoted**（state-recognition-only） |
| **M4 position-control-stock**（f07/f12/g05/g13/p07/p08/c15） | ✅ | ⚠️（股票 column 10% 止损/0.01–0.04 杠杆，仅框架） | ✅（含股票 column，区别于 084） | **promoted**（stock-only） |
| **M5 macro-perspective**（f09/f10/g15/g16/p12） | ✅ | ✅（大局观自检） | ✅ | **promoted** |
| **M6 probability-epistemology**（p04/p11/p22/p24） | ✅ | ✅（概率思维/认知边界） | ✅ | **promoted** |
| **M7 self-management-cultivation**（p13/p14/p15/p16/p17/g10/g17） | ✅ | ✅（修养自检） | ✅（与 083 互补不重叠） | **promoted** |
| **M8 system-overclaim-review**（ce01/ce02/ce04/ce05/ce07/ce08/ce10/ce15/p20/p21） | ✅ | ✅（批判/审查，非方法） | ✅（082 独有过度断言审查） | **promoted**（critical_only） |
| **M9 institution-boundary-audit**（ce11/ce12/ce13/g11/f04/f08/f10/f13/g14/c09/c10/c11） | ✅ | ✅（制度前提审查） | ✅（重于 084 因期货原生） | **promoted**（critical_only） |
| **M10 source-router**（全部 not_applicable/reference 候选） | ✅ | n/a（路由兜底） | ✅ | **router** |
| p20 华山一条道 | ✅ | ❌（过度断言/不可证伪） | ⚠️（与条条大路冲突） | **rejected**（作 M8 证据） |
| p21 圣杯绝对存在 | ✅ | ❌（不可证伪断言） | ⚠️ | **rejected**（作 M8 证据） |
| ce03 早年两次清盘线 | ✅ | ⚠️ | ⚠️（仅立场局限证据） | **rejected**（作 M8 证据） |
| c04 1999 五一九 | ⚠️（纯时代个案） | ⚠️ | ✅ | **rejected**（作素材，不晋级） |
| c05 2003 五朵金花 | ⚠️（纯时代个案） | ⚠️ | ✅ | **rejected**（作素材，不晋级） |
| ce11 2018/旧生态时代局限 | ✅ | ❌（作为独立方法不通过） | ⚠️ | **rejected**（作全局边界注脚） |

> 说明：制度层候选（f04/f08/f10/f13/g11/g14/c09/c10/c11）按 03b 硬规则不进 `rejected/`，降级 `status:reference` 挂 `source-router`（M10）不失联；此处仅列 ce11 为「独立方法不成立」之 rejected 样例，余制度层统一归 M10。

## 各模块三重验证纪要

### M1 tianwang-system-framework
- V1：趋势跟踪总框架 + 六大法则 + 右侧弃左侧，脱离 082 仍可作任何趋势品种的自检总纲；独立意图强（用户问「怎么搭一套趋势系统」）。
- V2：输出契约=自检框架，不承诺收益、不落成买卖点，可证伪空间为「是否覆盖前四环开仓/后两环离场」。
- V3：032/021/缠论/海龟为具体推演系统，082 是「框架总论 + 六大法则」，不互相印证、独立；与 088 状态识别同构但独立。
- 结论：promoted（stock-tech/idea，state-recognition-only）。

### M2 chart-pattern-long-only
- V1：必多图形（周均五顺多排/日均七顺）+ 临界点（撤+过五/十五/二十五）是 A 股可落地的「做多形态识别」自检；但必空图形（f04）not_applicable。
- V2：作者自承「必要条件≠充分条件、无 100% 胜算」（ce15），故本模块只能作状态识别，不能作胜率承诺——V2 以「自检框架」通过，不以「盈利方法」通过。
- V3：与 032/021/缠论形态不重叠（082 是均线多排 + 临界点的特定族）；与 M1 互补（M1 总纲、M2 形态）。
- 结论：promoted（stock-tech，state-recognition-only，绝不落成卖点）。

### M3 stock-selection-methodology
- V1：选股方法论（选股结果框定范围/集体趋势/领头羊/肉眼过滤/回溯vs当下）可落地 A 股思路；具体通达信公式/参数仅史料。
- V2：选股「思路」非「公式」，不可证伪为收益方法，但可作「是否先看指数/板块环境」自检——V2 以自检框架通过。
- V3：与 089 主力意图叙事立场相反（082 重指数环境而非主力），可作审查 089 工具；独立。
- 结论：promoted（stock-tech，state-recognition-only）。

### M4 position-control-stock
- V1：股期汇债四级控仓·**股票 column**（10% 止损宽度、杠杆 0.01–0.04、查表下单）是 A 股股票可落地的控仓自检框架；期货/外汇/国债 column（f08）not_applicable。
- V2：仅框架（风险预算/标准化头寸），数值须声明「股票判据不可平移可转债」；不承诺收益。
- V3：区别于 084（纯期货，制度层全封死）——082 含可落地的 A 股股票 column，是 082 独有贡献。
- 结论：promoted（stock-tech，stock-only，声明不可平移可转债）。

### M5 macro-perspective
- V1：周图如父/指数如母/月周日志微四级图表/只跟集体趋势，脱离品种制度、可迁移。
- V2：大局观自检（先看大势/指数环境），非收益方法。
- V3：与 088 大局观状态识别同构但独立。
- 结论：promoted（idea）。

### M6 probability-epistemology
- V1：必要条件vs充分条件/盈亏同源/正确交易vs赚钱交易/接受不精确不完美/胜率难超30%（假设性），脱离品种制度可迁移。
- V2：概率思维/认知边界自检，非收益方法。
- V3：与 083 认知偏差互补、不重叠；独立。
- 结论：promoted（idea）。

### M7 self-management-cultivation
- V1：八点要求/戒狂戒急戒忧戒惧/例行公事恬淡无争/毋意毋必毋固毋我/勇于负责，纯修养、可迁移。
- V2：修养自检/纪律清单，非收益方法；剔除佛学修行底色（附录二不晋级）。
- V3：与 083 交易心理同类但 082 是赢家第一人称修养叙事+佛学底色，只增不改、并列登记。
- 结论：promoted（idea）。

### M8 system-overclaim-review（critical_only）
- V1：审查「圣杯/华山一条道过度断言 + 无回测 + 自报战绩 + 选择性记账 + 零失败复盘」的独立意图强（用户问「这套体系是不是可复现系统」）。
- V2：作为批判/审查，非方法，天然可证伪空间为「有无样本外+失败率统计」。
- V3：082 独有（圣杯/华山一条道过度断言 + 跨市场双向交易者立场），可审查 089/090 及任何「以案例代统计」叙事。
- 结论：promoted（critical_only）。

### M9 institution-boundary-audit（critical_only）
- V1：审查任一体系（尤其 082 自身、088/089/090）的制度前提与用户 A 股单边品种冲突，独立意图强。
- V2：批判/审查，非方法。
- V3：重于 084 的 premise-audit（082 期货原生内容更多：做空/期权/杠杆/套利/保证金全有），是「制度层全面 not_applicable」的产品化出口。
- 结论：promoted（critical_only）。

### M10 source-router（router）
- 承载全部 `status:reference` 制度层史料/参数卡/期货个案/私有术语/代客机制与全局边界注脚；按 03b 硬规则不进 rejected/、不失联。

## 不通过候选明细（rejected/）
- **p20 华山一条道**：V2/V3 不通过（过度断言「有且仅有一种盈利模式」、与「条条大路通罗马」冲突、不可证伪）；但作为 M8 system-overclaim-review 的「过度断言」证据引用，不以独立卡晋级 → `rejected/p20-huashan.md`（保留不失联）。
- **p21 圣杯绝对存在**：V2/V3 不通过（不可证伪断言）；作 M8 证据 → `rejected/p21-shengbei.md`。
- **ce03 早年两次清盘线**：仅作 M8「立场局限/规训边界」证据，不以独立卡晋级 → `rejected/ce03-clearingline.md`。
- **c04 1999 五一九 / c05 2003 五朵金花**：V1 弱（纯时代个案、事后叙述、无可迁移方法），作素材不晋级 → `rejected/c04-519.md` / `rejected/c05-wuduo.md`。
- **ce11 2018/旧生态时代局限**：作为独立方法 V2/V3 不通过，作全局边界注脚，不以独立卡晋级 → `rejected/ce11-era.md`。

> 制度层候选（f04/f08/f10/f13/g11/g14/c09/c10/c11）按 03b 硬规则降级 `status:reference` 挂 M10 source-router，**不进 rejected/、不失联**；完整 87 条去向见 `destinations.json`。
