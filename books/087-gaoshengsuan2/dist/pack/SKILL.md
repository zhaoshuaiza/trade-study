---
name: lixing
description: |
  《高胜算操盘Ⅱ：理性交易》（[美] 马塞尔·林克，2006–2008 成稿 / 2019 中文版）的**双轴研究入口**。
  本书是主观交易的「计划—纪律—资金管理—复盘」操作系统：核心是交易计划 + 操作计划双计划、
  交易日全时段 SOP / if-then 预案、进场前先定出场、先按市场定止损再反推仓位、每笔风险 ≤5% 等资金参数、
  4 类止损、交易日记 10 问、25 条规则、统计验证意识——思想层可迁移到可转债/股票，且明确拒绝教入场系统、给流程不给判据。
  阶段 0/1.6 判定：制度层（第10章做空整节/第6章期货/第15章保证金杠杆/日内 T+0 高频/美国商品期货涨跌停/期权/
  FOMC 夜间电子盘/2007–2008 美股商品案例）在用户品种（A 股单边、不能做空、不能做期货；可转债 T+0、临停、强赎下修）
  上全面不适用，只作史料；并把「为什么不可用」与「凭什么说能赚钱」炼成制度前提审查与宣称审查工具。
  ⚠️ 全部输出仅为流程/检查表/参数框架/自检/条款改写/复盘/批判性研究，不得据此实盘；不提供做空/期货/期权/保证金/
  T+0 高频操作指引、不生成实盘买卖下单指令、不荐股、不预测点位、不把「高胜算」「遵守 25 条规则就能轻松赚钱」当收益保证。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.gaoshengsuan2
  cangjie.capability-count: 10
  cangjie.entrypoint-count: 1
---
# 高胜算操盘Ⅱ：理性交易 — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 做空/建立空头头寸/反转仓位/始终在市等双向操作指引（第10章整节；用户 A 股单边、不能做空）
- 期货市场知识的可执行化（保证金条款/合约到期/滚动交割/连续图表换仓缺口/持仓量/做市商/天气季节/API 报告；用户不能做期货）
- 期权/保证金杠杆/美国商品期货涨跌停与期权停板自保的具体操作（用户禁做）
- 日内 T+0 高频（每天 200 笔、4393 份合约、开盘 30 分钟突破、1/2/5 分钟图）的具体操作指令
- FOMC/CPI/PPI/API 报告、夜间电子盘、美股下午 4 点收盘、2007–2008 美股个股与商品案例当作当下 A 股/可转债事实
- 具体买卖点位、荐股、何时买/买多少/止损价位具体值、实盘买卖下单指令
- 胜率/获利/稳定盈利/保本承诺，「遵守 25 条规则就能轻松赚钱」「高胜算」当收益保证
- 把 086「实战 8 浪/指标买卖点」拼进 087「双计划」，或合并两书「高胜算」概念
- 把期货原生判据（固定点数止损/分钟级周期/W×R 阈值/表 15.1 品种份数）平移到可转债/股票而不重估
- 把本书单独当作完整交易系统（不含入场系统/选股判据/基本面估值/可转债条款知识）

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 双计划分层：交易计划（长期制度文件=策略+资金管理）与操作计划（每日动态），相互依赖、缺一不可。
2. 资金管理优先：作者反复置于「选择交易机会」之上；先按市场定止损、再反推仓位，每笔风险 ≤5%（作者 2%）、仓位 ≤50%、≤3–6 品种。
3. 进场前先定出场：不知道止损价位与风险就不能交易；亏损目标永远小于盈利目标。
4. 全时段 SOP：收盘后 → 开盘前 → 盘中 → 收盘后四时段例行工作 + if-then 情景预案 + 每天 5 时点复查风险。
5. 纪律外置且可训练：写规则清单、交易日记 10 问、统计遵守/违反次数、持续一致；决策质量 ≠ 单笔盈亏，空仓也是一种仓位。
6. 统计验证是义务：策略须经模拟测试、期望值为正、扣佣金滑点、样本外检验；但作者本人未给本方法绩效统计、核心信号不公布。
7. 制度层封死：做空/期货/期权/保证金/T+0 高频/2007–2008 旧生态一律不适用、只作史料；可转债判据不能平移，须整体改写条款认知。
8. 与 086 严禁混同：两书仅书名同源；087 给流程不给判据，禁止把 086 实战 8 浪拼进 087 双计划。
9. 不构成投资建议：「高胜算」是 high probability 译名与信念，不是经检验的统计结论；遵守规则是必要非充分条件，不是收益保证。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 该买多少/仓位怎么定/做多重；亏了要不要摊平/能不能倒金字塔加仓；单日单周最大亏损/连亏要不要休息；本金变了要不要重估参数；position sizing / risk per trade / drawdown limit | references/capabilities/lixing-money-management.md | references/capabilities/lixing-stop-loss-methods.md、references/capabilities/lixing-expectancy-verification.md |
| 交易计划和操作计划有什么区别/怎么分；交易计划该写哪 10 个参数；每日行动计划表怎么填；为什么要有两套计划；trading plan vs action plan / game plan | references/capabilities/lixing-dual-plan.md | references/capabilities/lixing-trading-day-sop.md、references/capabilities/lixing-money-management.md |
| 开盘前/盘中/收盘后分别该做什么；盘前预案怎么写/各种可能状况怎么准备；盘中要不要临时改计划；每天什么时候复查风险；trading day routine / if-then scenario planning | references/capabilities/lixing-trading-day-sop.md | references/capabilities/lixing-dual-plan.md、references/capabilities/lixing-discipline-journal.md |
| 交易日记怎么记/该问自己哪 10 个问题；怎么统计自己有没有守规则；好交易/糟糕的交易/放任的交易怎么分；纪律能不能训练/持续一致；trading journal / discipline / 25 rules | references/capabilities/lixing-discipline-journal.md | references/capabilities/lixing-overtrading-guard.md、references/capabilities/lixing-claims-audit.md |
| 止损怎么分类/有哪几类方法；真实止损单和心理止损哪个好；为什么进场前要先定出场；跟踪止损/紧急止损点什么意思；stop loss types / real stop vs mental stop | references/capabilities/lixing-stop-loss-methods.md | references/capabilities/lixing-money-management.md、references/capabilities/lixing-institutional-boundary.md |
| 一个策略该不该采用/怎么验证；回测要扣哪些成本/怎么防过拟合；W×R 或 3:1 风险回报率怎么用；正期望值是什么/为什么是前提；backtest / positive expectancy / out-of-sample | references/capabilities/lixing-expectancy-verification.md | references/capabilities/lixing-claims-audit.md、references/capabilities/lixing-money-management.md |
| 我是不是过度交易/怎么判断；空仓算不算一种仓位/该不该观望；同时持几个品种合适；怎么找到适合自己的交易风格；overtrading / sit out / trading style | references/capabilities/lixing-overtrading-guard.md | references/capabilities/lixing-discipline-journal.md、references/capabilities/lixing-know-your-market.md |
| 了解一个市场该看哪些方面；可转债的条款/规模/评级该怎么纳入计划；只交易最了解的品种是什么意思；风格匹配/价格有记忆；know your market / convertible bond terms | references/capabilities/lixing-know-your-market.md | references/capabilities/lixing-institutional-boundary.md、references/capabilities/lixing-overtrading-guard.md |
| 这套体系能不能用在我做的可转债/股票上；检查一个体系的制度前提/数据前提/统计前提；可转债判据能不能从期货/美股平移；做空/期货/期权/保证金/T+0 高频能不能照做；2006-2008 美国期货生态的结论还算数吗；institutional mismatch / does this apply to my market | references/capabilities/lixing-institutional-boundary.md | references/capabilities/lixing-claims-audit.md |
| 帮我审查这套体系有没有统计验证/是不是事后拟合；「高胜算」「稳定获利」「遵守规则就能赚钱」能不能信；8 处爆仓算不算失败复盘/有没有逐笔账本；好交易可能亏钱是不是不可证伪；087 和 086 的高胜算有什么区别；audit this system / is this unfalsifiable / zero performance evidence | references/capabilities/lixing-claims-audit.md | references/capabilities/lixing-institutional-boundary.md、references/capabilities/lixing-expectancy-verification.md |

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

- 用户索要做空/期货/期权/保证金/T+0 高频具体操作指令 → 停止，判「制度层在用户品种全面不适用」，转 lixing-institutional-boundary，只作史料、不输出任何动作
- 用户索要买卖点位/荐股/胜率或获利承诺 → 停止，明确拒绝并回到流程/自检/审查，声明「方法论评估，不构成投资建议」
- 用户想照抄「遵守 25 条规则就能轻松赚钱」当收益保证 → 停止，转 lixing-claims-audit，标注必要非充分条件
- 用户要把 W×R/R≥3/每笔 2%/表 15.1 数值直接套到可转债 → 改为「须用可转债/股票历史数据重估 W、R、振幅、滑点」，转 lixing-expectancy-verification
- 用户问「这套体系能不能用在我的品种 / 制度前提 / 可转债判据能不能平移」→ lixing-institutional-boundary
- 用户问「整体可证伪性 / 零绩效统计 / 8 处爆仓 / 收益保证宣称 / 与 086 区别」→ lixing-claims-audit
- 用户问「做多重/错了怎么办」→ lixing-money-management；「两份计划怎么分」→ lixing-dual-plan；「开盘前后该做什么」→ lixing-trading-day-sop（避免同一请求双触发）
- 用户问「止损怎么分类/真实单还是心理止损」→ lixing-stop-loss-methods；「策略该不该采用/怎么验证」→ lixing-expectancy-verification
- 用户问「我是不是过度交易/空仓算不算仓位」→ lixing-overtrading-guard；「了解市场该看哪些条款」→ lixing-know-your-market
- 仅查「某术语什么意思 / 某案例原文 / 某条规则出处 / 与 086 同名异义」→ lixing 来源路由入口（status：reference 史料入口，不失联）
