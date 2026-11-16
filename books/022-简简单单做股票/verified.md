# verified.md · 022《简简单单做股票》三重验证记录

> 阶段 1.5 产物。对阶段 1 五类候选（98 条）做三重验证：
> **V1 跨域可迁移性**（脱离原书语境仍可独立复用？）、**V2 预测力/可证伪性**（作为方法可被样本外/失败率检验，还是仅事后叙述/不可证伪？）、**V3 独特性/排他性**（与库内既有资产重复或可被覆盖？）。
> 通过者进入阶段 1.6 晋级门；真不通过者登记 `rejected/` 保留不失联；制度/操作层 not_applicable 者按 03b 硬规则降级 `status:reference` 挂 `source-router`，不进 rejected。
> 全局：股票判据不可平移可转债；禁止生成期货/做空/期权/保证金/T+0高频具体指令；方法论评估不构成投资建议。

## 验证总览

| 模块/候选 | V1 跨域 | V2 预测力/可证伪 | V3 独特性 | 处置 |
|---|---|---|---|---|
| **M1 system-framework**（f01-f04/p01-p06/p23/g01-g06） | ✅ | ✅（认识论框架/自检，非收益承诺） | ✅（系统全图+三阶段+三特性为 022 独有组合） | **promoted**（state-recognition-only） |
| **M2 buy-point-core**（p07-p11/p14/p22/f05/f07/g10-g14/g16/c09/ce12） | ✅ | ⚠️（买点为核心=自检，买点成功率不可事前验证） | ✅（临界点+入出同源+三点共振的买点体系） | **promoted**（state-recognition-only） |
| **M3 pullback-pattern**（p15-p18/f06/f08/g08/g09/c01-c07/ce09/ce10） | ✅ | ⚠️（形态识别自检；作者自承必要条件非充分） | ✅（强势股回调两要素/三类型/企稳五信号） | **promoted**（state-recognition-only） |
| **M4 kline-confirmation-methods**（f09/f10/f11/f14/g22） | ✅ | ⚠️（确认步骤可自检；做多侧通过，做空侧 not_applicable） | ✅（K线三法/两步验证/利弗莫尔异常组合） | **promoted**（state-recognition-only） |
| **M5 price-volume-cognition**（p27/p28/f12/f13/f15/f16/f17/f19/g21） | ✅ | ⚠️（技术认知自检；「1价2量3指标4分时」为工具观） | ✅（价量/支撑阻力三分类/趋势三要素/均线组+MACD） | **promoted**（state-recognition-only） |
| **M6 position-risk-management**（p19/p20/p21/g17/g18/ce13） | ✅ | ⚠️（仓位自检框架；数值须声明不可平移可转债） | ✅（双重仓位+253加仓+资金管理四要点） | **promoted**（stock-only） |
| **M7 daily-workflow**（p12/p13/p24-p26/f18/f20/g07/g14/g15/g19/g20/c10） | ✅ | ✅（纪律动作/工作程序自检） | ✅（交易三宝+预期完整应对+看大做小+交易图谱） | **promoted**（state-recognition-only） |
| **M8 trading-psychology**（p29/p30） | ✅ | ⚠️（修养/概率心态自检，非收益方法） | ⚠️（与 082 self-management 互补不重叠；剔除纯心学本体） | **promoted**（state-recognition-only） |
| **M9 system-overclaim-review**（ce01-ce06/ce11/c11/c12） | ✅ | ✅（批判/审查，非方法） | ✅（运气归因/实盘自报/简单=稳定过度断言为 022 独有标本） | **promoted**（critical_only） |
| **M10 institution-boundary-audit**（ce07/ce12/ce14） | ✅ | ✅（制度前提审查） | ✅（期货/做空/T+0/权证/港股美股原生，含可转债0命中） | **promoted**（critical_only） |
| **M11 source-router**（ce08=status:reference 等全部制度史料） | ✅ | n/a（路由兜底） | ✅ | **router** |
| p01部分「简单=稳定」作可证伪收益命题 | ✅ | ❌（不可证伪/信念断言） | ⚠️ | **rejected**（作 M9 证据）rejected/r01-simple-stable.md |
| p05部分「一种形态抓80%」 | ✅ | ❌（无数据/不可证伪） | ⚠️ | **rejected**（作 M9 证据）rejected/r02-80pct.md |
| p30纯心学本体（心即理/致良知作为修行） | ⚠️（非交易方法论） | ❌ | ⚠️（归 hedge 库） | **rejected** rejected/r03-xinxue-ontology.md |
| 逐笔个股具体价位作可迁移参数 | ⚠️（事后叙述） | ❌（不可复现/不荐股） | ⚠️ | **rejected** rejected/r04-case-prices.md |

> 说明：制度/操作层候选（ce07/ce08/f09做空侧/f20交易图谱补记/g18-T+0/c08打板）通过知识验证，按 03b 硬规则**不进 rejected/**，降级 `status:reference` 挂 M11 source-router，不失联、不删库。此处仅列 4 条真未通过三重验证者。

## 各模块三重验证纪要

### M1 system-framework
- V1：系统全图 + 三阶段 + 系统三特性（个性化/完整一致/优势）+ 稳定获利十字诀 + 核心唯一/可变，脱离 022 仍可作任何交易系统的自检总纲；独立意图强（「怎么搭一套交易系统」）。
- V2：输出=自检框架，不承诺收益、不落成买卖点；可证伪空间为「是否覆盖四理念+五实操+三阶段+三特性」。
- V3：缠论/海龟/道氏是具体推演系统，022 是「可生成个性化系统的框架 + 三阶段修养」，独立；与 082 tianwang-framework 同构但不同书、只增不改、并列登记。
- 结论：promoted（idea，state-recognition-only）。含冲突登记：ce03 运气归因 vs p03 系统优势并列。

### M2 buy-point-core
- V1：买点核心 + 临界点 + 不赚即出 + 入出同源 + 50%原则 + 三点共振 + 强势股/龙头选股，是 A 股可落地的买点自检骨架。
- V2：买点成功率为作者自报、不可事前验证；本模块以「动作自检框架」通过，不以「盈利方法」通过。
- V3：与 082 chart-pattern（均线多排/临界点）不同——022 是「买点唯一核心 + 入出同源 + 三点共振」；与 pullback-pattern（形态识别）互补。
- 结论：promoted（stock-tech，state-recognition-only，绝不落买卖点）。ce12 右侧更优 vs 左右侧差异不大并列登记。

### M3 pullback-pattern
- V1：强势股回调形态（两要素强势/经典 + 三类型 + 企稳五信号）+ 由之衍生的趋势票/超短票盈利模式族，是 A 股可落地的形态识别自检。
- V2：作者自承「必要条件非充分」「形态细节需自己总结」，故只能作状态识别，不作胜率承诺——V2 以「识别框架」通过。
- V3：与 082 必多图形、缠论形态不重叠（022 是强势股回调特定族 + 三种类型）；案例为自报、标 unverifiable。
- 结论：promoted（stock-tech，state-recognition-only，不荐股、不承诺收益）。

### M4 kline-confirmation-methods
- V1：K线三法（触发-确认-操作）+ 两步验证法（铺垫-确认）+ 利弗莫尔异常 + 经典K线三分类，可迁移为 A 股确认动作自检；做空侧 not_applicable。
- V2：确认步骤可自检、可证伪为「是否走出确认K线」；「6点回落」参数原封、不可事前保证。
- V3：与 082 临界点/撤过五不同——022 是 K线三法+两步验证+利弗莫尔异常的确认链，独立。
- 结论：promoted（stock-tech，state-recognition-only，做多侧；做空侧史料）。

### M5 price-volume-cognition
- V1：「1价2量3指标4分时」工具观 + 支撑阻力三分类 + 趋势三要素 + 成交量场景 + 均线组10/30/60 + MACD12/26/9 + 波浪简单用，是 A 股技术认知自检框架。
- V2：技术认知「只看清当前、无预测功能」（作者自述），以工具观/认知框架通过，非预测方法。
- V3：与通用技术分析书重叠但 022 有特定取舍（仅均线+MACD、摒弃缠论江恩、三分类支撑阻力），独立且可作「精简技术工具」自检。
- 结论：promoted（stock-tech，state-recognition-only，参数原封不可平移可转债）。

### M6 position-risk-management
- V1：双重仓位（1/2试探+1/2主力）+ 253加仓 + 资金管理四要点（资金比例/平均分配/绝对止损7%/利润转存）+ 主动防御，是 A 股仓位/风控自检框架。
- V2：仅框架，数值须声明「股票判据不可平移可转债」；不承诺收益。
- V3：与 082 position-control（赛马理论/10%止损/杠杆）不同——022 是双重仓位+253+7%绝对止损+利润转存，独立。
- 结论：promoted（stock-tech，stock-only，不可平移可转债）。ce13 重仓vs试探仓冲突并列登记；T+0做T not_applicable。

### M7 daily-workflow
- V1：交易三宝 + 预期完整应对 + 看大做小 + 交易图谱四类 + 小资金翻番实践 + 操作理念主动权，是可迁移的日常执行程序自检。
- V2：工作程序自检、可证伪为「是否每日执行三宝/是否写完整应对」，非收益方法。
- V3：与 082 自我管理（八点要求/戒狂戒急）不同——022 是「交易三宝+操作计划+交易图谱+小资金翻番」的执行程序，独立。
- 结论：promoted（idea，state-recognition-only）。

### M8 trading-psychology
- V1：心学用于执行心理（诚意/事上磨/知行合一）+ 概率心态（亏钱必然/赚钱靠运气/知命），仅保留「用于交易执行纪律」的思想层。
- V2：修养/心态自检，非收益方法；纯心学本体论（心即理/致良知修行）剔除、归 hedge 库。
- V3：与 082 self-management（赢家修养叙事+佛学底色）互补不重叠——022 是阳明心学+失败者游戏心态，只增不改、并列登记。
- 结论：promoted（idea，state-recognition-only，剔除纯哲学本体）。

### M9 system-overclaim-review
- V1：审查任一交易体系的自报战绩/选择性披露/不可证伪话术，脱离 022 仍可用于审查 082/089/090 等。
- V2：审查动作本身可证伪（五漏洞逐项取证）；022 独有标本=运气归因（「赚钱主要靠运气」）vs 系统稳定获利主张张力、实盘自报表无对账、简单=稳定过度断言。
- V3：与 082 system-overclaim 同构但证据不同（022 运气归因 + 年收益自报表 + 失败归因免疫化），独立。
- 结论：promoted（critical_only）。

### M10 institution-boundary-audit
- V1：审查交易体系的制度前提与用户 A 股单边品种冲突，脱离 022 通用。
- V2：审查动作可证伪；022 原生期货/做空/期权/权证/T+0/打板/港股美股（制度词组34行）+ 可转债0命中为最直接证据。
- V3：与 082 institution-boundary 同构但 022 新增「打板/一字板/T+0做T/港股美股」越界样态，独立、并列登记。
- 结论：promoted（critical_only）。

### M11 source-router
- 承载全部 status:reference 制度/操作层史料（ce08 等）：期货/做空/期权/权证/T+0/打板/港股美股个案、K线做空侧、253做T、私有参数原文、OCR失败页注脚、全局边界注脚；保证不进 rejected/、不失联。
- 结论：router（critical_only）。
