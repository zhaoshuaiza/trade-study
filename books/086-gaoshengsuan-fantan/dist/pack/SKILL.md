---
name: gaoshengsuan-fantan
description: |
  用于《高胜算反弹操盘法》（李典泰，地震出版社 2012）体系内「下跌后做多反弹波段」的方法论评估与判据咨询。
  当用户询问怎么数浪/当前处于第几浪、反弹重定义与低中高位分类、仓位止损与退出、切线与 7 类技术指标信号、
  量价背离与脉冲反弹、顶部与底部反弹场景，或想审计「高胜算」是否可信、能否用于可转债时使用。
  不适用于：具体个股/转债买卖推荐与点位预测、基本面估值建模、预测涨跌、做空/期货/期权/双向/T+0 高频操作，
  以及任何索要确定买卖点位或收益保证的请求。本入口及其能力卡均声明：方法论评估，不构成投资建议。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.gaoshengsuan-fantan
  cangjie.capability-count: 8
  cangjie.entrypoint-count: 1
---
# 高胜算反弹操盘法 — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 具体个股、板块、可转债的买卖推荐与点位预测
- 基本面财报分析、估值建模、宏观政策解读、资产配置
- 预测涨跌、保证收益、确定盈利、『稳定获利』承诺
- 做空、期货、期权、融资融券、保证金、双向、T+0 高频的具体操作指令（用户不能做，本书亦无）
- 把『高胜算/稳定获利』当成绩效结论或收益保证输出
- 把股票 T+1 / 10% 涨跌停 / 量价 / 除权 / 5~250 日均线判据直接平移到可转债

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 单边做多前提：A 股一般投资者只能做多才能赚钱，反弹＝固定交易周期盘面上股价下跌后的反向上升走势；全书无做空/双向/期货/融资融券策略。
2. 骨架是『实战 8 浪结构』：把任意周期盘面的一段局部走势套进 5 升 3 降 / 5 降 3 升 8 浪，过四条数浪铁律与斐波纳契校验后，只做多被结构定位的上升浪（牛市 1/3/5/b 浪、熊市 2/4/a/c 浪），起始区间买、结束区间卖。
3. 先定坐标再谈信号：固定交易周期 + 25/50/75 波段线四段历史价格区间 + 道氏三级趋势量化表，决定该不该做、做多重、止损多紧；牛皮市（<5 根 K 线）观望。
4. 工具必须挂在结构上：切线/MA/VOL/MACD/CCI/KDJ/BOLL/RSI/量价背离都须与 8 浪位置、历史价格区间、道氏周期结合；用某工具就严格按该工具规则研判，不符合要求的『投机式交易』坚决不操作。
5. 胜算出口是资金管理与退出：总资金 10%–30%、同一时段至多 3 只、做错立即割肉、不确定区间上下 3% 止盈止损；退出看『反弹回一半』50% 中位线与反弹终结四信号。
6. 顶/底最有价值：每个顶部反转形态至少两次反弹，第 2 次后必须逃顶；尖顶（倒 V 形顶）应尽力避开；底部靠脉冲反弹（量最大涨幅最小）、二次筑底与牛市第 2 浪底半价埋单。
7. 『高胜算』是未证信念：无回测/无样本外/无失败率统计，案例全为事后成功图例，不标准就归牛皮市/失败第 5 浪/切周期 → 选择性记账、幸存者偏差、不可证伪；不得当收益保证。
8. 参数与时效：斐波纳契 ±3、105/150/250 均线、KDJ 34/90、CCI 90、RSI 5 等原封不动照抄，均标注『2012 年旧生态、无统计验证』；股票判据不可平移可转债（T+0/20%·30% 临停/强赎下修/与正股联动/存续期受限）。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 怎么数浪 / 当前处于第几浪；8 浪结构和艾略特波浪有什么区别；数不准浪怎么办 / 切次级周期；斐波纳契阻力位、时间窗怎么算；local elliott wave counting | references/capabilities/fantan-8wave-structure.md | references/capabilities/fantan-rebound-classification.md、references/capabilities/fantan-capital-and-exit.md、references/capabilities/fantan-claim-audit.md |
| 什么叫反弹 / 反弹和反转有什么区别；低位 中位 高位反弹怎么分；该做长线 中线 还是短线反弹；牛皮市要不要做 / 5 根 K 线门槛；25/50/75 波段线怎么画 | references/capabilities/fantan-rebound-classification.md | references/capabilities/fantan-8wave-structure.md、references/capabilities/fantan-capital-and-exit.md、references/capabilities/fantan-claim-audit.md |
| 该用多少仓位 / 仓位怎么定；止损设多少 / 3% 止损 / 割肉；什么时候卖 / 反弹是不是结束了；反弹做错了怎么办；反弹终结四信号 / 反弹回一半；position sizing and stop-loss | references/capabilities/fantan-capital-and-exit.md | references/capabilities/fantan-rebound-classification.md、references/capabilities/fantan-top-bottom-rebound.md、references/capabilities/fantan-claim-audit.md |
| 趋势线 / 通道线怎么画买卖点；颈线突破买点 / 放量突破；百分比线 / 翻倍阻力线 / 斐波纳契线；X 线是什么；trendline breakout signal | references/capabilities/fantan-tangent-signals.md | references/capabilities/fantan-8wave-structure.md、references/capabilities/fantan-rebound-classification.md、references/capabilities/fantan-claim-audit.md |
| MA 均线买点 / 葛兰威尔 8 条；MACD 背离 / 双均线开口；KDJ 参数 34/90 / 中位蝴蝶交叉；CCI 参数 90 / ±200；RSI 参数 5 / BOLL 穿头破脚；什么叫标准有效信号 | references/capabilities/fantan-indicator-signals.md | references/capabilities/fantan-8wave-structure.md、references/capabilities/fantan-volume-divergence.md、references/capabilities/fantan-claim-audit.md |
| 量价背离怎么看 / 最有价值的波段；地量坑买点 / 个股与大盘同时地量；放量大阳突破颈线 / 4% 大阳；脉冲反弹是什么 / 见底信号；量价背离 K 线组合市场意义表 | references/capabilities/fantan-volume-divergence.md | references/capabilities/fantan-8wave-structure.md、references/capabilities/fantan-top-bottom-rebound.md、references/capabilities/fantan-claim-audit.md |
| 顶部两次反弹 / 第 2 次后逃顶；尖顶（倒 V 形顶）要不要回避；短期强势股暴跌后顶部反弹战法；二次筑底 / 牛市第 2 浪底半价埋单；底部反弹选什么形态 | references/capabilities/fantan-top-bottom-rebound.md | references/capabilities/fantan-capital-and-exit.md、references/capabilities/fantan-volume-divergence.md、references/capabilities/fantan-claim-audit.md |
| 这套方法靠谱吗 / 高胜算有统计依据吗；胜率多少 / 成功率 / 回测结果；案例是不是挑出来的 / 有没有失败复盘；能稳定获利吗 / 是不是收益保证；可转债能不能直接套用；is this method backtested / survivorship bias | references/capabilities/fantan-claim-audit.md | references/capabilities/fantan-8wave-structure.md、references/capabilities/fantan-rebound-classification.md、references/capabilities/fantan-capital-and-exit.md、references/capabilities/fantan-tangent-signals.md、references/capabilities/fantan-indicator-signals.md、references/capabilities/fantan-volume-divergence.md、references/capabilities/fantan-top-bottom-rebound.md |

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

- 用户索要确定涨跌判断、具体标的或买卖点位 → 超出范围，用判据与规则回应，不给投资建议
- 用户想做空/做期货/期权/双向/T+0 高频 → 明确标注不适用（用户约束 + 本书单边做多前提），不生成任何指令
- 用户要把 8 浪/指标信号当客观必然或收益保证 → 触发 fantan-claim-audit 的声明审计边界
- 用户要把股票判据套到可转债 → 只输出『适用边界』：判据失效或仅用于正股端，不给转债操作参数
- 用户把『高胜算』当胜率数字追问 → 说明全书无统计口径，转 fantan-claim-audit
- 用户混用 085 长期价值口径 → 并列写清门派冲突、不裁决、不混用
