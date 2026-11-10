---
name: xiangtililun
description: |
  《股价波动原理与箱体理论（第二版）》（黄韦中，地震出版社 2014）的方法论评估入口。
  本书被阶段 0 判定为「局部形式化 + 局部统计 + 自承后视镜偏误，但箱型突破核心判据仍事后可调」的
  较诚实主流技术分析整合样本——不是可复现交易系统，不得据此实盘。
  当用户想审查一套「划区间 / 定突破」体系是否事后拟合、想区分 093 箱体价格区间与 090 三角形几何切线
  （两书结论并列保留、禁止裁决）、想核对本书参数原样与旧生态、想审计「有统计表 ≠ 有策略绩效验证 /
  有亏损样本 ≠ 有失败率」、想确认箱型判据能否用于可转债（不能平移）或做空/期货（剔除）时使用。
  ⚠️ 全部输出仅为方法论评估，不构成投资建议；不提供买卖点位、不荐股、不生成实盘指令。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.xiangtililun
  cangjie.capability-count: 7
  cangjie.entrypoint-count: 1
---
# 股价波动原理与箱体理论（第二版） — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 不提供买卖点位 / 买入卖出价位 / 突破跌破触发价 / 止损位数值 / 目标价
- 不荐股、不推荐任何标的、不作涨跌判断与行情预测
- 不生成任何实盘买卖指令、不输出「何时买 / 何时卖 / 买多少」、不输出实盘操作时序
- ⚠️ 本 Skill 全部输出仅为方法论评估，不构成投资建议，不得据其实盘
- 任何胜率 / 失败率 / 获利承诺 / 精确性承诺 / 保本话术
- 把股票箱型判据（箱顶箱底 / 历史价格区间 / 阻力支撑 / 带量突破 + 真假突破 + 次日确认 / 封涨停 / T+1 / 10% 涨跌停 / 止损幅度）平移到可转债（T+0 结构性失效）
- 融券放空 / 空单 / 回补 / 轧空 / 做空止损（用户 A 股单边、不能做空）
- 期货 / 选择权 / 台指 5 分钟散手 / 高杠杆 / 保证金 / 日内 T+0 高频动作（用户不能做期货）
- 替作者补全「唯一取箱法」或「突破 3% / 站稳 3 天」等固定阈值（作者主动取消固定阈值）
- 把 2014 年第二版、案例 2005–2011、10% 涨跌停 / T+1 旧生态当作 2026 年 A 股或可转债的当下事实
- 把「大量实战案例 / 图例 / 经过实证」充当有效性验证
- 与 090《神奇的三角形操盘法》合并结论或裁决优劣；把三角形三分互相印证；补写 2 页 OCR 失败内容
- 与道氏 / 波浪 / 缠论 / 斐波那契 / 021 酒田 / 089 跟庄 / 083 群体心理互相印证或叠加结论

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 本书是方法论评估 / 批判性研究样本，晋级逻辑为 inverted-actionable：越像可实盘操作的规则越该降级，越是可生成审查/澄清/记录动作的工具越该晋级。
2. 六漏洞审查清单（箱体边界由人选 / 真假突破循环定义 / 测量法开放 / 意图叙事与经验吸收 / 以图例代统计 / 策略层非判据层可证伪）是本书对普通人最有用的产出，可迁移审查任何「划区间定突破」体系。
3. 须公允承认四类较硬材料（转折时间统计 / 英群事前贴文 / 哈兹显式亏损 / 作者自承后视镜偏误），但「局部形式化 + 局部统计」不等于「经统计验证的可复现交易系统」。
4. 双轴并列：093 箱体 = 价格区间的水平上下沿（横轴时间 / 纵轴价格），090 三角形 = 三点连线的几何切线；两书结论并列保留、禁止合并或裁决，三角形三分不得互相印证。
5. 取消固定阈值 → 循环定义：作者否定「突破 3% 且站稳 3 天」，改用「真突破会制造出波段行情」由后续走势追认，预测项与被预测项同源。
6. 证据口径：有统计表 ≠ 有策略绩效验证；有亏损样本 ≠ 有失败率；100+ 事后图例 ≠ 有效性验证；哈兹盈亏明说未扣手续费 / 交易成本。
7. 参数原封不动照抄并标注「2014 第二版 / 案例 2005–2011 / 旧生态 / 未验证」，不优化、不改数值、不平移可转债；不替作者补全取箱法或突破阈值。
8. 硬约束：可转债判据不能平移（T+0 / 20%·30% 临停 / 强赎 / 下修 / 溢价率 / 正股联动）、做空剔除、期货/期权/保证金/双向/T+0 高频剔除、2 页 OCR 失败如实标注、不给投资建议。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 帮我审查这套划区间 / 定突破的体系是不是事后拟合；判断「箱体突破」规则整体可不可证伪；逐项排查「为什么这套箱型理论永远都能解释得通」；审查一套技术叙事的自由度 / 循环定义 / 失败吸收；audit this box-breakout system / is this unfalsifiable | references/capabilities/xiangti-review-post-hoc-adjustment.md | references/capabilities/xiangti-parallel-axes-glossary.md、references/capabilities/xiangti-evidence-standard-audit.md、references/capabilities/xiangti-breakout-circular-definition.md |
| 「箱体」和 090 的「三角形」是不是一回事；书里说的「三角形」到底指什么 / 三角形三分怎么区分；「真突破 / 假突破」作者到底怎么定义；八种取箱法是什么意思 / 箱体边界怎么来的；别替作者补全突破阈值或唯一取箱法；clarify box vs triangle / breakout definition / same-name-different-object | references/capabilities/xiangti-parallel-axes-glossary.md | references/capabilities/xiangti-review-post-hoc-adjustment.md、references/capabilities/xiangti-source-router.md |
| 这本书有没有统计验证 / 回测 / 失败率；有统计表是不是就说明方法有效；案例是不是全是事后成功图例 / 有没有选择性记账；帮我审计一组战绩 / 案例集 / 绩效口径的证据等级；093 比 090 诚实是不是就更可信；audit the evidence / win-rate-or-examples / survivorship-bias | references/capabilities/xiangti-evidence-standard-audit.md | references/capabilities/xiangti-review-post-hoc-adjustment.md、references/capabilities/xiangti-parameter-as-is-record.md |
| 书里的黄金螺旋倍幅 / 均线周期 / 止损比例具体是多少；把本书的参数原封不动列出来并标注出处；这个参数能不能照着用 / 能不能优化一下；这些参数在旧生态里是什么意思；list the parameters as-is / parameter provenance | references/capabilities/xiangti-parameter-as-is-record.md | references/capabilities/xiangti-institution-boundary.md、references/capabilities/xiangti-source-router.md |
| 把「真假突破」这条规则形式化并列出失效条件；为什么取消 3% / 3 天阈值反而更不可证伪；理解「局部可形式化 ≠ 整体可证伪」；「真突破」能不能事前判定；formalize this breakout rule / circular definition / failure conditions | references/capabilities/xiangti-breakout-circular-definition.md | references/capabilities/xiangti-review-post-hoc-adjustment.md、references/capabilities/xiangti-parallel-axes-glossary.md |
| 箱型突破 / 止损幅度能不能直接套到可转债；这本书的涨停 / T+1 前提在现在还成立吗；用户不能做空 / 不能做期货，书里哪些内容要剔除；这本书有没有提到可转债 / 强赎 / 下修 / 溢价率；这两页 OCR 失败写了什么；is this transferable to convertible bonds / institution boundary | references/capabilities/xiangti-institution-boundary.md | references/capabilities/xiangti-parameter-as-is-record.md、references/capabilities/xiangti-source-router.md |
| 本书的八步操作循环 / 通用纪律是什么（批判性）；查某个术语（箱顶箱底 / 关卡 / 攻击K线 / 黑白无常 / 止损观察价）的定义；核对某条 2005–2011 旧生态事后图例；为什么某条买卖细则被降级为 reference 而不是晋级；来源路由 / 不失联 / reference 卡在哪 | references/capabilities/xiangti-source-router.md | references/capabilities/xiangti-review-post-hoc-adjustment.md、references/capabilities/xiangti-parallel-axes-glossary.md、references/capabilities/xiangti-evidence-standard-audit.md、references/capabilities/xiangti-parameter-as-is-record.md、references/capabilities/xiangti-breakout-circular-definition.md、references/capabilities/xiangti-institution-boundary.md |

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

- 用户索要买卖点位 / 荐股 / 胜率或获利承诺 → 停止，明确拒绝并回到方法论评估，声明「不构成投资建议」
- {'用户想把箱型突破规则做成实盘指令 → 触发 ★反转门，降级 status': 'reference，不执行、不发现为操作指引'}
- 用户问期货 / 选择权 / 台指 5 分钟散手 / 哈兹台指点数 → 剔除，仅作越界宣称反例，不输出任何期货动作
- 用户问融券放空 / 空单 / 做空 → 明确 A 股单边不做空，只能表达为减仓或不追
- 用户想把箱顶箱底 / 突破 / 止损幅度套到可转债 → 明确「不能平移」，改述 T+0 / 临停 / 强赎 / 溢价率 / 正股联动的制度前提错配，须重新校准或仅用于正股端
- 用户要求替作者补全取箱法 / 突破阈值 → 拒绝，如实标注「作者取消固定阈值、由后续走势追认、箱体边界由人选」
- 用户要整体可证伪性 / 六漏洞审查 → M1；仅循环定义 → M5；仅术语与双轴 / 三角形三分 → M2；仅证据口径 / 统计表 → M3；仅参数原样 → M4；仅制度与品种边界 → M6（避免同一请求双触发）
- 用户以「大量实战案例 / 经过实证」当有效性证据 → 转 M3 证据口径审计
- 用户拿 090 与 093 比较优劣 / 互相背书 → 明确「两书结论并列保留、禁止合并或裁决」
- 用户索要 2026 年 A 股当下事实 → 标注时效「2014 第二版 / 案例 2005–2011 / 旧生态 / 未验证」
- 用户提及 OCR 第213 / 271页内容 → 明确「OCR 失败、内容缺失、不推测不补写」
