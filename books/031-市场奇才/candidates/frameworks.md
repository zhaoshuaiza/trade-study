# 候选池 · 框架（frameworks）— 阶段 1 产出

> 来源：`books/031-市场奇才/source.txt`（145 页 OCR）。全量扫描全书后汇总。只列原文有据者；`[OCR失败]` 19 页不引用、不编造。
> 双轴标注：`layer`（idea / institution / stock-tech）+ `applicability`（transferable / stock-only / not_applicable）。宁错杀、不做筛选，交阶段 1.5 三重验证。

```yaml
- id: f01
  title: 优势 + 资金管理双必要条件
  type: framework
  source_chapter: 第四章 形成优势的必要性（OCR 页 37–38）
  source_quote: |
    "光有资金管理还不够；你还需要形成优势。所谓的形成优势，意味着你有一套方法。"
    "如果你回答不了你自己的方法是什么，那说明你对在市场上用自己的钱冒险还没有做好准备。"
  summary: |
    作者用轮盘赌（47.37% 劣势，玩越久越必输）论证：无优势时资金管理无效甚至有害（最优=一次性全押=最差策略）；
    有优势时资金管理才决定成败。两个条件是独立且并列必要的——「要么光有资金管理」和「要么光有优势」都不够。
    门罗·特劳特总结：「确保你自己具备优势，知道你的优势在哪儿，要有严格的风险控制原则。」
    落地为自检：①我能否说出自己的方法？②它是否提供优势？③我是否有风险控制？三者缺一即未准备好。
  tags: [edge, money-management, method, necessary-condition, self-check]
  layer: idea
  applicability: transferable

- id: f02
  title: 个性化方法匹配（多条成功路径，不选边）
  type: framework
  source_chapter: 第三章 根据你自己的个性来交易（OCR 页 30–33）
  source_quote: |
    "成功的交易者应当找到适合他自己个性的交易方式。"
    "此处观点并不是说，技术分析要比基本面分析好，而是说技术分析是更适合施瓦茨的方法。"
  summary: |
    作者称「读过此书只掌握这一条也算有意义的努力」。核心是「方法无优劣、只有适配」：
    施瓦茨用技术分析（能快速止损规避损失）成功，罗杰斯用基本面且轻蔑图表分析亦成功；
    琼斯活跃喊单式交易 vs 布莱克安静在家做趋势，风格完全不同。框架是「先识别自身个性/时间框架/承受力，再选方法」，
    而不是寻找唯一正确方法。作者明确并列登记、不裁决。
  tags: [personality-fit, method, plural-paths, no-arbitration]
  layer: idea
  applicability: transferable

- id: f03
  title: 入市前定退路（柯夫纳格言）
  type: framework
  source_chapter: 第八章 风险管理（OCR 页 53–54）
  source_quote: |
    "在我进入之前，我知道会从哪儿出来。"
    "在你进入交易之前，这是最后一次能保证充分的客观性。一旦你进入了交易，就将失去客观性。"
  summary: |
    建仓前基于「如果我是对的，市场不该出现的情况」预先确定退出点。理由：入场前是最后一次客观的时刻，
    入场后人会为亏损头寸找借口、造成耽搁。作者称这是让他从「一败涂地」转为「无往不胜」的转折点，
    并称若只能给一条交易建议就是这句。落地为纪律自检：入场前是否在纸上/日志写下退出条件。
  tags: [exit-before-entry, objectivity, discipline, stop-loss, self-check]
  layer: idea
  applicability: transferable
  note: 具体止损价位参数属操作层，不生成；只取「先定退路」的纪律骨架。

- id: f04
  title: 止损设在能否定设想处而非痛苦承受位（奥谢三段法）
  type: framework
  source_chapter: 第八章 风险管理（OCR 页 55–56）
  source_quote: |
    "首先，你需要知道你错在哪儿。这决定了止损水平该处的位置。然后得计算出对于这一想法，你愿意损失多少。"
    "你得在能否定自己的交易设想的水平上设定止损位，而不是基于你自己的痛苦程度设定止损位。市场并不关心你对痛苦的承受极限。"
  summary: |
    正确顺序：先定「错在哪」（决定止损位）→ 定愿意损失多少 → 由每份合约到止损的损失反推头寸规模。
    常见错误是顺序做反：先定头寸规模，再定痛苦承受极限，再倒推止损位，导致止损过近被反复触发。
    框架为「设想否决位 → 风险预算 → 规模」的自检链条，不含具体数值。
  tags: [stop-loss, risk-budget, position-sizing, sequencing, self-check]
  layer: idea
  applicability: transferable
  note: 原文含期货合约/期权替代止损的举例（页 56–57），该部分 not_applicable，仅取顺序逻辑。

- id: f05
  title: 部分平仓（第三种可能）
  type: framework
  source_chapter: 第八章 风险管理（OCR 页 60）
  source_quote: |
    "如果市场与你背道而行，而你也不知道这是为什么，那么就减半仓，你始终能再加仓。如果你做两次这样的事，那么你就减掉了3/4的仓位。"
  summary: |
    当「是否全平还是死扛」两难时，存在第三种选择：部分平仓。心理机制是「想 100% 正确」使人拒绝承认部分错误，
    结果往往以 100% 错误告终。框架：把二元决策空间扩展为「减半 / 再减半 / 全平」的连续选项，
    并强调「始终能再加仓」以保留可逆性。落地为纪律自检，不落具体仓位比例指令。
  tags: [partial-exit, decision-frame, reversibility, ego]
  layer: idea
  applicability: transferable

- id: f06
  title: 连亏/顺境双向减规模协议
  type: framework
  source_chapter: 第七章 最糟糕的时代，最好的时代（OCR 页 48–51）
  source_quote: |
    "第一，缩小你的交易规模……当我交易做得最糟糕的时候，我会按最小的头寸规模进行交易。"
    "第二，停止交易……休息一段时间……从轻仓开始。"
    "我所遭受过的最大亏损总是会紧随我实现最大盈利之后发生。"
  summary: |
    逆境两条基本建议：①缩小规模（琼斯、塞科塔、施瓦茨缩至 1/5–1/10、麦凯更极端）；②停止交易休息，轻仓重启。
    反直觉补充：顺境后同样减仓，因为最大亏损常紧随最大盈利（连胜→自满→草率 / 高度暴露）。
    框架为状态识别 + 动作规则：识别「连续亏损 / 异常顺利」两种状态 → 各自触发减规模，
    并每日画权益曲线以更早识别持续亏损（马库斯）。
  tags: [drawdown, size-reduction, stop-trading, equity-curve, state-recognition]
  layer: idea
  applicability: transferable
  note: 只取「缩小/停止/休息」的纪律骨架；具体头寸倍数 1/5、1/10 原封照抄作史料，不生成实盘指令。

- id: f07
  title: 四种交易（赚/亏 × 好/坏）
  type: framework
  source_chapter: 第十二章 亏损是游戏的一部分（OCR 页 75）
  source_quote: |
    "实际上，存在四种类型的交易：赚钱的交易和亏损的交易，再加上好的交易和糟糕的交易。"
    "一次好的交易会亏钱，而一次糟糕的交易能赚钱。"
  summary: |
    把「结果导向的二元分类」升级为「过程 × 结果」的四象限：按正期望过程执行=好交易（即使亏钱），
    赌博式执行=糟糕交易（即使赚钱）。抛硬币赔率例（正面付100/反面收200）说明单次输钱不代表决策错误。
    落地为复盘自检：先判「过程好不好」，再记「结果赚不赚」，两者分开记账。
  tags: [four-quadrants, process-vs-outcome, probability, review]
  layer: idea
  applicability: transferable

- id: f08
  title: 有所不为 / 坐的智慧（耐心双阶段）
  type: framework
  source_chapter: 第十三章 耐心（OCR 页 79–83）
  source_quote: |
    "有所不为，完完全全什么都不做，除非真的需要做些什么。"（罗杰斯）
    "成功交易处于交易之间。就像没有演奏出来的音符对于音乐很重要一样，没有做的交易对于交易的成功也很重要。"
    "永远都不会是我的思想为我大赚一笔。一直是就那么坐着帮了我。"（《股票作手回忆录》引）
  summary: |
    耐心分两段：①入场前——条件不合适 / 收益风险比不理想 / 看不懂（格林布拉特「跳过那家公司」）就完全不做，
    等「像把钱从地上捡起来那样明朗」的机会；②持有中——「坐得住」让好交易跑到合理收益，
    不因蝇头小利过早清仓（「专业人士因蝇头小利而破产」）。配套认知：80/20（80% 利润来自 20% 想法）；
    「交易成功率是最不重要的绩效统计，甚至可能与绩效负相关」。
  tags: [patience, inaction, sit-tight, 80-20, win-rate-critique]
  layer: idea
  applicability: transferable

- id: f09
  title: 不忠诚 / 观点灵活性（清仓 vs 反转）
  type: framework
  source_chapter: 第十四章 不忠诚（OCR 页 84–89）
  source_quote: |
    "好的交易者会在认为自己犯错时进行清仓；伟大的交易者会在认为自己犯错时转变自己的头寸。"
    "我会乐于接受那种感情上难以接受的信息……当市场情况与我的预期背道而驰时，我始终会说：那我就退出来吧。"
  summary: |
    对头寸与观点不感情用事：市场「告诉你在错了」就改（奥谢 2009 反转、琼斯 180 度转向、普拉特「全扔掉」、
    德鲁肯米勒 1987 连续两次反转头寸、杰米·梅从看多干散货经研究转为做空）。
    附带纪律：不要公开宣扬观点，否则会对自己的预测投资、更难转变（琼斯「避免让我的交易观点受到公开观点影响」）。
    框架为「观点—证据—更新」循环，不落具体方向。
  tags: [flexibility, non-attachment, update-belief, public-commitment-bias]
  layer: idea
  applicability: transferable
  note: 案例中做空/期权/杠杆头寸为制度层史料，not_applicable；只取「观点更新」框架。

- id: f10
  title: 市场反应解读（消息 vs 价格反应）
  type: framework
  source_chapter: 第十九章 市场反应（OCR 页 101–108）
  source_quote: |
    "当市场出现利好消息而仍在下跌时，这意味着市场很弱；当市场出现利空消息而仍能上扬时，这意味着市场是健康的。"
    "对于市场消息出现与预期相反的反应会比消息本身更有意义。"
  summary: |
    读「市场对消息的反应」而非消息本身：利好不涨=弱、利空不跌=健康（佐尔纳原则）；
    黄金在第一次海湾战争利好兑现后回落=利空信号（麦凯）；取消金本位/墨西哥违约后市场反涨（达里奥：危机触发央行宽松）。
    延伸：买最强、抛最弱（拉姆齐「能弹出水面的排球」、马库斯棉花封涨停却收窄=顶部）；相关性失效也是线索（铜不跟股票反弹）。
    落地为**状态识别自检**：记录「预期反应 vs 实际反应」的背离，不生成买卖指令。
  tags: [market-reaction, price-action, relative-strength, state-recognition]
  layer: idea
  applicability: transferable
  note: 只作状态识别素材；书中做空/期货个案为史料，不作判据。

- id: f11
  title: 直觉 vs 冲动辨析
  type: framework
  source_chapter: 第十七章 情绪与交易（OCR 页 111–112）
  source_quote: |
    "冲动交易不该与直觉交易相混淆。前者几乎总是不好的想法，而后者对于资深交易者来说是大概率交易。"
    "在我看来，直觉只是一种潜意识的经验……诀窍在于，要区分出你希望发生的和你知道会发生的。"
  summary: |
    直觉=对过去相似情形的潜意识认知（作者自承无法随意挖掘潜意识，故须警惕）；冲动=未经计划/为补亏加仓/听推荐/提前落袋。
    框架是「三问自检」：这个想法来自过往经验模式还是当下情绪？我是在描述「希望发生的」还是「知道会发生的」？
    持仓是否扭曲了我对看跌/看涨信号的解读？用于阻止情绪污染分析。
  tags: [intuition-vs-impulse, emotion, self-awareness, decision-hygiene]
  layer: idea
  applicability: transferable

- id: f12
  title: 错误→原则的复盘闭环（交易日志）
  type: framework
  source_chapter: 第二十章 错误的代价（OCR 页 127–130）
  source_quote: |
    "无论何时我要进行交易都会在便签簿上写下理由。当我结束交易时，我会看到底发生了什么，并将其与当初要进行交易时的理由和预期做一对比。"
    "每天我都会把自己的卡片复印出来，然后在家里进行回顾……你需要明确成功者为什么会成功，而失败者为什么会失败。"
  summary: |
    达里奥「写交易理由→对比结果」、麦凯「每天复印交易卡片回顾」、克拉克「分析 P&L，在能赚钱的上面多花心思」、
    桥水原则「要明白如果错误能让人学到东西的话，那就是好的」。闭环：记录理由 → 结束时对比 → 归因 →
    提炼为可复用原则 → 避免重复犯错。「交易中犯错无法避免，但可以避免犯相同的错误」。
  tags: [journal, error-learning, post-mortem, kaizen, self-check]
  layer: idea
  applicability: transferable

- id: f13
  title: 反舒适检查（人趋舒适 → 决策劣于随机）
  type: framework
  source_chapter: 第十六章 做让自己不舒服的事（OCR 页 99–104）
  source_quote: |
    "常常感觉不错的时候，就要犯错了。"（埃克哈特）
    "如果这事让人感觉不错，就不要做。"（丹尼斯）
    "人类进化是为了寻求舒适，而市场并不会让人感到舒适。"
  summary: |
    埃克哈特「表现优异的猴子」：人寻求舒适导致做出比随机更糟的决策——高抛低吸（逆趋势的召唤）、落袋为安、
    为规避损失死扛都是「感觉不错但做错」。行为经济学佐证（卡尼曼/特沃斯基预期理论：对收益风险规避、对亏损风险承担
    → 砍利润放亏损）。框架：把「这个决定让我舒服吗」当作反向警报信号，触发二次审查。
  tags: [discomfort, behavioral-bias, prospect-theory, counter-intuitive]
  layer: idea
  applicability: transferable
  note: 期权/套利个案（格林布拉特 LEAPS、索普静态套利）为制度层史料，not_applicable。

- id: f14
  title: 动态 vs 静态交易（围绕仓位交易 / 逐步建平仓）
  type: framework
  source_chapter: 第十八章 动态交易与静态交易（OCR 页 95–100）
  source_quote: |
    "你不必一次就满仓或完全清仓……通常逐步建仓和减仓会更好些。"
    "通过避免做出孤注一掷的决定，采取逐步建仓和逐步减仓，你虽然得不到最好的结果，但永远也不会碰上最糟的结果。"
  summary: |
    两层：①逐步建仓/清仓替代一次性满仓/清仓，降低「刚建仓就浮亏被迫离场」与「回吐利润被洗出」的概率；
    ②围绕仓位交易（巴罗迪马斯「市场有利时把一部分钱落袋，仓位更轻」）——作者明言不建议模仿其逆势加仓手法，
    只取「围绕仓位做动态调整比静态进出更有利」的一般思想。含「与时俱进」：规则只在特定时间适用特定市场。
  tags: [dynamic-vs-static, scale-in-out, position-management, adaptability]
  layer: idea
  applicability: transferable
  note: 巴罗迪马斯逆势加仓/做空为史料，not_applicable；只取「避免孤注一掷」的纪律骨架。

- id: f15
  title: 破产双路径（亏大 vs 赚小）
  type: framework
  source_chapter: 第十三章 耐心（OCR 页 83）
  source_quote: |
    "菜鸟会因遭受大幅亏损而破产，而专业人士会因蝇头小利而破产。"
    "人的本性是寻求获利机会的最大化，而不是让盈利本身最大化。"
  summary: |
    两类破产机制：新手=大亏不止损；专业者=过早兑现小利，使好交易无法达到合理收益，长期总收益被侵蚀。
    框架是识别「我正追求『交易次数/胜率』还是『盈利本身』」，并把「让好交易跑到合理收益」列为与止损并列的纪律。
  tags: [ruin-paths, profit-maximization, win-rate-trap, discipline]
  layer: idea
  applicability: transferable

- id: f16
  title: 仓位与波动率/相关性联动
  type: framework
  source_chapter: 第十五章 仓位很重要（OCR 页 96–98）
  source_quote: |
    "如果想要保证风险情况差不多始终是一样的，那么需要将仓位大小对市场波动率所出现的明显变化进行调整。"
    "如果不同的仓位是正相关的，那么……仓位应小一些。"
  summary: |
    风险一致性原则：同样仓位在不同波动率环境下风险不同，需随波动率上升下调；多个正相关头寸会放大组合尾部损失，
    需整体缩小。索普用协相关矩阵对高度相关的看涨/看空信号同时建仓时缩小规模。
    框架为「名义仓位 → 波动率调整 → 相关性调整」的自检链条，不输出任何具体仓位比例。
  tags: [volatility, correlation, position-sizing, portfolio-risk]
  layer: idea
  applicability: transferable
  note: 原文含杠杆倍数例子（4 倍→2 倍，页 97）为制度层史料，not_applicable，不生成杠杆指令。
```
