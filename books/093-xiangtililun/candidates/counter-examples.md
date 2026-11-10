# 阶段 1 · counter-example 候选 —《股价波动原理与箱体理论》（093）

> extractor: counter-example-extractor（定点取块：OCR 第164、229、123、257、34–36、169、171、167、80、81、248、263、265、272页 / 行 3469–3720）· 不做筛选，交阶段 1.5 三重验证
> 引用页码一律「OCR 第N页」；参数原封不动照抄原文并标注「2014 第二版 / 案例 2005–2011 / 旧生态 / 未验证」
> ⚠️ 本类候选是下游 **Boundary(B) 的直接素材**：六漏洞证据、作者自相矛盾、制度越界、可转债不可平移、与 090 并列保留。全部产物为方法论评估，不构成投资建议。

```yaml
- id: ce01
  title: 漏洞① 箱体边界由人选（八种取箱法 + 多周期切换 + 重新取箱）
  type: counter-example
  source_chapter: 第三章 箱型的取法（OCR 第171–172、212页）/ 第一章（OCR 第34–36、38页）/ 永大例（OCR 第199–204页）
  failure_mode: |
    「箱顶／箱底在哪」不是数据给定的，是作图者从 8 种取箱法（整数关卡／倍数／折线／并行线／浪潮／
    量价／指标／形态）、日／周／月／季线切换、以及「从小箱变大箱」重新取箱里选出来的；
    作者明说「不必太过于介意是取了哪一段测量」「取段不同，对于操作结果的差异值并不大」。
  mechanism: |
    对任意一段历史 K 线，总能选出一段让走势「刚好」在某箱顶受阻、某箱底获支撑；
    边界自由度使「突破」永远可以被重新定义，输入不可复现。
  warning_signs:
    - "「根据实际走势进行调整」的取箱"
    - "同一段行情换一个周期／换一段测量就得到不同箱体"
    - "「取段不同差异值并不大」——用结果无关来消解取法的任意性"
  bound_to: [f02, f03, m-review-post-hoc-adjustment]
  tags: [box-boundary, degrees-of-freedom, post-hoc-adjustment, unfalsifiability, critical]

- id: ce02
  title: 漏洞② 取消固定阈值 + 真假突破循环定义（★ 用户点名批判点 3）
  type: counter-example
  source_chapter: 第三章（OCR 第164页）/ 第四章（OCR 第229页）/ 第二章（OCR 第123、257页）
  source_quote: |
    "当股价突破标示 H1 的上沿时……不需要考虑突破多少价位，甚至是突破多少天。"
    "绝对不是所谓的突破 3% 且站稳 3 天以上……这种偏差的说法投资者可以早早扬弃。"
    "真突破则会制造出波段行情。" / "只要以后续行为维持真突破就是多头胜出。"
  failure_mode: |
    作者主动取消一切可事前判定的固定阈值（突破 3%／站稳 3 天），改以「真假突破」判定；
    而「真突破」的判据是「后续走出波段行情」——先看到结果、再把那次突破命名为「真突破」。
  mechanism: |
    预测项（这次是不是真突破）与被预测项（后续有没有走出波段）由同一段行情导出，构成循环定义；
    「假突破」永远可以事后安给没走出来的那些上穿。
  warning_signs:
    - "「不需要考虑突破多少价位、甚至多少天」"
    - "「真突破会制造出波段行情」——用后续结果定义当下信号"
    - "否定 3%／3 天却拿不出可事前判定的替代阈值"
  bound_to: [f03, m-breakout-circular-definition]
  tags: [breakout-confirmation, circular-definition, no-fixed-threshold, unfalsifiability, critical]

- id: ce03
  title: 漏洞③ 测量法开放、可切换、目标不必满足
  type: counter-example
  source_chapter: 第三章（OCR 第167、169、171页）/ 第一章（OCR 第27页）
  source_quote: |
    "两种计算方法在同一个周期的走势中，可以交互使用，以达到最佳的推演效果。"
    "可以混合搭配使用。" / "估算的目标值并非一定要满足不可。" / "测量目的仅止于提醒投资者分辨股价可能处于何种相对位置。"
  failure_mode: |
    N 形／堆箱／叠箱／跳箱／杠杆原理／跷跷板原理／黄金螺旋／形态测幅 8 套并存、可「交互使用／混合搭配」；
    且「目标并非一定要满足」「仅为预估参考」。
  mechanism: |
    目标未达一律有免责口；对同一段行情可选一套「刚好命中」的测幅，开放假设空间＝多重比较偏差。
  warning_signs:
    - "「交互使用 / 混合搭配 / 根据实际走势调整」"
    - "「目标不必满足 / 仅为预估」"
    - "出现「最佳的推演效果」却无择优规则"
  bound_to: [f04, m-review-post-hoc-adjustment]
  tags: [open-hypothesis-space, target-not-binding, multiple-comparisons, critical]

- id: ce04
  title: 漏洞④ 主力意图叙事 + 经验／艺术吸收失败
  type: counter-example
  source_chapter: 第一章（OCR 第26、43、64–74、90–91页）/ 第二章（OCR 第80、117、123页）/ 第三章（OCR 第198页）
  source_quote: |
    "主力洗盘 / 出货 / 解套 / 诱多 / 诱空 / 轧空 / 进货……"
    "该涨不涨反为空。" / "操作是一种艺术，不是科学。" / "需要一点策略、一些经验。" / "弹性如何调整，就有赖投资者多多练习。"
  failure_mode: |
    任何一次判错可归因为「没取对箱／没综合／经验不足／心态未到位／主力骗线」，而非体系失效；
    「操作是一种艺术，不是科学」把形式化架空。
  mechanism: |
    主力意图不可独立观测、不可证伪；「先有结果、再补一个万能解释者」与 089《主力操盘手法揭秘》同构
    （本书浓度较低，词频：主力 26 / 出货 18 / 洗盘 8 / 诱空 7 / 轧空 6）。
  warning_signs:
    - "「主力洗盘 / 诱空 / 轧空」解释异动"
    - "「经验／艺术／多多练习」替代规则"
    - "「该涨不涨反为空」——失败后改口径"
  bound_to: [f05, f06, m-review-post-hoc-adjustment]
  tags: [intention-narrative, failure-absorption, art-not-science, unfalsifiable, critical]

- id: ce05
  title: 漏洞⑤ 以图例代统计（无胜率／失败率／回测／基准／成本）· 用户点名批判点 1
  type: counter-example
  source_chapter: 全量词频核验（source.txt 9,722 行）/ 第四章（OCR 第263–265页）
  source_quote: |
    "胜率 0 / 成功率 0 / 失败率 0 / 回测 0 / 回溯 0 / 显著性 0 / 滑点 0"
    "统计 20（全在转折时间统计）/ 样本 2（自承不足）/ 准确率 1（定性）/ 实证 4 · 验证 6（口语／图形印证）"
    "手续费 1 / 交易成本 1（哈兹范例明说未扣）/ 实盘 43（42 次为章节页眉）"
  failure_mode: |
    约 100+ 幅事后图例绝大多数是「信号出现 → 随后涨了」的回看印证；表4-1 的「涨幅」是台股指数
    自月线低点的涨幅，不是「按箱型突破操作的策略收益」；哈兹盈亏未扣手续费／交易成本、无基准／无样本量。
  mechanism: |
    「大量实战图例」≠ 有效性验证；没有一条材料构成「按箱型突破规则操作的胜率／失败率／回测／基准对比」。
  warning_signs:
    - "「经过实证 / 应用效果良好 / 从图中验证」＝图形印证"
    - "封面／行文以「大量案例」充当验证"
    - "统计表对象错配（转折月份 ≠ 策略绩效）"
  bound_to: [f09, m-evidence-standard-audit]
  tags: [zero-statistics, examples-instead-of-evidence, cost-excluded, parallel-with-090, critical]

- id: ce06
  title: 作者自相矛盾①「不需要考虑突破多少价位」vs「真假突破由后续波段追认」
  type: counter-example
  source_chapter: 第三章（OCR 第164页）/ 第二章（OCR 第123、257页）
  failure_mode: |
    一边说突破「不需要考虑突破多少价位，甚至是突破多少天」（＝取消一切阈值），
    一边又用「真突破则会制造出波段行情」「只要以后续行为维持真突破就是多头胜出」（＝仍需事后确认）。
  mechanism: |
    取消事前阈值后，确认责任被悄悄转移给后续走势；形式上的「无需阈值」掩盖了实质上的「事后追认」。
  warning_signs: ["同书对「突破要不要阈值」给出互斥表述", "「无需确认」与「后续确认」并存"]
  bound_to: [ce02, m-breakout-circular-definition]
  tags: [self-contradiction, threshold-vs-confirmation, critical]

- id: ce07
  title: 作者自相矛盾②「严格按照纪律」vs「操作是一种艺术，不是科学」
  type: counter-example
  source_chapter: 第二章（OCR 第79、80、81页）
  source_quote: |
    "跌破止损观察价之后，没有任何理由，必须在反弹过程中趁机出脱认赔。"
    "操作是一种艺术，不是科学。" / "方法没有对错、好坏之分，只有恰当与不恰当。"
  failure_mode: |
    规则层要求「没有任何理由」的硬纪律，元层又声明「方法没有对错」「操作是艺术」——
    硬纪律随时可被「恰当／不恰当」的经验裁量收回。
  mechanism: |
    形式化被元层免责架空；失效可归为「运用不恰当」而非规则错误。
  warning_signs: ["「必须 / 没有任何理由」与「艺术 / 不恰当」同书并存", "「反弹」又分三类需裁量"]
  bound_to: [f07, m-review-post-hoc-adjustment]
  tags: [self-contradiction, art-not-science, formalization-undermined, critical]

- id: ce08
  title: 作者自相矛盾③「经过实证」vs 零胜率统计
  type: counter-example
  source_chapter: 第一章（OCR 第11页）/ 第四章（OCR 第248页）/ 全量词频
  source_quote: |
    "以技术分析研判中长期头部区域、底部区域的准确率相对较高。"（定性、无数值）
    "根据笔者经验与实证结果，均不脱离三波段架构。"（实证＝经验、无数据）
  failure_mode: |
    「实证／验证／准确率相对较高」等措辞反复出现，但「准确率」仅 1 次且定性、无数值；
    胜率／失败率／回测／显著性全文 0 次。
  mechanism: |
    「实证」被用作「图形印证／个人经验」的同义词，读者易误读为统计检验。
  warning_signs: ["「经过实证 / 应用效果良好 / 准确率较高」无数字", "「实证」与「经验」混用"]
  bound_to: [ce05, m-evidence-standard-audit]
  tags: [self-contradiction, rhetoric-vs-statistics, critical]

- id: ce09
  title: 作者自相矛盾④「10% 中轴」vs「依箱型调成 5%」（自己示范过拟合又自己警告）
  type: counter-example
  source_chapter: 第四章 哈兹法则（OCR 第258、265页）
  source_quote: |
    "股价的操作建议以 10% 为中轴数值，增减 1%～5% 为宜……"
    "依箱型原理把 10% 调成 5%……"
    "投资者不能以本例获利增加，而轻率做出降低买卖的参考比例数据。"
  failure_mode: |
    作者一边给出「10% 中轴、最高 15%／最低 5%」的机械参数，一边示范「依箱型把 10% 调成 5%」，
    又在同段警告「不能以本例获利增加而轻率调参」。
  mechanism: |
    参数可调＝过拟合自由度；作者虽有警惕（比 090 诚实），但未给出「如何调才不算过拟合」的判据，
    把验证责任交给读者（「需读者自行设计公式验证」，OCR 第258页）。
  warning_signs: ["同一法则出现多个可调百分比", "「依实际走势调整参数」又「勿轻率调参」"]
  bound_to: [f11, m-parameter-as-is-record]
  tags: [self-contradiction, overfitting, parameter-tuning, critical]

- id: ce10
  title: 作者自相矛盾⑤「事后看图说故事人人会」vs 100+ 事后图例
  type: counter-example
  source_chapter: 结语（OCR 第272页）/ 全量图例
  source_quote: |
    "事后看 K 线图都会很笃定，那是股价已经走完了的缘故，所以事后看图说故事人人会。"
  failure_mode: |
    结语清醒点名后视镜偏误，但全书主线仍是 100+ 幅「标示 A 出现信号 → 随后涨到目标」的回看印证，
    未据此收敛结论或补统计验证。
  mechanism: |
    诚实自承提高了诚实度，却**没有补上**箱型突破规则的胜率／失败率／回测／基准这一环。
  warning_signs: ["「事后看图说故事人人会」与全文事后图例并存", "自承偏误但不改论证结构"]
  bound_to: [m-evidence-standard-audit, m-review-post-hoc-adjustment]
  tags: [self-admitted-hindsight, honesty-vs-validation, parallel-with-090, critical]

- id: ce11
  title: ★ 可转债判据不能平移（T+0／20%·30% 临停／强赎／下修／溢价率／正股联动／存续期）
  type: counter-example
  source_chapter: 全量词频（可转债 0 / 转债 0 / T+0 0 / 涨跌停 0 / 临停 0 / 强赎 0 / 溢价率 0）/ 适用边界
  failure_mode: |
    全书判据基于股票（T+1、10% 涨跌停、封涨停、除权、历史价格区间、日／周／月／季 K 线）：
    箱顶／箱底／历史价格区间／阻力支撑带在可转债 T+0（当日反复穿越）、无涨跌停但有 20%／30% 临时停牌、
    与正股联动、受强赎／下修／回售／转股溢价率压缩驱动、存续期与剩余规模受限下，均无对应物或须重新校准；
    「带量突破 + 真假突破 + 后续攻击确认」依赖日线收盘价与次日 K 线，T+0 下「次日锚」失效；
    止损幅度（买进 K 线低点、10MA／21MA、风险利润比 200%）按股票 10% 波动设计，转债波动结构／临停／
    流动性／强赎跳空均不同。
  mechanism: |
    制度与品种结构错配：全书 `可转债 0 / 转债 0 / T+0 0 / 强赎 0 / 溢价率 0`；「下修」14 次**全部是
    「向下修正」（价格回调）而非转债下修条款**——须如实标注，避免误读。
  warning_signs:
    - "把「箱顶突破 / 阻力支撑 / 历史价格区间」直接套到转债"
    - "把「封涨停」「涨停买不到」当作转债事实"
    - "把 10% 止损幅度、200% 风险利润比平移到转债"
  bound_to: [m-institution-boundary, f01, f03]
  tags: [cb-incompatible, t-plus-0, circuit-breaker, strong-redemption, cb-not-transferable, no-trading-advice]

- id: ce12
  title: ★ 融券放空／空单／轧空／诱空（用户 A 股单边、禁做空）
  type: counter-example
  source_chapter: 第二章（OCR 第82页）/ 行 962、1612、2002、2349、2445、2852、8319、8682
  source_quote: |
    "为了说明方便，操作定义以做多的方向为主，做空的方向为辅。"
    "如果这只股票能够融券操作……介入操作空单。" / "融券断头止损" / "诱空 / 轧空 / 多空双杀。"
  failure_mode: |
    全书 `融券 10 / 做空 17 / 放空 12 / 空单 22 / 轧空 6 / 诱空 7`，含具体放空、空单、回补、断头止损动作，
    属**台湾融券制度／部分 A 股两融标的**语境。
  mechanism: |
    用户主做可转债＋股票、A 股单边、不能做空；这些动作属明令禁止品种。
    ★ 本类内容**仅作「作者制度语境」在适用边界标注，不得操作化、不得输出任何做空动作或推论**。
  warning_signs: ["「融券放空 / 空单 / 回补 / 轧空 / 诱空」", "「做空为辅」"]
  bound_to: [m-institution-boundary]
  tags: [short-excluded, a-share-long-only, no-trading-advice, out-of-bound-example]

- id: ce13
  title: ★ 台指期货／选择权／5 分钟散手／哈兹台指点数（用户禁做期货）
  type: counter-example
  source_chapter: 第二章 散手操作（OCR 第106–113页）/ 第四章 哈兹台指版（OCR 第261、265–267页）/ 第三章（OCR 第162页）
  source_quote: |
    "投资者可以利用这种技术现象进行股指期货的操作……以股指期货的高杠杆特性。"
    "台指版 P = 50 点 / Q = 30 点。" / "目前的金融商品还有指数期货与选择权交易，这些商品的杠杆倍数高。"
  failure_mode: |
    `期货 11 / 台指 13 / 选择权 2 / 杠杆 12`：整节 5 分钟台指期货散手、哈兹台指点数版放空与回补、
    「于股票箱内短线来回操作」的高杠杆／日内 T+0 建议。
  mechanism: |
    用户不能做期货；股票箱型判据被越界平移到期货／选择权／高杠杆，属结构性错配。
    ★ **不得输出任何期货／选择权／保证金／双向／T+0 高频动作**；这些段落仅作「作者越界宣称」反例保留。
  warning_signs: ["「股指期货 5 分钟 / 选择权 / 高杠杆」", "「操作原理一样」式平移", "台指点数 P/Q"]
  bound_to: [m-institution-boundary]
  tags: [futures-excluded, options-excluded, margin-excluded, t-plus-0-excluded, no-trading-advice]

- id: ce14
  title: ★ 全局证据：涨停／T+1 旧生态、2 页 OCR 失败、与 090 并列保留禁止裁决
  type: counter-example
  source_chapter: 阶段 0 第五节 / 第六节 / 第七节
  failure_mode: |
    ① 「封涨停」「涨停买不到」（OCR 第43、153页）以 10% 涨跌停 + 股票 T+1 为前提，属 2005–2011 旧生态；
    ② OCR 第213页（行 7386）、OCR 第271页（行 9663）仅 `[OCR失败]`，内容缺失，不编造；
    ③ 与 090《神奇的三角形操盘法》同为画线体系但**不同轴**：093＝价格区间水平上下沿，090＝几何切线；
    090 判「整体不可证伪 / 零统计 / 零失败复盘」，093 判「局部形式化 + 局部统计 + 自承后视镜偏误，
    但核心突破判据仍事后可调」——**两书结论并列保留、禁止合并或裁决**。
  mechanism: |
    把旧生态制度前提当 2026 年 A 股／可转债当下事实，或把 090 的「整体不可证伪」套到 093、
    或拿 093 的「有统计／有亏损」给 090 背书，都会产生错误推论。
  warning_signs:
    - "「封涨停 / T+1」未标旧生态"
    - "用 090 结论裁决 093、或用 093 结论给 090 背书"
    - "把「三角形」三分（经典整理形态 / 090 自创 / 本书视为箱型变化）互相印证"
    - "补写 2 页 OCR 失败内容"
  bound_to: [m-institution-boundary, m-parallel-axes-glossary]
  tags: [old-ecosystem, ocr-failure, parallel-with-090, no-adjudication, boundary-evidence]
```
