# GLOSSARY · 030《通向财务自由之路》术语词典（双轴归属标注）

> 来源：`candidates/glossary.md`（22 条）与术语表（OCR 页 365-375）。本表逐条标注**双轴归属**：
> - ✅ **晋级**（思想层，可迁移）→ 对应 promoted 能力卡。
> - 🚫 **not_applicable**（制度/操作层：期货/做空/期权/保证金/做市商/套利/外汇/T+0）→ 仅史料，挂 `source-router`，禁止生成任何具体交易指令。
> - 引用统一「OCR 页 N」。第 74 页（行 2484）`[OCR失败]` 不引用、不编造。参数原封不动照抄、不优化、不迁移。**方法论评估，不构成投资建议。**

---

### g01 R 值 / R 乘数（R value / R multiple）　✅ 思想层（transferable）
- 作者定义：R 值=给定头寸承担的初始风险，定义为初始止损；R 乘数=以初始风险表示交易结果，10R=利润是初始风险 10 倍；任何系统可由其 R 乘数分布表示（OCR 页 372）。
- 双轴归属：核心概念，晋级 `expectancy-rmultiple`。

### g02 期望收益（expectancy）　✅ 思想层（transferable）
- 作者定义：通过很多交易可预测的平均收益，最好以「每 1 美元风险赚多少」表示；= R 乘数分布的平均 R 值（OCR 页 367）。
- 双轴归属：核心概念，晋级 `expectancy-rmultiple`。

### g03 总期望值（expectunity）　✅ 思想层（transferable）
- 作者定义：期望收益 × 机会；0.6R × 100 次/年 = 60R（OCR 页 367）。
- 双轴归属：核心概念，晋级 `expectancy-rmultiple`。

### g04 财务自由（financial freedom）　✅ 思想层（transferable）
- 作者定义：潜在收入（运作资产产生）> 支出的经济状态；月支出 $4000 / 资产月入 $4300 即自由（OCR 页 367-368）。
- 双轴归属：状态识别概念，晋级 `position-sizing`（目标设定）。

### g05 可靠度 / 命中率（reliability / hit rate）　✅ 思想层（transferable）
- 作者定义：赢的频率；60% 可靠度 = 60% 时间赢；可靠度 ≠ 期望收益（OCR 页 369）。
- 双轴归属：晋级 `expectancy-rmultiple`（期望值构成）。

### g06 回报—风险比率（reward-to-risk ratio）　✅ 思想层（transferable）
- 作者定义：账户平均收入（一般按年）÷ 峰谷最大损失，>3 为不错；也可指平均盈利交易 ÷ 平均损失交易（OCR 页 372）。
- 双轴归属：晋级 `expectancy-rmultiple`（期望值构成）。

### g07 负期望收益系统（negative expectancy system）　✅ 思想层（审查反例）
- 作者定义：长期永不赚钱；含高可靠度但偶发巨亏者（如卡西诺游戏）（OCR 页 370）。
- 双轴归属：反例概念，晋级 `claim-audit`。

### g08 低风险思想（low risk idea）　✅ 思想层（transferable）
- 作者定义：正期望收益，在允许短期出现最坏情形的风险水平交易，以便实现长期期望收益（OCR 页 370）。
- 双轴归属：核心概念，晋级 `position-sizing`。

### g09 头寸规模确定（position sizing）　✅ 思想层（transferable）
- 作者定义：成功交易六关键要素中最重要者；本书第 1 版新创术语，指系统中真正决定能否实现目标的部分，决定整个过程要有多大头寸；多以当前资本为基础（OCR 页 371）。
- 双轴归属：核心概念，晋级 `position-sizing`。

### g10 百分比风险模型（percent risk model）　✅ 思想层（transferable）
- 作者定义：通过将每个头寸风险控制在资本一定百分比来确定头寸规模的模型（P=C/R）（OCR 页 371、341-343）。
- 双轴归属：晋级 `position-sizing`；公式仅史料、不落地买卖。

### g11 百分比波动幅度模型（percent volatility model）　✅ 思想层（transferable）/ 🚫 参数史料
- 作者定义：通过将每个头寸波动幅度控制在资本一定百分比来确定头寸规模的模型（OCR 页 371、344-345）。
- 双轴归属：概念晋级 `position-sizing`；黄金合约等参数 `not_applicable`、仅史料挂 source-router。

### g12 等值单位模型 / 每固定金额交易一单位模型　✅ 思想层（比较素材）
- 作者定义：等值单位=每头寸买进相等金额；每固定金额交易一单位=每固定金额买一个单位（如每 $25000 买 100 股或 1 合约）（OCR 页 367、374）。
- 双轴归属：作四模型比较素材，晋级 `position-sizing`。

### g13 最大不利偏移（maximum adverse excursion, MAE）　✅ 思想层（transferable）
- 作者定义：一次交易过程中由于不利于该头寸的价格波动造成的最大亏损（OCR 页 369）。
- 双轴归属：晋级 `risk-stop-exit`；「2ATR 优于 3ATR」属曲线拟合须标注（转 claim-audit）。

### g14 平均真实波幅（average true range, ATR）　✅ 思想层（transferable）/ 🚫 参数史料
- 作者定义：过去 X 天真实波幅的平均数；真实波幅=max(今高−今低, 今高−昨收, 昨收−今低)（OCR 页 365、344）。
- 双轴归属：概念晋级 `risk-stop-exit`；具体倍数 2.7-3.4×ATR 等参数仅史料、不可平移可转债。

### g15 心理成本（psychological cost）　✅ 思想层（transferable）
- 作者定义：交易成本四类之一（佣金/执行成本/税收/心理成本），作者称可能是最重要的成本（错误导致损失）（OCR 页 317-320）。
- 双轴归属：晋级 `consistency-psychology`；数字为作者假设须标注。

### g16 心理演练（mental rehearsal）　✅ 思想层（transferable）
- 作者定义：在实际行动之前预先在大脑中筹划一个事件或策略的心理过程（OCR 页 369）。
- 双轴归属：晋级 `consistency-psychology`（七步纪律）。

### g17 模拟（modeling）与 NLP　✅ 思想层（transferable）
- 作者定义：模拟=确定顶级业绩如何实现并传授；NLP=班德勒与格林德发展的心理训练形式，撒普机构用于模拟交易/系统开发/头寸/财富积累（OCR 页 369-370）。
- 双轴归属：晋级 `consistency-psychology`（心理层）。

### g18 赌徒谬论（gambler's fallacy）　✅ 思想层（transferable）
- 作者定义：相信一连串赢之后会输、一连串输之后会赢的观点（OCR 页 368）。
- 双轴归属：晋级 `cognitive-bias-check`。

### g19 预期最大亏损度（largest expected equity drop, LEED）　✅ 思想层（transferable）
- 作者定义：加拉赫描述风险限制的术语，交易商/投资者能够忍受的最大资本下跌（假定明天就发生）（OCR 页 369）。
- 双轴归属：晋级 `risk-stop-exit`（史料概念）。

### g20 圣杯系统（Holy Grail System）　✅ 思想层（审查反例）
- 作者定义：能完美追随市场、总正确、巨大收益无损失的系统——不存在；圣杯真正含义是秘密在你自身（OCR 页 368）。
- 双轴归属：晋级 `claim-audit`（过度断言反例）。

### g21 套利 / 期货 / 期权 / 做空 / 保证金 / 外汇 / 做市商　🚫 not_applicable
- 作者定义：术语表载 arbitrage/futures/option/short/margin/forex/market maker 等定义（借贷方差价、商品期货合约、到期买卖权、卖空、杠杆定金、外汇市场、双向报价经纪人）（OCR 页 365-374）。
- 双轴归属：全面 `not_applicable`，降级 `status:reference` 挂 `source-router`，仅作史料、禁生成具体交易指令。

### g22 内在日 / 缺口 / 价差交易 / 转手倒卖　🚫 not_applicable
- 作者定义：术语表 related 日内/跨市场/做市商高频操作术语（inside day / gap / spreading / scalping）（OCR 页 368-373）。
- 双轴归属：`not_applicable` 史料，挂 `source-router`。

---

> 说明：以上 22 条术语的双轴归属已登记于 `destinations.json`（g01-g22），与 9 个能力模块的映射一致。全部术语在能力卡中以「状态识别 / 自检 / 史料」方式呈现，不落地为可转债/股票买卖判据。方法论评估，不构成投资建议。
