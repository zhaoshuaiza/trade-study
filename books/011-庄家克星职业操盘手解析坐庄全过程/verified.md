# verified.md · 011《庄家克星》三重验证记录

> 阶段 1.5 产物。对阶段 1 的五类候选（**93 条**：原则 27 / 框架 14 / 案例 16 / 反例 18 / 术语 18）做三重验证：
> **V1 跨域可迁移性**（是否脱离 2003 庄股语境仍可独立复用）、**V2 预测力/可证伪性**（作为识别方法是否可被样本外/失败率检验、或仅事后叙述/过度断言）、**V3 独特性/排他性**（是否与库内既有资产重复或可被其覆盖）。
> 通过者进入阶段 1.6 晋级门；不通过者若仍可作证据则登记于 `rejected/` 并保留不失联；**制度/违法层虽 `not_applicable`，但通过知识验证，按 03b 硬规则降级 `status:reference` 挂 `source-router`，不进 `rejected/`、不失联**。

## 验证总览

| 模块/候选 | V1 跨域 | V2 预测力/可证伪 | V3 独特性 | 处置 |
|---|---|---|---|---|
| **M1 zhuangjia-stage-map**（f01/f02/f03/f13/g01/g02/g06/p01/p02/c08/c15） | ✅ | ⚠️（十阶段非必经，拟人化解释不可证伪） | ✅（庄家行为识别框架） | **promoted**（state-recognition-only） |
| **M2 position-volume-estimation**（f04/p03/p04/p05/p06/g03/c01/c13） | ✅ | ⚠️（吸货期主观，作者自承失真） | ✅（持仓量/分布测算族） | **promoted**（state-recognition-only） |
| **M3 cost-estimation-methods**（f05/p07/p08/g04/c03） | ✅ | ⚠️（六法口径不一，「可精确测算」标 unverifiable） | ✅（六法族） | **promoted**（state-recognition-only） |
| **M4 build-end-five-signals**（f06/p10/p11/p12/p13/p14/g05/c04/c05/c06/c07） | ✅ | ⚠️（五特征为必要条件非充分条件） | ✅（建仓结束识别族） | **promoted**（state-recognition-only） |
| **M5 wash-vs-distribution-10**（f07/p15–p20/g07/g08/g15/g16/c11） | ✅ | ⚠️（0 回测，拟人化心态，但十条可观察） | ✅（散户核心防线） | **promoted**（state-recognition-only） |
| **M6 distribution-warning-signs**（f08/p21/p22/p23/g08/c09/c10） | ✅ | ⚠️（「基本可确认」过度断言，须交叉验证） | ✅（出货征兆族） | **promoted**（state-recognition-only） |
| **M7 smash-authenticity-5**（f09/p24/p25/p26/g09） | ✅ | ⚠️（事后辨真假，无失败率） | ✅（砸盘真假族） | **promoted**（state-recognition-only） |
| **M8 manipulation-institution-audit**（ce01–ce07/ce18/g10/g11/g12/g17/c12/c14/f10–f12） | ✅ | ✅（制度前提审查，非方法） | ✅（坐庄违法层专项，011 独有） | **promoted**（critical_only） |
| **M9 overclaim-falsifiability-review**（ce08–ce17/c16/c13） | ✅ | ✅（批判/审查，非方法） | ✅（0 回测 + 立场摇摆 + 成本精确断言） | **promoted**（critical_only） |
| **M10 source-router**（全部 not_applicable/reference 候选 + OCR 缺页） | ✅ | n/a（路由兜底） | ✅ | **router** |
| ce09 成本可精确测算 | ✅ | ❌（六法口径不一 + 自承失真 vs 相当精确） | ⚠️ | **rejected**（作 M3/M9 证据） |
| ce10 正常利润 40% | ✅ | ❌（无样本/区间/对账 + 买卖暗示） | ⚠️ | **rejected**（作 M9 证据） |
| ce11 稳赚不赔/必将收获 | ✅ | ❌（收益承诺） | ⚠️ | **rejected**（作 M9 证据） |
| ce14 标准学院模式 | ✅ | ❌（与「有的庄家无试盘/无初升」冲突） | ⚠️ | **rejected**（作 M1/M9 证据） |
| ce16 放量不涨基本可确认 | ✅ | ❌（绝对化断言，无失败率） | ⚠️ | **rejected**（作 M6/M9 证据） |
| c02 新股整理数月再介入 | ⚠️（纯操作建议/时代个案） | ⚠️ | ✅ | **rejected**（作 M2 素材，不晋级） |

> 说明：制度/违法层候选（ce01–ce05、ce18、g10–g12、g17、c12、c14、f10–f12）按 03b 硬规则不进 `rejected/`，降级 `status:reference` 挂 M10 source-router 不失联；此处仅列 ce09/ce10/ce11/ce14/ce16/c02 为「独立方法不成立 / 过度断言 / 纯操作建议」的 rejected 样例。完整 93 条去向见 `destinations.json`。

## 各模块三重验证纪要

### M1 zhuangjia-stage-map
- V1：坐庄十阶段 + 试盘目的 5 条 + 相邻阶段区别，脱离 2003 语境仍可作「判断庄家处于哪一段」的观察框架；独立意图强（用户问「现在处于建仓还是出货」）。
- V2：输出契约 = 状态识别清单，不承诺收益、不落买卖点；可证伪空间为「是否列足可观察依据（盘口/K线/量/时空）」。但「标准模式」与「有的庄家无某阶段」冲突（ce14）、拟人化庄家心态不可证伪（ce12）须写入 Boundary。
- V3：`wiki/sources/庄家克星（麻道明）` 与 [concepts/庄家坐庄流程] 有同主题概念页；但本卡是**六阶段能力卡的输出契约（状态识别清单）**，与概念页只增不改、并列登记，不叠加结论；089 主力操盘手法立场部分重叠，只增不改。
- 结论：promoted（idea，state-recognition-only；「怎么做某阶段」🚫 not_applicable）。

### M2 position-volume-estimation
- V1：持仓分布 20%/80%/30%/30%/20% + 持仓量 20%–80%/50%–70% + 公式 + 换手率 + 股东户数法，脱离原书仍可作「判断控盘程度」的识别框架。
- V2：识别测算，非收益方法；作者自承「吸货期选定失误会造成失真」（ce15），故标「参数为框架、非精确值」；不承诺收益。
- V3：与 [concepts/庄家持仓量测算]、[concepts/筹码分布CYQ] 同主题；只增不改、并列登记、不叠加结论。
- 结论：promoted（stock-tech，state-recognition-only；不迁移可转债）。

### M3 cost-estimation-methods
- V1：六法（平均价/换手率100%/最低价+15%–30%/股价分档/SSL/三点均值）可作「估算庄家成本区」的识别框架。
- V2：六法口径不一、依赖主观选期与密集区，作者称「相当精确」但自承「失真」（ce09/ce15）→ 标 `unverifiable`；以「自检框架」通过，不以「精确方法」通过。
- V3：与 [concepts/庄家持仓成本测算]、[claims/庄家持仓成本可精确测算] 同主题；只增不改、并列登记，本卡明确标该主张 `unverifiable`。
- 结论：promoted（stock-tech，state-recognition-only；第⑥式 OCR 符号损坏原值照抄、回查原书）。

### M4 build-end-five-signals
- V1：建仓结束五特征可作「是否接近拉升前的吸货尾声」状态识别。
- V2：作者自述「具备特征之一，可初步判断」（必要条件非充分条件）；原文「必将收获财富」（ce11）为收益承诺须封死。
- V3：与 [concepts/庄家建仓结束识别] 同主题；只增不改、并列登记。
- 结论：promoted（stock-tech，state-recognition-only；收益承诺封死）。

### M5 wash-vs-distribution-10
- V1：十区别（10 日均线/20%/50%/100%/45°/三天不回补/缩量跌 vs 放量滞涨/2–3 根阴/内外盘等）脱离 2003 语境仍可作散户自保的识别清单；独立意图极强。
- V2：0 回测、0 失败率，拟人化庄家心态（ce12）不可证伪；但十条多为**可观察盘面依据**，以「风险识别自检」通过，不以「稳赚不赔方法」通过（ce11 封死）。
- V3：**散户最关键防线**，与 [concepts/洗盘与出货的区别] 同主题；只增不改、并列登记、不叠加结论；089 主力意图叙事可作审查对象。
- 结论：promoted（stock-tech，state-recognition-only；绝不落成买卖点）。

### M6 distribution-warning-signs
- V1：六征兆（目标达到/该涨不涨/消息增多/利好频传/放量不涨/脱离价值）可作「头部风险识别」清单。
- V2：「放量不涨基本可确认」（ce16）为绝对化断言 → 标「须多判据交叉，不单因一条下结论」。
- V3：与 M5 互补（M5 是细分区别，M6 是征兆清单）；与 [concepts/出货征兆] 类页面只增不改。
- 结论：promoted（stock-tech，state-recognition-only；「应该考虑出货」交易指令封死）。

### M7 smash-authenticity-5
- V1：砸盘真假五辨可作「末端风险识别」清单；独立意图（用户问「这是真砸盘还是假砸盘」）。
- V2：事后辨真假、无失败率；对敲量属操纵层史料（ce05）；「抢反弹/补仓」（ce04）封死。
- V3：与 [concepts/砸盘真假辨别] 同主题；只增不改、并列登记。
- 结论：promoted（stock-tech，state-recognition-only）。

### M8 manipulation-institution-audit（critical_only）
- V1：审查「坐庄/跟庄/散户操作技巧/做空」制度违法层与用户 A 股单边、可转债品种的冲突，独立意图强；011 独有（坐庄=操纵市场，违法层）。
- V2：批判/审查，非方法；天然可证伪空间为「制度是否允许 / 是否生成了交易指令」。
- V3：与 082/084 的期货制度前提审查同构但**依据不同**（011 是操纵市场违法层 + 跟庄买卖指令）；与 089 主力立场部分重叠，可作审查工具。
- 结论：promoted（critical_only）；制度层候选按 03b 降级 reference 挂 M10。

### M9 overclaim-falsifiability-review（critical_only）
- V1：审查「0 回测 / 成本可精确测算 / 正常利润 40% / 稳赚不赔 / 拟人化庄家心态 / 立场摇摆 / 十阶段标准冲突」的独立意图强（用户问「这套识别体系是不是永远都对」）。
- V2：作为批判/审查，非方法；可证伪空间为「有无样本外 + 失败率统计」。
- V3：011 独有（立场摇摆 + 坐庄违法层 + 成本精确断言）；可审查 089 及任何「以案例代统计」的跟庄叙事。
- 结论：promoted（critical_only）。

### M10 source-router（router）
- 承载全部 `status:reference` 坐庄操作史料、跟庄买卖技巧史料、做空层、术语、历史图例、参数卡、OCR 失败页（第 53/85/124/144/146 页）与全局边界注脚；按 03b 硬规则不进 rejected/、不失联。

## 不通过候选明细（rejected/）
- **ce09 持仓成本可精确测算**：V2/V3 不通过（六法口径不一 + 自承吸货期失真 vs「相当精确」「可以断定」）；作 M3/M9 证据 → `rejected/ce09-cost-precise.md`（保留不失联）。
- **ce10 正常利润 40% / 目标位以下都赚钱**：V2 不通过（无样本/区间/对账 + 买卖暗示）→ `rejected/ce10-profit-40pct.md`。
- **ce11 稳赚不赔 / 必将收获财富裂变**：V2 不通过（收益承诺）→ `rejected/ce11-steady-profit.md`。
- **ce14 标准学院模式**：V2 不通过（与「有的庄家无试盘/无初升」冲突）→ `rejected/ce14-standard-flow.md`。
- **ce16 放量不涨基本可确认出货**：V2 不通过（绝对化断言、无失败率）→ `rejected/ce16-volume-no-rise.md`。
- **c02 新股整理数月后再介入**：V1 弱（纯操作建议/时代个案，无可迁移识别方法）→ `rejected/c02-new-stock-timing.md`。

> 制度/违法层候选（ce01–ce05、ce18、g10–g12、g17、c12、c14、f10–f12）按 03b 硬规则降级 `status:reference` 挂 M10 source-router，**不进 rejected/、不失联**；完整 93 条去向见 `destinations.json`。
