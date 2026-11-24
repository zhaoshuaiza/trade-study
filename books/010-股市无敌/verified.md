# verified.md · 010《股市无敌》三重验证记录

> 阶段 1.5 产物。对阶段 1 的五类候选（92 条）做三重验证：
> **V1 跨域可迁移性**（是否脱离原书语境仍可独立复用）、**V2 预测力/可证伪性**（作为方法是否可被样本外/失败率检验、或仅事后叙述）、**V3 独特性/排他性**（是否与库内既有资产重复或可被其覆盖）。
> 通过者进入阶段 1.6 晋级门；不通过者若仍可作证据则登记于 `rejected/` 并保留不失联，否则弃。

## 验证总览

| 模块/候选 | V1 跨域 | V2 预测力/可证伪 | V3 独特性 | 处置 |
|---|---|---|---|---|
| **M1 equivolume-energy-box**（p01–p05/f01/f02/c01–c03/g03/g04） | ✅ | ⚠️（放量突破阻力可自检；「最快最轻松」不可证伪） | ✅（010 独有等量图/能量盒族） | **promoted**（state-recognition-only） |
| **M2 arms-index-breadth**（p06–p09/f03/f04/c12/g01/g02） | ✅ | ⚠️（宽度指标可自算；作者自承不能精确定位反转） | ✅（阿姆斯指数为 010 独有名牌工具） | **promoted**（state-recognition-only） |
| **M3 eom-oscillator**（p10–p12/f05/f06/c04/c05/g05–g08） | ✅ | ⚠️（计算可迁移；寻优曲线拟合、作者自承不独立使用） | ✅（把等量图量化为振荡器，独有） | **promoted**（state-recognition-only） |
| **M4 vama-volume-weighted-ma**（p13–p15/f07/f08/c06/c07/g09） | ✅ | ⚠️（以量代时间思想可迁移；均线组合非系统） | ✅（成交量加权均线，与常规均线书不同） | **promoted**（state-recognition-only） |
| **M5 volume-trend-cycle**（p02/p16–p19/f09/f10/c08/c09/g10–g13） | ✅ | ⚠️（潮流/波浪状态识别；周期股数已失效大半、比例无统计） | ✅（源于道氏但加成交量维度） | **promoted**（state-recognition-only） |
| **M6 bull-bear-top-bottom**（p20–p23/f11/f12/c10/g14–g16） | ✅ | ⚠️（核对表可自检；历史归纳无统计检验） | ✅（表 9.1/9.2/9.4/9.5 独有核对表） | **promoted**（state-recognition-only） |
| **M7 stock-selection-holding-discipline**（p24–p26/f13/f14/c13/c14/c16/g17/g18） | ✅ | ⚠️（三阶段/持仓三问可自检；不落买卖点） | ✅（吸货三阶段+持仓纪律独有组合） | **promoted**（state-recognition-only） |
| **M8 overclaim-review**（ce01–ce09/ce15） | ✅ | ✅（批判/审查，非方法；天然可证伪空间为有无样本外/成本） | ✅（010 独有营销话术+寻优忽略佣金+自承非系统） | **promoted**（critical_only） |
| **M9 institution-boundary-audit**（ce10/ce14） | ✅ | ✅（制度前提审查） | ✅（美国股市原生含卖空/期货/股指期货/T+0，与用户铁律冲突） | **promoted**（critical_only） |
| **M10 source-router**（ce11/ce12/ce13/ce16/g19/g20） | ✅ | n/a（路由兜底） | ✅ | **router** |
| ce01 股市致胜法宝 | ✅ | ❌（过度断言/不可证伪） | ⚠️ | **rejected/ce01-success-claim.md**（作 M8 证据） |
| ce02 最快最轻松赚钱途径 | ✅ | ❌（过度断言） | ⚠️ | **rejected/ce02-fastest-way.md**（作 M8 证据） |
| ce03 单一股票寻优最优参数 | ✅ | ❌（曲线拟合/无样本外） | ⚠️ | **rejected/ce03-curve-fit.md**（作 M8 证据） |
| c11 1984 回档 | ⚠️（纯历史个案） | ⚠️ | ⚠️ | **rejected/c11-1984retrace.md**（作素材） |
| c15 1990 康柏/爱通个案 | ⚠️（纯时代个案） | ⚠️ | ⚠️ | **rejected/c15-compaq-eaton.md**（作素材） |

> 说明：制度层候选（ce11/ce12/ce13/ce16/g20）按硬规则不进 `rejected/`，降级 `status:reference` 挂 `source-router`（M10）不失联；此处仅列 ce01/ce02/ce03 为「双重登记证据」rejected 样例（同时作为 M8 证据于 destinations.json 标 promoted），余制度层统一归 M10。

## 各模块三重验证纪要

### M1 equivolume-energy-box
- V1：等量图（横轴成交量）+ 盒形识别阻力/放量突破，脱离 010 仍可作任何有量价数据的品种的状态识别自检；独立意图强（用户问「什么是能量盒 / 怎么识别放量突破阻力」）。
- V2：输出契约=状态识别清单，不承诺收益；但作者「最快最轻松赚钱途径」（ce02）不可证伪、标 unverifiable，故 V2 以「自检框架」通过，不以「盈利方法」通过。
- V3：与 082（均线/形态定式）、032/021（K线/形态）、088（市场轮廓）不重叠；010 以盒形+成交量为独有维度。
- 结论：promoted（stock-tech，state-recognition-only，绝不落成买点）。

### M2 arms-index-breadth
- V1：AI 宽度指标脱离美股语境仍可用同类算法（涨跌家数/成交量比）作市场状态识别；计算框架可迁移。
- V2：作者自承「不能精确定位反转、不能综合考虑所有因素」（ce07），故只作宽度自检、不作择时；参数原封照抄、极端 2.50/0.50 仅史料。
- V3：阿姆斯指数是 010 独有名牌工具，库内无同类宽度卡；与 089 主力叙事立场不同（重整体宽度而非主力）。
- 结论：promoted（state-recognition-only）。

### M3 eom-oscillator
- V1：EOM = MPM÷盒形比率的计算脱离 010 可独立复用为量价振荡指标自检。
- V2：作者自承「EOM 不应当作为独立工具使用」（p11）；寻优以单股票历史、忽略佣金（ce03/ce04），故 V2 以「辅助指标自检」通过，不以「独立信号机」通过。
- V3：把等量图量化为振荡器为 010 独有；与常规量价指标（OBV 等）不重叠。
- 结论：promoted（state-recognition-only，参数原封、不迁移可转债）。

### M4 vama-volume-weighted-ma
- V1：「以成交量单位代替时间给价格加权」脱离品种制度可迁移为指标设计思路。
- V2：作者自承「移动均线本身不足以形成方法体系、须组合使用」（p14）；寻优曲线拟合（ce03），故只作思路自检、不作机械信号。
- V3：成交量加权均线为 010 独有；与 082 的标准化时间均线不同。
- 结论：promoted（state-recognition-only，参数仅史料）。

### M5 volume-trend-cycle
- V1：潮流/波浪/波纹三分（源于道氏）与「以量计周期」脱离品种制度可迁移为状态识别思路。
- V2：浪长约 2:1、周期 160/80/7/1200 亿股均为历史图表归纳、无统计检验，作者自承周期已丧失效用大半；故只作状态识别自检，不作周期择时。
- V3：与道氏理论/波浪理论同源但加成交量维度（以量代时间、成交量周期），不互相印证、并列登记。
- 结论：promoted（state-recognition-only，参数原封、不迁移可转债）。

### M6 bull-bear-top-bottom
- V1：表 9.1/9.2/9.4/9.5 核对表脱离 010 可作任何市场的牛熊/顶底状态识别清单；独立意图强（用户问「怎么判断顶部/底部」）。
- V2：核对表为历史归纳、无统计检验；「盘整:反转≈2:1」无样本量；故只作状态识别，不作概率承诺。
- V3：四张核对表为 010 独有；与 088 市场轮廓状态识别同构但独立。
- 结论：promoted（state-recognition-only，不落卖点/买点）。

### M7 stock-selection-holding-discipline
- V1：吸货三阶段形态、持仓三问、目标测算、发现错误立即清仓——脱离 010 可作 A 股选股/持仓纪律自检；独立意图强。
- V2：输出契约=自检/纪律清单，不输出具体下单/仓位；失败案例 c16 提供反面素材；作者不设机械止损的立场须并列登记（与库内海龟 2N 止损等冲突时不裁决）。
- V3：与 082 控仓·股票 column、海龟系统化选股/加仓不同；010 是「量价形态 + 持仓心理纪律」组合。
- 结论：promoted（state-recognition-only，卖空侧问句不生成卖空指令）。

### M8 overclaim-review（critical_only）
- V1：审查「股市致胜法宝/最快最轻松赚钱途径/单一股票寻优忽略佣金/自报战绩无对账/自承非系统而是原则」的独立意图强（用户问「这套工具是不是可复现系统、这些战绩能不能信」）。
- V2：作为批判/审查，非方法；天然可证伪空间为「有无样本外+失败率+成本计入」。
- V3：010 独有（营销式过度断言 + 参数寻优忽略佣金 + 自承非系统而是原则），可审查任何「以寻优代验证」叙事。
- 结论：promoted（critical_only）。

### M9 institution-boundary-audit（critical_only）
- V1：审查任一体系（尤其 010 自身）的制度前提与用户 A 股单边品种冲突，独立意图强。
- V2：批判/审查，非方法。
- V3：010 为美国股市原生，含卖空/融券/保证金/股指期货/T+0 日内（卖空 68/期货 26），且可转债 0 命中（ce14）——「制度层全面 not_applicable」的产品化出口。
- 结论：promoted（critical_only）。

### M10 source-router（router）
- 承载全部 `status:reference` 制度层史料（ce11/ce12/ce13/ce16/g20）、术语（g19 恐惧综合症）与全局边界注脚；按硬规则不进 rejected/、不失联。

## 不通过候选明细（rejected/）
- **ce01 股市致胜法宝**：V2/V3 不通过（过度断言、无成功/失败统计、不可证伪）；作 M8 证据 → `rejected/ce01-success-claim.md`（保留不失联）。
- **ce02 最快最轻松赚钱途径**：V2/V3 不通过（营销式过度断言）；作 M8 证据 → `rejected/ce02-fastest-way.md`。
- **ce03 单一股票寻优最优参数**：V2/V3 不通过（曲线拟合、无样本外、忽略佣金）；作 M8 证据 → `rejected/ce03-curve-fit.md`。
- **c11 1984 回档**：V1 弱（纯历史个案、事后叙述、无可迁移方法），作素材不晋级 → `rejected/c11-1984retrace.md`。
- **c15 1990 康柏/爱通个案**：V1 弱（纯时代个股个案），作素材不晋级 → `rejected/c15-compaq-eaton.md`。

> 制度层候选（ce11/ce12/ce13/ce16/g20）按硬规则降级 `status:reference` 挂 M10 source-router，**不进 rejected/、不失联**；完整 92 条去向见 `destinations.json`。
