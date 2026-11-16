# 候选池 · 反例（counter-examples）— 阶段 1 产出

> 来源：`books/031-市场奇才/source.txt`。反例是下游 B（Boundary）段的核心素材。只取有机制、有警告信号者。
> 制度层操作失败个案一律 `not_applicable`、仅史料；不生成任何具体交易指令。

```yaml
- id: ce01
  title: 自报战绩不可核验（全书结构性盲点）
  type: counter-example
  source_chapter: 全书（前言/各章战绩叙述）
  source_quote: "他的基金平均年复合收益率达到了33%，最大幅度的一次亏损仅为6%。""（SAC）我最好的交易员也只能在63%的时间里赚钱。"
  summary: 琼斯 62%/三位数、布莱克 45%/65 连正、柯夫纳 87%、索普 19.1%、德鲁肯米勒近 30%、格林布拉特 50%、SAC 63% 等
  全部为访谈自报，无第三方审计、无样本量、无时间区间一致口径、无可复核对账。全书回测/样本量/显著性/净值曲线 0 命中。
  failure_mode: 把访谈自报战绩当成"这套方法可被复制/稳定获利"的统计证据。
  mechanism: 幸存者偏差 + 选择性披露 + 事后叙述；赢家才有机会被访谈，失败者沉默。
  warning_signs: ["用战绩代替可复核统计", "无样本量/无失败率/无对账单", "以'大量案例'充当有效性验证"]
  bound_to: [system-overclaim-review, 所有卡 B 段]
  tags: [counter-example, unverifiable, survivorship, critical]
  layer: idea
  applicability: transferable

- id: ce02
  title: 短期成功被误认为技巧（运气错觉）
  type: counter-example
  source_chapter: 第五章（OCR 页 42–43）
  source_quote: "在抛硬币试验中，之所以有些人能抛出比例超过60%的正面，只是出于运气……如果能在刚开始涉足交易时赢面大过50%，就会将他们的成功归于超凡的决策制定技巧。"
  summary: 交易是唯一"业余者一开始就能有 50% 概率蒙对"的职业，这种短期成功会蒙骗新手，使其误以为掌握了技巧。
  1000 人抛 10 枚硬币约 30% 会抛出 ≥60% 正面，纯属运气。
  failure_mode: 用早期盈利验证自己的方法/天赋。
  mechanism: 二元决策 + 高基础成功率 → 短期结果无法区分技巧与运气。
  warning_signs: ["刚入场就连续盈利", "把好运气归因于决策技巧", "用几笔盈利证明方法有效"]
  bound_to: [f01, system-overclaim-review]
  tags: [counter-example, luck, overconfidence]
  layer: idea
  applicability: transferable

- id: ce03
  title: 无优势时资金管理有害（轮盘赌谬误）
  type: counter-example
  source_chapter: 第四章（OCR 页 37）
  source_quote: "如果你不具备优势，那么最优资金管理策略就是一次性将所有钱都下注——而这也正是最差资金管理策略的一个缩影。当你不具备优势时，资金管理帮不了你什么。"
  summary: 负期望游戏玩越久越必输；此时"分散/控仓"反而延长亏损。必须先有优势，资金管理才有意义。
  failure_mode: 只学风控/仓位，不检验方法是否有正期望。
  mechanism: 负期望下，任何延长游戏时间的行为都增加总损失。
  warning_signs: ["说不出自己的方法", "把资金管理当作唯一法宝", "从不检验优势是否存在"]
  bound_to: [f01, p03]
  tags: [counter-example, edge, money-management]
  layer: idea
  applicability: transferable

- id: ce04
  title: 系统过度优化（事后拟合陷阱）
  type: counter-example
  source_chapter: 第十六章（OCR 页 104）
  source_quote: "一套系统越是被优化以改善其在过去的表现，其在未来越没可能表现优秀。问题就在于，该系统令人印象深刻的模拟结果是通过事后了解到过去的价格而实现的。"
  summary: 人为添加规则规避过去糟糕情形→权益曲线越来越平滑→"赚钱机器"→实盘失效。与 CLAUDE.md 4.1「参数原封不动」原则一致。
  failure_mode: 用历史数据反复调参优化出完美曲线。
  mechanism: 事后信息泄露 + 曲线拟合噪声；舒适感替代了稳健性。
  warning_signs: ["模拟曲线异常平滑", "规则越来越多以规避过去亏损", "优化后声称几乎不回撤"]
  bound_to: [system-overclaim-review, f13]
  tags: [counter-example, overfitting, backtest-illusion, critical]
  layer: idea
  applicability: transferable

- id: ce05
  title: 把"自信/直觉/好交易毫不费力"当可证伪方法
  type: counter-example
  source_chapter: 第十一/十七/六章（OCR 页 72、111、47）
  source_quote: "当在你做交易时，你就知道了。""在我看来，直觉只是一种潜意识的经验。""完美的交易应当是毫不费力的。"
  summary: 作者自承直觉"无法随意挖掘潜意识"、自信因果双向，这些命题不可证伪、不可操作化；
  "好交易毫不费力"是体验描述，不是判据。→ critical_only 审查。
  failure_mode: 把不可证伪的体验话术当成可执行方法或成功保证。
  mechanism: 模糊命题可兼容任何结果，失败可被归因于"信心不够/不够放松"。
  warning_signs: ["'你就是得相信自己'", "'凭直觉就行'无判别方法", "'做得对就不费力'用于归因失败"]
  bound_to: [system-overclaim-review]
  tags: [counter-example, unfalsifiable, critical]
  layer: idea
  applicability: transferable

- id: ce06
  title: 依他人建议交易（时间框架错配）
  type: counter-example
  source_chapter: 第十章（OCR 页 69–70）
  source_quote: "问题在于，如果你听从其他任何人的建议，无论该交易者技术多好或有多聪明，我保证结果都会很糟糕。"
  summary: 对方是超短线（长线=一天），作者是两周级，同一"看多"对两人含义完全相反；作者平仓后对方当日翻空赚钱，作者踏空。
  failure_mode: 未辨明对方时间框架/风格即照搬建议。
  mechanism: 同一市场观点在不同持有期内可对应相反操作。
  warning_signs: ["向他人要方向", "未问对方周期", "因别人反对就放弃自己的判断"]
  bound_to: [p16, f11]
  tags: [counter-example, advice, time-frame]
  layer: idea
  applicability: transferable

- id: ce07
  title: 公开预测导致自我绑定
  type: counter-example
  source_chapter: 第十四章（OCR 页 90）
  source_quote: "很有可能你对市场的敏锐直觉会给别人留下印象，这样你就有可能变成在对自己的预测投资……你会更犹豫不定。"
  summary: 公开观点后，转变立场需付出面子代价，于是为错误预测找理由；塞科塔白银例（"我错不起"）。
  failure_mode: 把公开表态当作承诺，妨碍观点更新。
  mechanism: 承诺一致性偏误 + 自尊保护。
  warning_signs: ["公开后不愿改口", "为旧预测找解释", "'我错不起'"]
  bound_to: [p17, f09]
  tags: [counter-example, commitment-bias, ego]
  layer: idea
  applicability: transferable

- id: ce08
  title: 追涨杀跌式"逆趋势的召唤"与落袋为安
  type: counter-example
  source_chapter: 第十六章（OCR 页 100）
  source_quote: "如果股价跌至6个月中的低点时买入，那么会让人感觉很好，因为你比其他任何在前6个月内买入这只股票的人都聪明……紧随而来的会是亏损策略。"
  summary: 高抛低吸、蝇头小利落袋、为规避损失死扛——三者都是"感觉不错但做错"，使人做出比随机更糟的决策。
  failure_mode: 以情绪舒适度为决策依据。
  mechanism: 进化偏好舒适 + 预期理论（对收益风险规避、对亏损风险承担）。
  warning_signs: ["抄底让我显得聪明", "小赚就急于兑现", "回本就卖维护自尊"]
  bound_to: [f13, p04]
  tags: [counter-example, behavioral, comfort-bias]
  layer: idea
  applicability: transferable

- id: ce09
  title: 为补亏而加仓 / 寻求刺激
  type: counter-example
  source_chapter: 第十一/十七章（OCR 页 107、111）
  source_quote: "无论何时你努力想把所有的亏损都立刻补回来，基本上都注定会失败。""市场是一个会让你为寻求刺激而付出高昂代价的地方。"
  summary: 福克纳客户已形成成功系统却嫌 7000 美元"太没意思"，最终爆仓；德鲁肯米勒孤注一掷救公司（"如果你必须要赢，那你就赢不了"）。
  failure_mode: 把交易当刺激来源或以翻本为目标。
  mechanism: 情绪唤醒替代了计划执行；赌徒心态。
  warning_signs: ["急着把亏损赚回来", "交易让我兴奋", "无计划临时加仓"]
  bound_to: [f11, risk-first-discipline]
  tags: [counter-example, revenge-trading, stimulation]
  layer: idea
  applicability: transferable

- id: ce10
  title: 冲动交易（听推荐/未到目标就落袋）
  type: counter-example
  source_chapter: 第十七章（OCR 页 109–111）
  source_quote: "可能没有什么样的交易比冲动交易失败率更高了……未经计划的交易，或者在还未达到目标位或止损位时就把头寸的利润落袋为安，又或者是因为某位朋友或所谓的市场专家的推荐就做出了一笔交易。"
  summary: 柯夫纳大豆价差例中因经纪人一句话撤掉空头保护→账户减半；马库斯大豆盈利冲动兑现→踏空 12 天涨停、服氯丙嗪。
  期货个案 not_applicable；只取"冲动决策"机制。
  failure_mode: 用即时情绪覆盖既定计划。
  mechanism: 外界刺激 + 群体兴奋 → 保护性结构被拆除。
  warning_signs: ["临时接电话/看消息就改单", "未到目标就落袋", "朋友推荐就买"]
  bound_to: [f11, trader-mindset-discipline]
  tags: [counter-example, impulsivity, plan-breaking]
  layer: idea
  applicability: transferable

- id: ce11
  title: 混淆直觉与冲动（希望 vs 知道）
  type: counter-example
  source_chapter: 第十七章（OCR 页 111–112）
  source_quote: "诀窍在于，要区分出你希望发生的和你知道会发生的。"
  summary: 持仓者会忽视看跌迹象、建仓晚者无视走高信号、公开预测者排斥相反证据；潜意识思维也受情绪扭曲，
  而作者承认无法挖掘潜意识 → "直觉"须极度警惕。
  failure_mode: 把持仓愿望包装成"直觉"。
  mechanism: 认知失调 + 确认偏误。
  warning_signs: ["我说不清为什么但就是觉得", "只看见支持持仓的证据", "对相反证据本能排斥"]
  bound_to: [f11]
  tags: [counter-example, intuition, confirmation-bias]
  layer: idea
  applicability: transferable

- id: ce12
  title: 连胜后自满与高度暴露
  type: counter-example
  source_chapter: 第七章（OCR 页 51）
  source_quote: "接连获胜会导致人自满，而自满会让人在交易时很草率。在那些能大捞一笔的时期，交易者几乎不可能去考虑会出什么问题。"
  summary: 最大亏损常紧随最大盈利；顺境是高度暴露期，须减仓/警惕。
  failure_mode: 顺境中加码与放松检查。
  mechanism: 自满 + 未考虑最坏情况。
  warning_signs: ["刚大赚就想加码", "不再想'会出什么问题'", "所有头寸都在进行中"]
  bound_to: [p14, f06]
  tags: [counter-example, complacency, exposure]
  layer: idea
  applicability: transferable

- id: ce13
  title: 严守纪律 vs 与时俱进（未裁决张力）
  type: counter-example
  source_chapter: 第十八章 vs 第九/十一章（OCR 页 95 vs 65、72）
  source_quote: "在长期取得成功的交易者都是能与时俱进的……他们这时就已经打破了那些规则。"
  summary: 本书同时强调"严守纪律"（受伤立刻离场、坚持计划）与"打破旧规则"（规则有有效期）。两者非矛盾而是适用对象不同：
  纪律针对执行计划，与时俱进针对规则本身。**按 CLAUDE.md 4.3 只增不改、并列登记、不裁决**。
  failure_mode: 用一句口号覆盖另一情境（"守纪律"变成拒绝更新；"与时俱进"变成随意破坏纪律）。
  mechanism: 抽象层次混淆。
  warning_signs: ["用'纪律'为由拒绝承认规则失效", "用'与时俱进'为由随意改计划"]
  bound_to: [p15, p20, 所有卡 B 段]
  tags: [counter-example, conflict-registered, no-arbitration]
  layer: idea
  applicability: transferable

- id: ce14
  title: 孤注一掷 / 过度杠杆（制度层）
  type: counter-example
  source_chapter: 第十一/十五/十七章（OCR 页 108、93、95）
  source_quote: "他取出公司全部的5万美元，作为对国库券期货构建高杠杆看涨头寸的保证金……4天后……德鲁肯米勒什么都没了。"
  summary: 分析正确但杠杆/孤立一掷导致爆仓；琼斯棉花单笔亏账户 60–70%、塞德勒翻倍仓位被洗出。
  **制度层 not_applicable**：杠杆/保证金/期货操作仅史料，禁止生成任何具体指令；只取"仓位过大→恐惧驱动决策"的思想层教训。
  failure_mode: 把高杠杆重仓当作"有信心"的表现。
  mechanism: 仓位超出情感承受能力→对正常波动反应过度。
  warning_signs: ["单笔押上大部分资金", "早上醒来就担心仓位", "分析对却因仓位出局"]
  bound_to: [p10, p11, p12, institution-boundary-audit]
  tags: [counter-example, leverage, over-sizing, institution-reference]
  layer: institution
  applicability: not_applicable

- id: ce15
  title: 止损位设置死板（触发后反转）
  type: counter-example
  source_chapter: 第八章（OCR 页 56–57）
  source_quote: "止损位被触发后，原始头寸会发生反转……如果股票先跌至21.80美元，之后又反弹至30美元，那么交易者仍会面临每股约2美元的损失。"
  summary: 止损过近导致"讲纪律地重复犯同样错误"（纳斯达克日内交易员每日平仓却重复错误）；作者同时介绍期权替代方案。
  **期权替代部分 not_applicable**；只取"止损位应由设想否决点决定"的思想层。
  failure_mode: 止损基于痛苦阈值而非设想失效。
  mechanism: 正常波动触发止损 → 方向判断正确却出局。
  warning_signs: ["止损频繁被扫", "止损位由'能亏多少'倒推", "出局后很快想杀回"]
  bound_to: [f04, p09]
  tags: [counter-example, stop-loss, whipsaw]
  layer: idea
  applicability: transferable

- id: ce16
  title: 把访谈个案/类比当可执行判据
  type: counter-example
  source_chapter: 全书（禅与射箭、猎豹、排球、棋盘、游戏比喻等）
  source_quote: "该书的核心观点是，你得学会让箭自动射中目标……完美的交易应当是毫不费力的。"
  summary: 书中大量类比是修辞载体，不是判据；作者明言"不打算介绍如何进行交易，也不提供任何建议"。
  任何把具体访谈交易（做空、期权、杠杆、期货个案）转成买卖点的做法都违背原书意图。
  failure_mode: 从叙事中抽取"可执行信号"或把故事当统计。
  mechanism: 叙事可读性误导为方法可复制性。
  warning_signs: ["从故事里提炼买卖点", "把类比当规则", "把自报战绩当有效性证据"]
  bound_to: [system-overclaim-review, source-router, 所有卡 B 段]
  tags: [counter-example, narrative-vs-method, critical]
  layer: idea
  applicability: transferable
```
