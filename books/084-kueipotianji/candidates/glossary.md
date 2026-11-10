# ============================================================
# 084《窥破天机—期货实战88问》· 阶段 1 · glossary 候选（18 条：g01–g18）
# 提取器：glossary-extractor（检索式取块 + 确定性词频预筛 + 回原文核验）
# 页码口径：source.txt 的 `===== 第N页 =====`，写「OCR 页 N」；第 39 / 193 页 [OCR失败]、不引用。
# 收录标准：作者用法与常识用法 / 标准期货义 / 用户品种（可转债 + 股票）显著不同，按常识理解会产生相反推论。
#
# ★ 全局边界（适用于每一条）
# 1. 本书为期货实战问答，用户主做可转债 + 股票，A 股单边、不能做空、不能做期货。
#    术语中的制度 / 操作义（保证金 / 双向 / 停板 / 交割 / 下单）一律 `not_applicable`、仅作史料；
#    禁止生成任何期货 / 做空 / 保证金 / 双向 / T+0 具体交易指令。
# 2. 思想层术语（止损语义 / 赔得明白 / 胜在心理 / 市场永远是对的 / 大局观 / 大户三可能）
#    才可迁移为自检 / 审查卡的术语锚，绝不落成买卖点。
# 3. 参数 / 数字原封不动照抄、仅作史料；股票判据不可平移可转债；不构成投资建议。
# ============================================================

- id: g01
  title: 止损
  type: term
  layer: mixed
  applicability: reference
  source_chapter: 第一章 风险篇 · 第 4、7、8、10 问（OCR 页 23–38）
  source_definition: |
    "我们唯一能做的就是控制我们的亏损，'止损'是市场慷慨授予我们的主动权。"（OCR 页 23）
    "止损是我们在市场的生存之本和制胜前提。"（OCR 页 24）
  key_distinction: |
    不是一条普通技术，而是作者口中「深入骨髓、血液的铁的原则 / 生存之本」，主张 100% 执行、无例外
    （「99%的止损就是不止损」，OCR 页 35）。但作者又在 OCR 页 184–186 自述「打破常规、抛弃所有的
    技术、原则、数据」并违背加码原则「大获全胜」——**自相矛盾（ce03）**。
    另作者自承行情「一泻千里……大大超过你的止损范围」（OCR 页 136），未讨论跳空 / 停板封死时止损失效（ce15）。
  why_it_matters: |
    思想层可迁移为「事前明确可承受代价并坚决执行」的自检语义；
    **具体止损位 / 止损单 / 三分之一停板幅度一律 not_applicable**（p22、p24）。
    若把「止损是唯一 100% 主动权」当字面真理，会在跳空 / 封板时高估可控性。
    【边界】思想层自检、制度层仅史料；不构成投资建议。
  tags: [止损, 铁律, 自相矛盾, 止损失效, 思想层可迁移-制度层not-applicable]

- id: g02
  title: 以小博大
  type: term
  layer: institution
  applicability: not_applicable
  source_chapter: 第一章 风险篇 · 第 2 问（OCR 页 20）、第六章（OCR 页 209）
  source_definition: |
    "以小博大是期货的精髓，我们在期货市场的原则是以极小的代价去博取巨大的利润。"（OCR 页 20）
  key_distinction: |
    依托**期货保证金杠杆 + 双向**（作者自承「期货的保证金制度定格了它以小博大的特质」，OCR 页 209）。
    用户品种（无杠杆、A 股单边、不能做空 / 做期货）制度前提根本不成立。
  why_it_matters: |
    思想层只保留「控制下行、让上行开放」的风险意识（p02）；
    「赢利目标为保证金总额 100%」「资金使用率 105%」等制度载体一律 not_applicable、参数原样照抄。
    【边界】制度前提不成立、not_applicable；不构成投资建议。
  tags: [以小博大, 保证金杠杆, 制度依赖, not-applicable, 仅史料]

- id: g03
  title: 赔得明白 / 赔得有道理
  type: term
  layer: idea
  applicability: transferable
  source_chapter: 第一章 风险篇 · 第 1 问（OCR 页 16–18）
  source_definition: |
    "第一、利润风险比例要合理——就是冒多大风险去求多大利润的问题。""应该把认赔离场的价位设在一个有效的支撑和阻力位之后"（OCR 页 18）
  key_distinction: |
    不是「主动去找赔钱」，而是**计划先行 + 代价可预期 + 对全局 / 心态影响可评估**。
    作者举「冒比所求利润大十倍的风险」为「以大博小」反面。
  why_it_matters: |
    思想层可迁移为「代价—收益对称性 + 事前退出条件」的自检清单（p05、f02）；
    「3 万元 / 3000 元 / 支撑阻力位之后的认赔价位」为原文举例与期货判据，仅作史料。
    【边界】自检项、不输出金额；不构成投资建议。
  tags: [赔得明白, 计划先行, 代价可预期, 对称性自检, 思想层可迁移]

- id: g04
  title: 一个半 / 两个半
  type: term
  layer: idea
  applicability: reference
  source_chapter: 第一章 风险篇 · 第 5 问（OCR 页 25–26）
  source_definition: |
    "其中一个当然是指亏损，那半个……可以指放开盈利""还可以控制做单量……说两个半更有道理"
  key_distinction: |
    作者**自认「一个半未必准确、全面」**，是口述修正中的概念，非稳定定义：
    同一问答里从「一个半」改口到「两个半」，把「放开盈利」「控制做单量」临时并入。
  why_it_matters: |
    说明本书概念多为对话中即兴生成、未加校订（与 ce01「不看作严密逻辑思维的产物」互证）。
    术语卡如实记录「作者自我修正」，不替作者补全定义、不固化为可执行清单。
    【边界】口述修正概念、非稳定定义；不构成投资建议。
  tags: [一个半, 两个半, 口述修正, 定义不稳, 非方法论]

- id: g05
  title: 99% 的止损等于不止损
  type: term
  layer: idea
  applicability: reference
  source_chapter: 第一章 风险篇 · 第 7 问（OCR 页 33–36）
  source_definition: |
    "99%的止损就是不止损，止损是性命攸关、需要100%执行、没有任何商的余地的。"（OCR 页 35）
  key_distinction: |
    把「纪律一致性」推向极致的修辞（100% 或 0，无中间态）。
    ★ 与 OCR 页 184–185「打破常规 / 抛弃所有的原则」直接冲突、不可证伪（ce03）。
  why_it_matters: |
    思想层可迁移为「规则一旦订立就无例外执行」的纪律自检（p06）；
    但须与「打破常规」并列登记、不裁决。具体止损位 / 仓位 not_applicable。
    【边界】纪律语义 + 冲突并列；不构成投资建议。
  tags: [99止损, 纪律一致性, 不可证伪, 冲突登记, 思想层可迁移]

- id: g06
  title: 放开盈利 / 见利就走
  type: term
  layer: institution
  applicability: not_applicable
  source_chapter: 第二章 胜负篇（OCR 页 44）、第五章（OCR 页 161）
  source_definition: |
    "赢利一定要放开，不能'见利就走'"（OCR 页 44）；"止损、放利"（OCR 页 161）
  key_distinction: |
    作者把「止利 / 放损」判为「期货思维颠倒」，主张截断亏损、让利润奔跑。
    但给出的是**原文经验参数**：「盈利目标为行情 80%」「反走 20% 离场」「盈利目标 ≥ 三个停板」，
    依赖期货 T+0 双向与即时平仓。
  why_it_matters: |
    思想层「不预先封死上行」可参考（p02）；所有离场数值 / 停板目标一律 not_applicable、参数原样照抄。
    【边界】参数仅史料、not_applicable；不构成投资建议。
  tags: [放开盈利, 见利就走, 经验参数, 停板目标, not-applicable]

- id: g07
  title: 重势不重价 / 逆势出单
  type: term
  layer: institution
  applicability: not_applicable
  source_chapter: 第五章 实战篇（OCR 页 160）
  source_definition: |
    "'逆势出单'……势头和你所做单的方向反走时离场了结"（OCR 页 160，作者自称「我的发明」）
  key_distinction: |
    依赖**双向 T+0 与即时平仓**：势头反走即离场、不计价位。
    用户 A 股 T+1、单边、不能做空，可转债 T+0 但含临停 / 强赎条款，制度前提不同。
  why_it_matters: |
    期货-specific 操作层，禁止生成任何「势头反走即离场」类下单 / 平仓指令；仅作史料。
    【边界】制度层 not_applicable、禁止生成指令；不构成投资建议。
  tags: [逆势出单, 重势不重价, T+0双向依赖, not-applicable, 禁止生成指令]

- id: g08
  title: 倒限单
  type: term
  layer: institution
  applicability: not_applicable
  source_chapter: 第四章 风格篇 · 第 46–47 问（OCR 页 133–135）
  source_definition: |
    "做单时宁可牺牲价位而选择势头""越高越买、越低越卖"（OCR 页 133–135）；"倒限单更适合一节一节报价的定盘期货"（OCR 页 134）
  key_distinction: |
    作者明确「更适合一节一节报价的**定盘期货**」「动盘期货……并不适合每张单子都用」（OCR 页 134）。
    是**期货-specific 下单方式**，用户品种完全无对应物。
  why_it_matters: |
    制度层 not_applicable、**禁止生成任何倒限单 / 越高越买 / 越低越卖 / 提前埋单指令**。
    与 ce12 同簇，仅作史料。
    【边界】制度层 not_applicable、禁止生成指令；不构成投资建议。
  tags: [倒限单, 定盘期货, 作者自承制度依赖, not-applicable, 禁止生成指令]

- id: g09
  title: 正金字塔加码
  type: term
  layer: institution
  applicability: not_applicable
  source_chapter: 第三章 纠错篇 · 第 26 问（OCR 页 82）
  source_definition: |
    "用正金字塔的方式逐步增加仓位……不应使盈利变为亏损"（OCR 页 82）；与「逆市加码，取死之道」（OCR 页 80）成对
  key_distinction: |
    与「逆市加码」成对的具体加码算法，属制度 / 操作层。
    ★ 作者又在 OCR 页 184–185 自述违背此原则「大获全胜」（c12 / ce03），自相矛盾。
  why_it_matters: |
    具体加码算法 / 单量 / 比例一律 not_applicable、禁止生成任何加码指令；仅作史料 + 不可证伪证据。
    【边界】制度层 not_applicable、禁止生成指令；不构成投资建议。
  tags: [正金字塔加码, 逆市加码, 制度层, 自相矛盾, 禁止生成指令]

- id: g10
  title: 资金分配
  type: term
  layer: mixed
  applicability: reference
  source_chapter: 第五章 实战篇（OCR 页 164）
  source_definition: |
    "明确手头的帐户可以或准备承受的亏损是多少""最冒险的方法也应该分三次……至少给自己三次机会"
  key_distinction: |
    思想层是「先定可承受总亏损、再分批」（f10）；
    作者给的具体方案（20 万本金 / 20% 即 4 万 / 1万:1万:2万 / 闲置资金 ≥ 三分之二）为**原文参数**，
    依托期货保证金与资金曲线，用户品种不成立。
  why_it_matters: |
    参数原封不动照抄、标 not_applicable、仅作史料；思想层只保留「风险预算 + 分批」自检。
    【边界】思想层自检 + 参数仅史料；不构成投资建议。
  tags: [资金分配, 风险预算, 分批, 参数仅史料, not-applicable-参数]

- id: g11
  title: 胜在心理
  type: term
  layer: idea
  applicability: transferable
  source_chapter: 第五章 实战篇 · 第 61、63 问（OCR 页 169、178）
  source_definition: |
    "虽然挣了钱心里却不塌实……我只是胜在心理了。""对呀，就是胜在心理！"（OCR 页 169）
    "胜在心理不是说谁的心理素质好所以能胜出。……其实我只是更了解自己的心理弱点，而采用积极有效的方法使种种弱点尽量不在我的盘面操作中暴露出来。"（OCR 页 178）
  key_distinction: |
    不是「心理素质比别人好」，而是「**更了解自己的弱点 + 用手法回避弱点**」；
    含入市前「心理先胜」与入市后「胜出 / 斩仓 / 胶着 / 暂时亏损」四态平衡（f06）。
  why_it_matters: |
    全书最可迁移、与品种制度完全无关的术语（p17 / f06）；与 083 金融心理学互补、只增不改。
    落地为心态自检 / 复盘纪律，不落成买卖点。
    【边界】思想层自检；不构成投资建议。
  tags: [胜在心理, 弱点回避, 四态平衡, 思想层最可迁移, 自检卡术语锚]

- id: g12
  title: 赌钱不赌命
  type: term
  layer: idea
  applicability: transferable
  source_chapter: 第六章 理念篇 · 第 73 问（OCR 页 211）
  source_definition: |
    "第一、应该拿出你亏得起的钱到期货市场，而不是倾其所有孤注一掷……第二、你要做的每笔单子，在亏多少钱时出场认输……应该是很明确的，而且要坚决执行。"
  key_distinction: |
    两条：①「亏得起的钱」= 风险预算；②「每笔明确认赔额并坚决执行」= 事前退出条件。
    原文语境为期货下单，抽象后不依赖品种制度。
  why_it_matters: |
    思想层可迁移为「风险预算 + 事前退出条件」自检（p18），不输出具体金额 / 买卖动作。
    【边界】思想层自检；不构成投资建议。
  tags: [赌钱不赌命, 风险预算, 事前退出条件, 思想层可迁移, 自检]

- id: g13
  title: 市场永远是对的
  type: term
  layer: idea
  applicability: transferable
  source_chapter: 第六章 理念篇 · 第 79 问（OCR 页 226–227）
  source_definition: |
    "市场已走出的行情……是确凿的事实""错误的只能是你的判断，市场永远是真实的历史和现在。""永远是行情的涨跌影响我们的盈亏，而不是我们的愿望左右行情的涨跌。"
  key_distinction: |
    导向「不断反思自己、修正自己 / 在自己身上找原因」（OCR 页 227），与库内「不预测、按事实修正」同构。
    ★ 与 ce17「永远没有坚定的立场」并列：任何事后转向都合理 → 不可证伪，不裁决。
  why_it_matters: |
    思想层可迁移为「以事实为准的复盘闭环」（p13 / f07）；不输出方向判断 / 买卖点。
    【边界】思想层自检 + 冲突并列；不构成投资建议。
  tags: [市场永远是对的, 在自身找原因, 反思修正, 不可证伪-并列, 自检]

- id: g14
  title: 大户（三种可能）
  type: term
  layer: idea
  applicability: transferable
  source_chapter: 第六章 理念篇 · 第 78 问（OCR 页 223–225）
  source_definition: |
    "当操盘时还是当大户不存在为好。"（大户穷举为万能 / 无能 / 时能时不能三种可能）
  key_distinction: |
    与 089《主力 / 跟庄》立场**相反**：本书用穷举把「揣度主力意图」判为无意义，
    而非教人识别主力动向。
  why_it_matters: |
    可迁移为审查 089「主力意图叙事」及任何「以意图代替证据」的认识论工具（f11）。
    纯思想层、与品种制度无关。
    【边界】认识论审查；不构成投资建议。
  tags: [大户三可能, 反主力叙事, 认识论审查, 跨书价值, 自检]

- id: g15
  title: 期货 vs 现货 / 股票（制度依赖）
  type: term
  layer: institution
  applicability: not_applicable
  source_chapter: 第四章（OCR 页 88–89）、第六章（OCR 页 208–209、237）
  source_definition: |
    "期货的保证金制度定格了它以小博大的特质""期货的交割制度中大体一年的交割期限……不能使……固执的操盘手等到大势反转"（OCR 页 209）
  key_distinction: |
    ★ **作者自己明确承认体系对期货制度的显式依赖**，并把股票当「可长期持有等解套」的反面。
    用户：A 股单边 / T+1 / 涨跌停 / 不能做空 / 不能做期货；可转债 T+0 / 20%-30% 临停 /
    强赎 / 下修 / 回售 / 转股溢价率 / 存续期受限，与期货制度更不同。
  why_it_matters: |
    「制度层全面 not_applicable」最直接的原文依据（f12 / ce14 / `kueipo-premise-audit` 锚点）。
    **股票判据不可平移可转债**；任何期货 / 股票判据都不得平移到可转债。
    【边界】制度层 not_applicable、审查锚点、禁止平移；不构成投资建议。
  tags: [制度依赖, 作者自承, 股票vs期货, 可转债不可平移, 审查锚点]

- id: g16
  title: 停板
  type: term
  layer: institution
  applicability: not_applicable
  source_chapter: 全书（60 处命中，如 OCR 页 46、66–77、134）
  source_definition: |
    "三分之一停板止损""三个停板盈利目标""八个停板"；"涨跌停板附近不做反向"（第三章 纠错篇）
  key_distinction: |
    期货涨跌停板制度下的幅度单位（作止损 / 盈利目标 / 加减仓的计量），
    用户 A 股涨跌停为 10% / 20%、可转债为 20% / 30% 临停，**口径完全不同**。
  why_it_matters: |
    全书 60 处命中，是制度层最高频词。一律 not_applicable、参数原样照抄、仅作史料；
    禁止把「三分之一停板」等改写成可转债 / 股票的止损幅度。
    【边界】制度层 not_applicable、禁止迁移；不构成投资建议。
  tags: [停板, 60处命中, 三分之一停板, 涨跌停板反向, 禁止迁移]

- id: g17
  title: 保证金
  type: term
  layer: institution
  applicability: not_applicable
  source_chapter: 全书（6 处，如 OCR 页 23、46、139、209）
  source_definition: |
    "每次行情做反必须亏进所有保证金的20%以上或者更多，那我就再也不会出现在期货市场上"（OCR 页 23）
    "赢利目标定在保证金总额100%""资金使用率105%超仓"（OCR 页 46、139）
  key_distinction: |
    期货杠杆载体，作者「以小博大」的制度前提；用户品种无保证金、无杠杆、不能做期货。
  why_it_matters: |
    一律 not_applicable、参数原样照抄、仅作史料；
    **禁止生成任何保证金 / 杠杆 / 双向 / 做空 / T+0 高频具体交易指令**。
    【边界】制度层 not_applicable、禁止生成指令；不构成投资建议。
  tags: [保证金, 杠杆, 以小博大载体, 禁止生成指令, 仅史料]

- id: g18
  title: 全权委托 / 客户承担风险 / 提成（代客理财机制）
  type: term
  layer: institution
  applicability: not_applicable
  source_chapter: 作者简介（OCR 页 5）、第四章 风格篇（OCR 页 106–109、124）
  source_definition: |
    "自1994年初接受全权委托，代理客户资金""客户盈利提成是其唯一收入来源""我和客户讲，让他冒10%、20%的风险，目标是半年内为他盈利100%"
  key_distinction: |
    代客全权委托理财、客户无条件承担 10% / 20% 风险、20% 提成、30 万以上资金门槛、
    九个账户 / 九连胜。属 2007 年成书时的个人化业务机制，非交易方法论。
  why_it_matters: |
    暴露自我业绩宣传动机与幸存者视角（ce08 / ce11），是绩效口径审计的背景史料。
    一律 not_applicable、仅作史料；个人化措辞（不近女色）见 ce18。
    【边界】制度 / 个人化机制、not_applicable、立场盲点；不构成投资建议。
  tags: [全权委托, 代客理财, 20提成, 自我宣传动机, 立场盲点, 仅史料]
