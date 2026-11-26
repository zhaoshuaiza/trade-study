# verified.md · 020《一看就懂的日本蜡烛图技术全图解》三重验证记录

> 阶段 1.5 产物。对阶段 1 的五类候选（**93 条**：原则 26 / 框架 14 / 案例 16 / 反例 15 / 术语 22）做三重验证：
> **V1 跨域可迁移性**（是否脱离原书语境仍可独立复用）、**V2 预测力/可证伪性**（作为方法是否可被样本外/失败率检验、或仅事后叙述）、**V3 独特性/排他性**（是否与库内既有资产重复或可被其覆盖）。
> 通过者进入阶段 1.6 晋级门；不通过者若仍可作证据则登记于 `rejected/` 并保留不失联，否则弃。制度层候选按 03b 硬规则**不进 `rejected/`**、降级 `status:reference` 挂 `source-router`。

## 验证总览

| 模块/候选 | V1 跨域 | V2 预测力/可证伪 | V3 独特性 | 处置 |
|---|---|---|---|---|
| **M1 candlestick-foundation-boundary**（p01/p02/p03/p22/p26/f01/f12/g01/g02/g22） | ✅ | ✅（边界自检，非收益承诺） | ✅（020 独有「工具非系统+不给目标价」自设边界） | **promoted**（state-recognition-only） |
| **M2 continuation-pattern-recognition**（p04/p09/p24/f03/c16/g03/g04） | ✅ | ⚠️（形态识别非预测，作者自承规则非固定） | ✅（第二章持续形态族） | **promoted**（state-recognition-only） |
| **M3 reversal-pattern-recognition**（p14/p23/f04/f05/c01-c05/c07-c09/c12/g05-g12/g15） | ✅ | ⚠️（演化谱系识别，非胜率承诺；阈值需回查） | ✅（60+ 反转形态演化谱系，020 主线） | **promoted**（state-recognition-only） |
| **M4 doji-recognition**（p08/p25/f06/c13/g13/g14） | ✅ | ✅（不确定性预警自检） | ✅（第四章十字线专章） | **promoted**（state-recognition-only） |
| **M5 confirmation-riskreward-discipline**（p05/p06/p07/p13/p16/f02/c06） | ✅ | ✅（等确认+风险收益比，作者自认） | ✅（全书反复强调的纪律，独立于具体形态） | **promoted**（state-recognition-only） |
| **M6 integration-framework**（p10/p11/p12/p15/p17/p18/f07-f11/g16-g19） | ✅ | ⚠️（综合框架非收益承诺；参数原封照抄） | ✅（第五章四工具综合，含反对参数神话洞见） | **promoted**（state-recognition-only） |
| **M7 candlestick-overclaim-review**（p21/ce01-ce06/ce11/ce12） | ✅ | ✅（批判/审查，非方法） | ✅（020 独有「营销话术 vs 自设边界」矛盾 + 0 统计） | **promoted**（critical_only） |
| **M8 institution-boundary-audit**（p19/p20/ce07-ce10） | ✅ | ✅（制度前提审查） | ✅（做空/卖出话术与用户铁律直接冲突 + 可转债 0 命中） | **promoted**（critical_only） |
| **M9 source-router**（f13/f14/c10/c11/c15/ce13/g20/g21，8 条 status:reference） | ✅ | n/a（路由兜底） | ✅（史料不失联） | **router** |
| c14 上证 2245→1515→1758 示例 | ⚠️（纯旧数据个案） | ❌（无样本/区间/对账） | ⚠️ | **rejected**（仅史料，保留不失联） |
| ce14 70% 非趋势无出处 | ✅ | ❌（无文献/样本） | ⚠️ | **rejected**（作 M7 证据，保留不失联） |
| ce15 宁可错杀一千不可操作 | ✅ | ❌（判定标准松紧不一） | ⚠️ | **rejected**（作 M7 证据，保留不失联） |

> 说明：制度层候选（f13/f14/c10/c11/c15/ce13/g20/g21）按 03b 硬规则不进 `rejected/`，降级 `status:reference` 挂 M9 source-router 不失联；完整 93 条去向见 `destinations.json`。

## 各模块三重验证纪要

### M1 candlestick-foundation-boundary
- V1：蜡烛图基础（阳线/阴线/实体/影线绘制）+ 三大边界（工具非系统、不给目标价、需确认与止损）脱离 020 仍可作任何 K 线学习的自检总纲；独立意图强（用户问「蜡烛图到底是什么、能不能直接给买卖点」）。
- V2：输出契约=基础认知 + 边界自检，不承诺收益、不落成买卖点；可证伪空间为「是否声明工具非系统/不给目标价/需确认/止损」。
- V3：与库内尼森《日本蜡烛图技术》、酒田 78 条、罗振文蜡烛图为**不同书**（不串书）；020 独有「作者自设边界 vs 封面营销话术」张力，独立。
- 结论：promoted（stock-tech/idea，state-recognition-only）。

### M2 continuation-pattern-recognition
- V1：第二章持续形态族（窗口/跳空并列/三法/三兵/停顿/分手/三线直击）的「定义 + 趋势背景 + 缺口/实体判据」可脱离原书作形态状态识别；含做空话术分支 not_applicable。
- V2：作者自承「严格形态难见、技巧是分析方法非固定规则」（ce03），故只能作状态识别、不能作胜率承诺——V2 以「识别框架」通过。
- V3：与第三章反转族互补（一为沿原趋势、一为可能反转）；与库内其它蜡烛图书不互相印证。
- 结论：promoted（stock-tech，state-recognition-only）。

### M3 reversal-pattern-recognition
- V1：第三章 60+ 反转形态的演化谱系（待人→切入→插入→刺透→抱线；星线族→弃婴；孕线→十字孕线等）可独立复用为「当前形态处于哪个强度档」的状态识别；趋势背景决定含义是核心。
- V2：大量精确阈值（70%/40%/10% 等）无样本外验证且多为 OCR 产物，须原封照抄 + 回查；「必涨/必跌」话术转 M7 审查——V2 以「识别框架」通过，不以「盈利方法」通过。
- V3：020 反转形态族条目数量与演化谱系组织为独有；与 082/090 不重叠；同书内持续族（M2）互补。
- 结论：promoted（stock-tech，state-recognition-only，绝不落成卖点）。

### M4 doji-recognition
- V1：第四章十字线专章（开=收=供需平衡、顶部比底部可靠、蜻蜓/墓碑/长腿/三星）脱离品种制度可迁移为不确定性预警状态识别。
- V2：十字线是「预警」非「预测」，作者自承下跌趋势中十字线常丧失反转作用（p25）——V2 以预警自检通过。
- V3：独立专章结构为 020 独有组织方式；与 M3 星线族互补（十字线为星线特例）。
- 结论：promoted（idea+stock-tech，state-recognition-only）。

### M5 confirmation-riskreward-discipline
- V1：「单根/双根需次日确认」「确认越多回报越薄」「反转须指向主要趋势」「理想形态罕见不可强求」——纯纪律/认识论，脱离任何品种可迁移。
- V2：可证伪空间为「是否输出了未见确认就下结论、是否权衡风险收益比」；非收益方法。
- V3：全书跨章节反复出现（第一章缺点、第三章各条、第五章总结），是独立于具体形态的元纪律；与 083 交易心理不同（此为形态确认纪律）。
- 结论：promoted（idea，state-recognition-only）。

### M6 integration-framework
- V1：第五章蜡烛图 + 支撑阻挡/极性转换 + 均线 + 百分比回撤 + 摆动指数的综合框架，脱离 020 可作多工具相互验证的自检清单；含「均线滞后/参数非最优/回撤是倾向非铁律」的反参数神话洞见。
- V2：仅框架，参数原封照抄 + OCR 回查；交叉/背离信号仅作状态识别，不承诺收益。
- V3：与库内 082 天网系统（自创系统）、海龟（机械化系统）不同——020 是「工具组合相互验证」的初级框架，独立。
- 结论：promoted（stock-tech，state-recognition-only）。

### M7 candlestick-overclaim-review（critical_only）
- V1：审查「封面极高准确度/伏击涨停 vs 正文工具非系统/不给目标价」矛盾、0 统计、示意图代证据、阈值无验证、确认信号免疫化、拟人化叙事——独立意图强（用户问「这本书说的必胜形态可信吗」）。
- V2：作为批判/审查，非方法；天然可证伪空间为「有无样本外+失败率统计」。
- V3：020 独有批判点（营销话术 vs 自设边界的 self-contradiction），可审查任何「以图例代统计」的 K 线叙事；与 M8 为「是不是过度断言」vs「制度能不能用」互斥近邻。
- 结论：promoted（critical_only）。

### M8 institution-boundary-audit（critical_only）
- V1：审查任一 K 线体系（含 020 自身）的做空/卖出/期货/期权话术与用户 A 股单边品种冲突，独立意图强。
- V2：批判/审查，非方法；可转债 0 命中是硬证据。
- V3：与 M7 为「制度能不能用」vs「是不是永远都对」互斥近邻；与 082 institution-boundary-audit 同构但证据不同（020 为股票 K 线、无期货原生、做空话术仅零星）。
- 结论：promoted（critical_only）。

### M9 source-router（router）
- 承载全部 `status:reference` 制度层史料（做空/卖出点位话术、期货期权语境、罕见形态史料、OCR 失败页占位、本间宗久史料、威科夫 70% 说法），按 03b 硬规则不进 rejected/、不失联。
- 与 8 个 promoted 模块互斥（近邻负例阶段 4 验证）。

## 不通过候选明细（rejected/）
- **c14 上证 2245→1515→1758 回撤示例**：V1 弱（纯旧数据个案、无年份/区间/对账、2245 实为 2001 年高点），作 M6 计算框架的历史素材但不晋级 → `rejected/c14-shanghai-index.md`（保留不失联）。
- **ce14 70% 非趋势说法**：V2 不通过（无文献出处/样本区间/数据表，且为外部引用非本书统计），作 M7「无出处数字」证据 → `rejected/ce14-70pct.md`。
- **ce15 宁可错杀一千**：V2 不通过（与「近似十字线周围有小实体则意义不大」并存，判定松紧不一、不可操作），作 M7「极端态度不可操作」证据 → `rejected/ce15-overcaution.md`。

> 制度层候选（f13/f14/c10/c11/c15/ce13/g20/g21）按 03b 硬规则降级 `status:reference` 挂 M9 source-router，**不进 rejected/、不失联**；完整 93 条去向见 `destinations.json`。
