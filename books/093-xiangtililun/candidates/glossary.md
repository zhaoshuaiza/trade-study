# 阶段 1 · glossary 候选 —《股价波动原理与箱体理论》（093）

> extractor: glossary-extractor（检索式 + 全量核对）· 不做筛选，交阶段 1.5 三重验证
> 引用页码一律「OCR 第N页」；参数原封不动照抄原文并标注「2014 第二版 / 案例 2005–2011 / 旧生态 / 未验证」
> ⚠️ **术语口径首要提示**：① 书名「箱体」与正文「箱型」并用（箱型 141 / 箱体 139），均指 Darvas 的 Box，**同一概念**；② 作者笔下的「三角形」是**经典形态学整理形态**，与 090《神奇的三角形操盘法》自创「股票三角形」**同名异物**（见 g15）；③ 书中「做空／放空／空单／融券／轧空／诱空」是**台湾融券 + 台指期货语境**（用户 A 股单边、禁做空禁做期货），不得生成任何做空动作。全部产物不构成投资建议。

```yaml
- id: g01
  term: 箱型 / 箱体 / 股票箱 ★核心
  type: glossary
  source_chapter: 第三章 箱型理论的概念（OCR 第159页 / 本章重点整理 OCR 第212页）
  author_definition: |
    "股价在支撑与压力之间震荡时，股价的震荡范围，就可以称为箱型或是股票箱。"
    "箱型理论的基本精神在于支撑、压力互换原则。"
    由箱顶（压力上沿）与箱底（支撑下沿）两条**水平价格线**界定；源于 Darvas，作者称
    「非常有可能源自《道氏理论》中的箱型整理形态」，并视为「整理形态之母」。
  common_sense_diff: |
    ＝**历史价格区间的水平上下沿**（横轴时间／纵轴价格），不是几何斜线、不是趋势线；
    与 090 的「中位线／对角线／反对角线」等几何切线分属**不同轴**（见 g16）。
  definition_clarity: 中
  caution: "有上下沿概念，但「怎么取箱」有 8 种自由法（见 g06）；不得与 090 三角形合并或互相印证。"
  tags: [box-theory, price-range, darvas, core, same-name-different-axis]

- id: g02
  term: 箱顶 / 箱底
  type: glossary
  source_chapter: 第三章（OCR 第159–160页）
  author_definition: |
    阶段性高点／低点（或震荡区间上／下沿）；「量增滞涨的高点会邻近箱型顶部，量缩止跌的低点会邻近箱型底部」；
    箱顶被突破后「假设股价已经进入另一个箱型的波动」。
  common_sense_diff: "≠ 固定数值；由所选取箱法决定，可随重新取箱而变。"
  definition_clarity: 中
  caution: "不得当作固定价位；不得据此生成突破触发价。"
  tags: [box-top, box-bottom, boundary-by-choice]

- id: g03
  term: 支撑压力互换 / 压力带 / 支撑带
  type: glossary
  source_chapter: 第三章 支撑与压力的变化（OCR 第163–165页）
  author_definition: |
    「区间被跌破，该区间带就成为压力；区间被突破，该区间带就成为支撑」；
    「通常震荡的时间越长，累积的成交量越多，所代表的支撑或压力作用将会越明显」；
    「突破与跌破之后的走势才是决定未来走势的关键……必须保持一点弹性」。
  common_sense_diff: "≠ 单一点的支撑／压力；作者用**区间带**。"
  definition_clarity: 中
  caution: "「必须保持一点弹性」＝又留裁量口；不得据此生成买卖点位。"
  tags: [support-resistance-flip, zone, elasticity]

- id: g04
  term: 真突破 / 假突破（真假突破）★核心
  type: glossary
  source_chapter: 第三章（OCR 第164页）/ 第四章（OCR 第229页）/ 第二章（OCR 第123、257页）
  author_definition: |
    作者**否定**固定阈值：「不需要考虑突破多少价位，甚至是突破多少天」
    「绝对不是所谓的突破 3% 且站稳 3 天以上……这种偏差的说法投资者可以早早扬弃」；
    真突破由后续走势追认：「真突破则会制造出波段行情」「只要以后续行为维持真突破就是多头胜出」。
  common_sense_diff: |
    **循环定义**：先有结果（走出波段）再命名（真突破）。与 090「当日收盘价＋次日开盘价」两段式确认
    **不是同一套确认轴**，两书并列、禁止合并。
  definition_clarity: 低
  caution: "★ 必须如实标注「作者取消固定阈值、由后续走势追认」；不得替作者补全一个突破幅度或天数。"
  tags: [breakout-confirmation, circular-definition, no-fixed-threshold, core, definition-missing]

- id: g05
  term: 关卡 / 关前震荡 / 关后震荡
  type: glossary
  source_chapter: 第一章（OCR 第39–41页）
  author_definition: |
    「只要是股价曾经经过整理后的区间，无论其周期长短，就可以称为关卡；或者是股价形成重要的正、负反转的
    转折点，亦可以称为关卡」；撞进压力区间未穿越整个区间即震荡＝关前（风险较高）、撞过整个压力区间后
    才震荡＝关后（对多头较有利）。「挑战关卡」产生「物理惯性」反作用力（作者称「自然界的道理，而非预设立场」）。
  common_sense_diff: "≠ 单一价位；是历史震荡区间或转折点。「物理惯性」是类比未论证。"
  definition_clarity: 中
  caution: "「物理惯性／自然规律」属类比→本体论跳跃；不得当作已论证机制。"
  tags: [level, pre-post-level-oscillation, physical-inertia-analogy]

- id: g06
  term: 箱型的取法（八大类）★边界自由度
  type: glossary
  source_chapter: 第三章（OCR 第171–172页 / 本章重点整理 OCR 第212页）/ 第一章（OCR 第34–36页）
  author_definition: |
    整数关卡（5 的倍数）、倍数（10%／20%／30% 涨幅）、折线、并行线、浪潮理论、量价关系、指标原理、
    形态原理；前两类作者自认「比较僵化」，其余「与实际股价走势的变化有关」。
    且「不必太过于介意是取了哪一段测量」「取段不同，对于操作结果的差异值并不大」。
  common_sense_diff: "★ 同一段行情可取出不同箱——箱体边界由人选，不是数据给定；研究者自由度来源。"
  definition_clarity: 低
  caution: "不得替作者补全唯一取箱法；这是「箱体突破定义事后调整」的核心证据。"
  tags: [box-boundary, degrees-of-freedom, post-hoc-adjustment, core]

- id: g07
  term: 黄金螺旋（测量）
  type: glossary
  source_chapter: 第一章（OCR 第27–29页）
  author_definition: |
    上涨第 n 目标＝(H−L)×{1.618, 2.000, 2.618, 3.236, 4.236, 5.236, 6.854}＋L；下跌对称。
    作者注明 **3.236、5.236 并非标准黄金螺旋比例**；合法性来自「细菌繁殖／松果／鹦鹉螺／DNA／台风／星云……
    都呈对数螺旋」；「测量目的仅止于提醒投资者分辨股价可能处于何种相对位置」「不一定会依照预期的前进」。
  common_sense_diff: "≈ 斐波那契／百分比回撤的扩展，但含非标准比值并归因于「自然规律」；有效性未验证。"
  definition_clarity: 高
  caution: "有公式但「仅为预估 / 目标不必满足」；不得当作目标价或买卖触发。"
  tags: [golden-spiral, fibonacci-extension, natural-law-analogy, formula]

- id: g08
  term: N 形法则 / 堆箱 / 叠箱 / 跳箱 / 杠杆原理 / 跷跷板原理
  type: glossary
  source_chapter: 第三章 箱型目标的计算原理（OCR 第167–171页）
  author_definition: |
    N 形目标＝H＋L−L0（宏碁 71.5＋66−55.5＝82 元）；**叠箱**＝两箱互相重叠（调整走势／杠杆原理）、
    **堆箱**＝仅箱顶接箱底（攻击走势／跷跷板原理）；**跳箱**＝突破／跌破窄幅箱后直接等幅堆箱；
    杠杆原理＝6.99＋6.2−4.53＝8.66 元。
  common_sense_diff: |
    「两种计算方法在同一个周期的走势中，可以**交互使用，以达到最佳的推演效果**」「可以混合搭配使用」
    ＝测量法开放，是事后拟合自由度来源。
  definition_clarity: 高
  caution: "有公式但可切换、目标不必满足；不得据此生成目标价。"
  tags: [n-shape, box-stacking, lever-principle, seesaw-principle, open-hypothesis-space]

- id: g09
  term: 风险利润比
  type: glossary
  source_chapter: 第二章 评估风险的方法（OCR 第144页）
  author_definition: |
    ＝(评估的目标−买进的价位)÷(买进的价位−止损参考价)×100%；
    「100% 附近……并不适合积极买进，最好能有 **200% 以上**」；书中实例 304%／324%／890%／410%。
  common_sense_diff: "是**事前风险评估公式**，不是胜率；分子「预估目标」本身来自可调测量法（g07/g08）。"
  definition_clarity: 高
  caution: "不得当作胜率或获利承诺；不得据此生成买进触发、止损位数值。"
  tags: [risk-reward-ratio, pre-trade-check, not-winrate, formula]

- id: g10
  term: 攻击 K 线 / 日出 / 日落 / 尝试止跌 / 尝试滞涨 / 底部第二脚
  type: glossary
  source_chapter: 第二章（OCR 第82–99、117页）
  author_definition: |
    日出中长阳＝多方攻击信号（但有「止跌／发动／力竭」三义，由**相对位置**决定）；
    连续日落下跌中出现中长阳若无日出格局＝「尝试止跌」≠买点；底部标准形态「第二个谷底必须高于第一个谷底」。
  common_sense_diff: |
    「出现中长阳 K 线，就是标准的买进信号，**但是这个买进信号并没有考虑到有效性**」（作者自承）；
    「相对位置越高，长阳攻击的可信度就越会受到质疑」「诱多走势」。
  definition_clarity: 中
  caution: "K 线判读应引用 021 酒田，不重造；作者自承「未考虑有效性」。"
  tags: [attack-candlestick, sunrise-sunset, relative-position, sakata-reference]

- id: g11
  term: 止损观察价 / 止盈价 / 移动式止盈 / 黑白无常操作法
  type: glossary
  source_chapter: 第二章（OCR 第79–80、113–115、119、124–127页）
  author_definition: |
    止损观察价三法：5MA／10MA（短）、10MA／21MA（中）、买进 K 线低点、买进点前波谷；
    止盈三法：移动式止盈、目标预估、满足目标后移动式止盈；以大阳／大阴线低点作进出信号又称
    「黑白无常操作法」。
  common_sense_diff: |
    「跌破止损观察价之后，**没有任何理由**，必须在反弹过程中趁机出脱认赔」——但「反弹」又有
    超短线／日线小波段／日线大波段三类，退出时点仍需裁量。
  definition_clarity: 中
  caution: "不得据此生成止损位数值；不平移可转债（T+0 / 临停 / 强赎跳空）。"
  tags: [stop-loss-price, trailing-profit, discretion, cb-incompatible]

- id: g12
  term: 转折时间统计（表4-1 / 4-2 / 4-3）★本书唯一统计表
  type: glossary
  source_chapter: 第四章 转折时间统计（OCR 第214–219页）
  author_definition: |
    统计台股上市以来月线「明显正反转低点」的月份与后续涨幅（1971–2010，最少 16.5%、最大 654.2%）；
    按月份计数（表4-2 截至 2005-09-30：8 月 6 次最多、10 月／12 月 4 次；表4-3 更新到 2011-10-31：
    8 月 7 次、10 月 6 次）；据「历史有机会重演」推断转折月。
  common_sense_diff: |
    ★ 对象是「台股月线转折时间」，**不是箱型突破绩效**；作者自承「**样本数不足，容易造成研判上的误差**
    」「目前这一项统计还持续进行中」；无显著性检验／无均匀分布基准／无失败记录。节气变盘作者「持客观地保留态度」。
  definition_clarity: 高
  caution: "不得当作箱型策略绩效验证；与 090「零统计」并列保留、禁止裁决。"
  tags: [turning-time-statistics, out-of-sample, sample-insufficiency, parallel-with-090]

- id: g13
  term: 三段涨跌法则（三波浪理论）
  type: glossary
  source_chapter: 第四章（OCR 第239–248页）
  author_definition: |
    源自 17 世纪日本米市酒田战法；「行情不会一口气就达到天井，或是一直下挫到谷底」；
    把完整循环切成 10 步骤；第一次回档约 1/2、第二次回档约 1/3、第一次反弹超 1/2、第二次反弹约 1/3；
    8 条诀窍含「忽略第一段行情」「1/2、1/3 是**相对参考值**」「第二段上涨幅度通常最大」。
  common_sense_diff: |
    作者自承「**三段涨跌法则的描述并不完整，仅能借由操作策略弥补**」「绝对不是简单的口诀与法则就能
    面对走势繁复的变化」；「根据笔者经验与实证结果」＝口语、无数据。
  definition_clarity: 中
  caution: "1/2、1/3 是相对参考值；不得当作绝对值或买卖触发。"
  tags: [three-stage-law, sakata, relative-reference, self-admitted-incomplete]

- id: g14
  term: 哈兹法则（Hutch 10% 法则）
  type: glossary
  source_chapter: 第四章 哈兹法则（OCR 第258–265页）
  author_definition: |
    Cyrus Hutch（1883–1936），10 万美元 53 年→1440 万美元；「从低档上涨 10% 之后才介入，手中持股
    没有从最高点下跌 10% 不卖出」；月平均值 ±10% 长线版；台指版 P=50 点／Q=30 点；
    「股价的操作建议以 10% 为中轴数值，增减 1%～5% 为宜，亦即最高不超过 15%，最低则不低于 5%」。
  common_sense_diff: |
    **全书最机械、最接近可回测的法则**；但作者示范「依箱型原理把 10% 调成 5%」，并警告
    「不能以本例获利增加，而轻率做出降低买卖的参考比例数据」——自己示范参数可调、又自己警告过拟合。
  definition_clarity: 高
  caution: "台指点数版为用户禁做期货、仅记录；不得生成任何期货／T+0 高频动作；不作买卖触发。"
  tags: [hutch-10-percent, mechanical-rule, parameter-tuning, futures-excluded]

- id: g15
  term: ★「三角形」同名异物三分
  type: glossary
  source_chapter: 第三章（OCR 第161页）/ 第四章（OCR 第235页）/ 阶段 0 第七节
  author_definition: |
    本书 OCR 第161页「箱型……变化出**三角形、旗形、楔形**与所有的反转形态」、第235页「股价逐渐收敛
    形成三角形……仍然可以将这个形态视为一个矩形的整理过程」——是**经典形态学整理形态**。
  common_sense_diff: |
    ★★ **三者同名异物，必须显式三分**：① 经典形态学三角形（本书所指）；② 090《神奇的三角形操盘法》
    自创「股票三角形」（三点连线／中位线／对角线／反对角线）；③ 本书把三角形视为「箱型的变化」。
    下游**不得互相印证、不得把 090 的中位线／对角线读进本书**。
  definition_clarity: 中
  caution: "混用会把 090 几何切线结论错误套到 093 价格区间体系；两书结论并列保留、禁止合并或裁决。"
  tags: [same-name-different-object, three-way-distinction, no-adjudication, core]

- id: g16
  term: ★ 双轴并列：箱体价格区间（093）vs 三角形几何切线（090）
  type: glossary
  source_chapter: 第三章（OCR 第159–161页）/ 阶段 0 第七节
  author_definition: |
    093 的「箱」＝两条水平价格线（箱顶／箱底），堆箱叠箱沿**价格纵轴**等幅平移，取箱＝划定历史价格区间，
    源流 Darvas + 道氏整理形态 + 支撑压力互换；突破确认＝**否定 3%／3 天等固定阈值**、改以「真假突破」
    由后续走势追认。090 的「三角形」＝三点连线的**几何切线**（中位线／对角线／反对角线／分数平衡线），
    突破确认＝「当日收盘价 + 次日开盘价」两段式。
  common_sense_diff: |
    ★ **同为画线体系、不同轴**：093＝**价格区间轴**（水平上下沿／横轴时间纵轴价格／等幅纵移）；
    090＝**几何切线轴**（斜线／分割线／极值点连线）。
    **两书结论并列保留、禁止合并或裁决**：不作「谁更可信」比较、不把 090「整体不可证伪」套到 093、
    也不拿 093「有统计／有亏损」给 090 背书；各自 Boundary(B) 独立继承。
  definition_clarity: 高
  caution: "这是 093 与 090 成对研究对象的定位基准；任何跨书合并／裁决都属误用。"
  tags: [parallel-axes, price-range-vs-tangent, no-adjudication, core, paired-object]
```
