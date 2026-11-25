---
name: stock-quant-7strategies
description: |
  《股票量化交易的7个策略》（拉里·康纳斯 / Connors Research，中国青年出版社 2020）的方法论评估入口。
  阶段 0 判定：短期量化行为金融策略书（恐惧买入贪婪卖出），七个策略为美股 ETF/股票/做空/VIX 期货/期权/杠杆 ETN 原生；
  回测为卖方自报（无样本外 / 不计佣金价差 / 匿名二次验证 / 私有 CRSI 无公式 / 剔除极端日），可转债 0 命中。
  用户交易铁律为主做可转债 + 股票、A 股单边、不能做空 / 期货 / 期权、不做 T+0 高频 → 本书按
  「制度层不做但保留」处理：不删、不移出、不拒绝入库，全量建库保留以备将来；
  制度层全面 not_applicable，思想层 / 状态识别才晋级为自检卡。
  当用户想识别恐慌中的流动性漏洞、理解底部为何是卖压停止、审查自己的交易对手是谁、
  反思追高与锚定、核对多信号共振的关联风险、理解止损局限，或想审查一套「90%–97% 胜率」
  卖方回测叙事是否可信时使用。
  ⚠️ 全部输出仅为方法论评估 / 状态识别 / 自检 / 纪律 / 批判性研究，不得据此实盘；
  不提供买卖点位、不荐股、不生成实盘指令；禁止生成任何做空 / 期权 / 期货 / 保证金 / 双向 /
  T+0 高频具体交易指令；不构成投资建议。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.stock-quant-7strategies
  cangjie.capability-count: 8
  cangjie.entrypoint-count: 1
---
# 股票量化交易的7个策略 — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 不提供买卖点位 / 买入卖出价位 / 止损位数值 / 仓位比例 / 资金分配方案 / 标的推荐。
- 不荐股、不推荐任何标的、不作涨跌判断与行情预测、不输出方向判断。
- 不生成任何实盘买卖指令，不输出「何时买 / 何时卖 / 买多少」。
- ⚠️ 禁止生成任何做空 / 卖空 / 期权 / 期货 / 保证金 / 杠杆 / 双向 / T+0 高频具体交易指令：崩盘卖空、量化恐慌做空 VXX、VXX 趋势做空、TPS 做空版、看跌/看涨期权、风险逆转价差、VIX 期货、SOXL/UVXY 杠杆产品、日内跳空买入。
- 不迁移任何原文参数为可转债 / 股票买卖判据：RSI 2/4 周期与 <30/<25/<20/>55/>70、200 日均线、CRSI ≥90/<15/≥70/<30、52 周高点 + 回调 7%/10%、1-2-3-4 与 2-3-5 比例、VXX 5 周期均线与 10/30 均线交叉，一律原样照抄、仅作史料。
- 不把股票 / ETF / 波动率产品判据平移到可转债（T+0 / 20%-30% 临停 / 强赎 / 下修 / 回售 / 溢价率 / 存续期）。
- 不给胜率 / 失败率 / 获利承诺 / 精确性承诺 / 保本话术；不把 90%–97% 自报胜率、自报战绩、事后图表当有效性证据。
- 不与 082 / 002 / 084 / 083 / 032 / 021 / 缠论 / 海龟 / 089 互相印证或叠加结论；冲突只增不改、并列登记。
- 不把 2018 年成书 / 中文版 2020 / 1993–2018 案例当作 2026 年 A 股 / 可转债的当下事实。
- 不引用 20 页 [OCR失败]（11/19/25/104–108/131–133/137/140–142/148–152）、不替作者补全内容、不编造案例或结论。

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 本书是短期量化行为金融策略书（恐惧买入贪婪卖出）；七个策略为美股 ETF/股票/做空/VIX 期货/期权/杠杆 ETN 原生；回测 0 / 样本外 0 / 失败率 0 / 可转债 0 命中。
2. 全部输出仅为方法论评估 / 状态识别 / 自检 / 纪律 / 批判性研究，不得据此实盘；不给投资建议、不生成实盘买卖指令 / 买卖点位 / 胜率或获利承诺。
3. 行为因素（恐惧/贪婪）是优势源，技术指标只是尺子；指标参数原封照抄、仅作史料，不迁移 A 股/可转债。
4. 制度 / 操作层全面 not_applicable：做空、卖空、期权、VIX 期货、保证金、杠杆、VXX/UVXY/XIV/SOXL、T+0 日内一律仅作史料、禁生成交易指令。
5. 禁止生成任何做空 / 卖空 / 期权 / 期货 / 保证金 / 杠杆 / 双向 / T+0 高频具体交易指令。
6. 股票 / ETF 判据不可平移可转债（T+0 / 20%-30% 临停 / 强赎 / 下修 / 回售 / 转股溢价率 / 存续期）；本书可转债 0 命中。
7. 冲突只增不改、并列登记、不裁决：测试不用止损 vs 我也用止损、不计佣金价差 vs 执行成本要做功课、多策略同触发=机会 vs 关联风险=风险。
8. 战绩口径如实分开：卖方自报回测（无样本外 / 不计成本 / 匿名验证 / 私有指标 / 剔除极端日）全部标 unverifiable；案例全为事后图表叙述。
9. 引用统一「OCR 页 N」；20 页 [OCR失败] 不引用、不编造；精确数字加〔OCR识别产物，参数/数字需回查原书核对〕、原封照抄。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 恐慌下跌时到底该看什么，怎么判断是不是流动性漏洞；真正的底部是买家涌入还是卖压停止；为什么多天连续下跌比单日暴跌更值得关注；恐惧为什么会传染、社交媒体怎么放大它；fear liquidity gap / selling exhaustion / panic state recognition | references/capabilities/fear-liquidity-gap.md | references/capabilities/counterparty-audit.md、references/capabilities/backtest-overclaim-review.md |
| 为什么先要判断趋势再谈买卖，200 日均线到底起什么作用；怎么避免临场猜测、把方法写成固定规则；胜率很高时该怎么保持敬畏、9% 错误意味着什么；读一本策略书前该先核对哪些方法论契约；trend filter / fixed rules discipline / 9 percent errors | references/capabilities/trend-filter-discipline.md | references/capabilities/fear-liquidity-gap.md、references/capabilities/backtest-overclaim-review.md |
| 这笔交易我的对手方是谁、他为什么在此刻卖出；VXX 五类买家都是谁、这种画像怎么迁移；怎么识别一个产品是不是结构上就注定亏钱；期货溢价和波动率溢价到底在说什么；counterparty audit / structural decay / who is on the other side | references/capabilities/counterparty-audit.md | references/capabilities/fear-liquidity-gap.md、references/capabilities/risk-correlation-stoploss.md |
| 创新高的股票我总想追，是不是有认知偏差；52 周高点锚定效应到底说什么；为什么说不要急于追逐突破、要耐心等回拉；学术研究里的锚定点怎么用到自己身上；52-week high anchoring / chase breakouts bias | references/capabilities/new-high-anchor-bias.md | references/capabilities/fear-liquidity-gap.md、references/capabilities/trend-filter-discipline.md |
| 越跌越买是不是好纪律，怎么避免情绪化加仓；比例进近 1-2-3-4 / 2-3-5 的思想是什么；为什么最后一档最难执行；分批建仓的纪律该怎么自检；scaling into positions discipline / averaging down self-check | references/capabilities/scaling-discipline.md | references/capabilities/trend-filter-discipline.md、references/capabilities/risk-correlation-stoploss.md |
| 好几个策略同时发出信号，是不是风险被放大了；关联风险怎么看，行业/全球/市场关联有什么区别；止损真的能保护我吗，跳空怎么办；书里说止损伤害、又说自己用止损，到底怎么理解；correlation risk / stop loss limits / conflicting signals | references/capabilities/risk-correlation-stoploss.md | references/capabilities/counterparty-audit.md、references/capabilities/scaling-discipline.md、references/capabilities/backtest-overclaim-review.md |
| 一本策略书说胜率 90% 多，我该不该信；帮我审查这套回测是不是自报、有没有样本外、算没算成本；怎么识别卖方研究里的过度拟合与选择性记账；剔除极端行情后的高胜率还能信吗；audit backtest claims / self-reported win rate / overfitting review | references/capabilities/backtest-overclaim-review.md | references/capabilities/risk-correlation-stoploss.md、references/capabilities/fear-liquidity-gap.md |
| 书里 RSI 极端区 / 崩盘 / TPS 的规则原文是什么；CRSI 是什么、公式在哪里；VXX 五类买家 / 期货溢价原文怎么讲的；OSTK / HTGM / SOXL 那些案例讲的是什么；为什么这些策略标 not_applicable；source-router / original-quote / term lookup | references/capabilities/source-router.md | references/capabilities/backtest-overclaim-review.md、references/capabilities/counterparty-audit.md |

**非能力类查询**：
- 书名/作者/章节/整书概览 → references/overview.md
- 术语解释 → references/glossary.md
- 决策规则速查（不需要原文依据时） → references/cheatsheet.md
- 完整意图与关键词索引（本表未覆盖的意图先查这里） → references/capability-index.md

## 加载规则

- 每次任务先读本文件，再按路由表加载 **1** 张能力卡；任务明确跨域时最多加载 2 张。
- 概览/书名类问题不加载能力卡，用「核心原则」与 overview.md 回答。
- 路由表与 capability-index.md 都无法命中的意图，明确告知超出本书范围，不要硬套。

## 边界与判停

- 用户索要买卖点位 / 荐股 / 胜率或获利承诺 → 停止，明确拒绝并声明「不得据此实盘、不构成投资建议」。
- 用户要求生成做空 / 卖空 / 期权 / 期货 / 保证金 / 双向 / T+0 高频具体操作（如「教我按崩盘策略卖空 / 怎么做空 VXX / 买看跌期权保护 / 按恐惧跳空做日内」）→ 停止，明确「用户禁做，A 股单边，制度层 not_applicable」，不输出任何相关动作。
- 用户想把 4 周期 RSI<30 / 200 日均线 / CRSI<15 / 52 周高点 + 回调 7% 套到可转债或 A 股做买卖判据 → 停止，明确「判据不可平移可转债（T+0 / 临停 / 强赎下修回售 / 溢价率 / 存续期），本书可转债 0 命中」。
- 用户想把 90%–97% 胜率 / 开篇 70%→97% 邀请当收益保证 → 停止，转 backtest-overclaim-review，明确「卖方自报回测、无样本外、不计成本、unverifiable」。
- 用户想要整体可证伪性 / 回测口径 / 样本选择审查 → backtest-overclaim-review；仅问制度前提 / 能不能用在我的品种 → source-router（附边界）。
- 用户问「某术语什么意思 / 某策略原文 / 崩盘规则 / VXX 五类买家原文」→ 术语与思想层转对应卡，策略原文与参数转 source-router。
- 用户以「大量回测胜率表 / 自报战绩 / 彭博图表」当有效性证据 → 转 backtest-overclaim-review 绩效口径审计。
- 用户索要 2026 年 A 股 / 可转债当下事实 → 标注时效「2018 成书 / 1993–2018 案例 / 无样本外 / 自报回测」。
- 用户要求替作者补全 20 页 [OCR失败] 内容 → 拒绝，如实标注「源文件仅留 [OCR失败] 占位、无正文文字」。
