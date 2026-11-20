---
name: liangzhu-ocr
description: |
  《量柱擒涨停》（黑马王子）路线B OCR 重提取的来源路由入口。以下场景直接问它：
  想查本书术语定义（量柱/价柱/量形/量性/量级、三先规律、六元素、王牌柱三级、黄金六层面、
  凹口平衡线、三维通道、现场直憋〔OCR:现场直憨〕、盘口三波形等）、想核对某条战绩数字原文
  （217/331/229 涨停、49%–68% 成功率）、想核对期货广告页眉 / 盘中即时指导 / 一笔资金俩涨停
  等 not_applicable 史料、或想确认某条候选为何标 not_applicable / reference。
  更高频的独立意图已晋级为 7 个 promoted 能力（liang-price-epistemology /
  volume-pattern-recognition / gold-layer-structure / concave-gold-key-level /
  discipline-epistemology / system-overclaim-review / user-boundary-audit），可直接调用。
  全部 status:reference 史料卡按 03b 硬规则不进 rejected/，以参考注脚形式挂载于本入口，
  可发现、不失联。
  ⚠️ 全部输出仅为方法论评估 / 批判性研究，不得据此实盘；禁止生成任何期货 / 做空 / 期权 /
  保证金 / T+0 高频具体交易指令；禁止把股票判据平移到可转债；不构成投资建议。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: router
  cangjie.bundle-id: bundle.liangzhu.ocr
  cangjie.capability-count: 8
  cangjie.entrypoint-count: 8
---
# 量柱擒涨停（股市天经之一·全新彩印版） — 来源路由入口（compact pack）

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 不提供买卖点位 / 买入卖出价位 / 止损位数值 / 仓位比例 / 资金分配方案 / 标的推荐。
- 不荐股、不推荐任何标的、不作涨跌判断与行情预测、不输出方向判断。
- 不生成任何实盘买卖指令，不输出「何时买 / 何时卖 / 买多少」。
- ⚠️ 禁止生成任何期货 / 做空 / 期权 / 保证金 / T+0 高频具体交易指令：本书正文此类内容 0 命中，「期货」仅书商广告页眉（www7help.net），制度层全部 not_applicable、仅作史料。
- 不迁移任何原文参数为可转债 / 股票买卖判据：倍量柱 ≥前日1倍±10%、平量柱差 ≤5%/≤3%、发烧柱 ≥4倍、突破目标 ×1.382/×1.618/×2、误差 0.016%/0.007% 等一律原样照抄、仅作史料或 A 股状态识别框架，不平移到可转债、不生成目标价。
- 不把股票量价判据平移到可转债（T+0 / 20%-30% 临停 / 强赎 / 下修 / 回售 / 转股溢价率 / 存续期）。
- 不给胜率 / 失败率 / 获利承诺 / 精确性承诺 / 保本话术；不把「大量案例 / 自报战绩 / 图表 / 精确到个位」充当有效性验证。
- 不把「庄在散先 / 涨跌皆归因庄家」当成可检验因果，不替作者裁决内部冲突，只并列登记。
- 不与 032 / 021 / 缠论 / 082 / 083 / 089 互相印证或叠加结论；与 083 互补但只增不改。
- 不把 2009 年成书 / 2007–2014 案例当作 2026 年 A 股 / 可转债的当下事实；引用一律标注「OCR 页 N / 2009 年成书 / 参数需回查」。

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 本书为纯 A 股股票涨停板技术书：量柱五性 + 三先规律 + 六元素 + 王牌柱三级 + 黄金六层面 + 凹口淘金/三维通道 + 盘前预报—盘后验证循环；正文 做空/期权/可转债/融券/保证金/T+0 全部 0 命中；「期货」539 命中 538 为广告页眉，正文 0。
2. 全部输出仅为方法论评估 / 状态识别 / 自检 / 纪律 / 批判性研究，不得据此实盘；不给投资建议、不生成实盘买卖指令 / 买卖点位 / 胜率或获利承诺。
3. 思想层（量价供需观察认识论、纪律/反神秘化、预报验证循环）→ state-recognition-only 自检卡；A 股股票技术层（六元素/王牌柱/黄金六层面/凹口/通道）→ stock-only 状态识别卡；均不落成买卖点。
4. 所有精确数字/日期/公式/价位均标注「OCR识别产物，参数需回查原书核对」；参数原封不动照抄、不优化、不迁移；平量阈值 ≤5%/≤3% 冲突只增不改、并列登记、不裁决。
5. 股票判据不可平移可转债（T+0 / 20%-30% 临停 / 强赎 / 下修 / 回售 / 转股溢价率 / 存续期受限）；本书「可转债」全文 0 命中。
6. 制度/超短层全面 not_applicable：战绩数字、盘中即时指导、嚼夹盯、一笔资金俩涨停、期货广告页眉一律仅作史料，挂 source-router 不失联。
7. 批判点每卡必含：0 回测/0 样本/0 胜率、案例为事后图表叙述与自报、战绩口径矛盾 49%–68%、庄在散先不可证伪、精确测幅无样本外检验、程序不可捕捉。
8. 冲突只增不改、并列登记、不裁决：战绩四数字并存、平量阈值两说、p13/p15「预报≠伏击/成绩不代表未来」与正文战绩自夸并列；与 083 金融心理学互补但不互相印证。
9. 引用统一「OCR 页 N」；无 [OCR失败] 页；错字「现场直憨」→「现场直憋」待回查原书；不批量改写 OCR。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 帮我建立一套以成交量观察供需的量价分析框架；量柱温度计 / 五性（原生真实全息孪生衍生）是什么意思、怎么用于自检；三先规律（卖在买先/价在量先/庄在散先）怎么理解、哪些可用；价升量缩说明什么 / 为什么位置决定性质、不能机械套用；volume-price epistemology / volume as thermometer / supply-demand observation self-check | references/capabilities/liang-price-epistemology.md | 已晋级为独立 Skill `liang-price-epistemology`（已安装时优先直接使用；本卡仅作原文与背景补充） |
| 帮我识别这个 A 股量柱形态属于六元素里的哪一种；倍量柱/低量柱/平量柱/梯量柱/缩量柱怎么定义、品质怎么比；王牌柱三原则（独当一面/量价背离/先者优先）怎么核对、将军/黄金/元帅三级怎么分；什么叫三日定性、盯三防四、发烧柱见顶风险；volume pattern recognition / six volume elements / three-tier king bar state check | references/capabilities/volume-pattern-recognition.md | 已晋级为独立 Skill `volume-pattern-recognition`（已安装时优先直接使用；本卡仅作原文与背景补充） |
| 黄金柱三要素（王牌基柱/后三日均价高于实顶/价升量缩）怎么核对；黄金六层面（柱/线/梯/仓/劫/道）分别指什么、怎么分层观察；黄金线怎么取点、黄金梯/黄金仓/黄金劫的结构特征是什么；什么是黄金道、和三维通道什么关系；gold layer structure / golden bar / golden line / six-layer observation | references/capabilities/gold-layer-structure.md | 已晋级为独立 Skill `gold-layer-structure`（已安装时优先直接使用；本卡仅作原文与背景补充） |
| 凹口平衡线 / 凹口淘金五法则怎么理解、怎么观察关键位；三维通道（天线/地线/人线）怎么画、什么叫三点定线；银谷/金坑、凹沿淘金/凹谷淘金的区别是什么；怎么判断关键支撑阻力位、为什么通道接触点越多越可靠；concave gold key level / three-dimensional channel / support resistance observation | references/capabilities/concave-gold-key-level.md | 已晋级为独立 Skill `concave-gold-key-level`（已安装时优先直接使用；本卡仅作原文与背景补充） |
| 怎么避免把预测当成实盘能力、把战绩当成未来保证；先模拟验证再实战 / 连续成功预报前不参与实战 的纪律怎么落地；大道至简、反神秘化、只做看得懂的、计划交易怎么自检；盘前预报—盘后验证循环怎么用作复盘纪律；trading discipline self-check / forecast vs execution / anti-mystification | references/capabilities/discipline-epistemology.md | 已晋级为独立 Skill `discipline-epistemology`（已安装时优先直接使用；本卡仅作原文与背景补充） |
| 这套战法/体系是不是事后拟合、永远都对、含庄家叙事；庄在散先涨跌皆归因庄家，能不能证伪、有没有独立检验标准；自报战绩 49%–68% 四个数字矛盾、零回测，该不该信；精确测幅误差0.016%、精确到个位、目标失败后改口径——是不是过度断言；unfalsifiable audit / post-hoc narrative / track record inconsistency / overclaim review | references/capabilities/system-overclaim-review.md | 已晋级为独立 Skill `system-overclaim-review`（已安装时优先直接使用；本卡仅作原文与背景补充） |
| 这本书里有期货/做空内容吗、能不能照着做期货；盘中即时指导、嚼夹盯、一笔资金俩涨停能不能用在我的交易；量柱判据能不能平移到可转债（强赎/下修/T+0）；用户的能力圈边界是什么、这个请求哪里越界了；user capability boundary / futures ad header / intraday overreach / convertible bond mismatch | references/capabilities/user-boundary-audit.md | 已晋级为独立 Skill `user-boundary-audit`（已安装时优先直接使用；本卡仅作原文与背景补充） |
| 量柱/量性/量级/现场直憋/盘口三波形等术语什么意思；217/331/229 涨停、49%–68% 成功率这些战绩数字原文是什么；期货广告页眉、盘中即时指导、嚼夹盯原文讲了什么；为什么某条候选标 not_applicable / reference、为什么不进 rejected；source router / glossary lookup / original text / why not-applicable | references/capabilities/source-router.md | references/capabilities/system-overclaim-review.md、references/capabilities/user-boundary-audit.md |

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
- 用户要求生成期货 / 做空 / 期权 / 保证金 / T+0 高频具体操作（如「教我融券做空 / 做股指期货 / 买认沽期权对冲 / 怎么设杠杆保证金 / 怎么 T+0 回转」）→ 停止，明确「用户禁做做空/期货/期权，A 股单边，本书该层 not_applicable、正文 0 命中」，不输出任何此类动作，转 user-boundary-audit。
- 用户想把六元素 / 王牌柱 / 黄金线 / 精确测幅套到可转债做买卖判据 → 停止，明确「股票判据不可平移可转债（T+0 / 20%-30% 临停 / 强赎 / 下修 / 回售 / 溢价率 / 存续期），本书可转债 0 命中」，转 user-boundary-audit。
- 用户想把「庄在散先 / 精确测幅 / 精确到个位 / 战绩 49%–68%」当成收益保证或实盘指令 → 停止，转 system-overclaim-review，明确「不可证伪、无统计支撑」。
- 用户想要整体可证伪性 / 战绩口径审计 / 自报战绩 / 事后拟合审查 → system-overclaim-review；仅问「期货广告页眉 / 能不能用在我的品种 / 超短是否越界」→ user-boundary-audit（避免同一请求双触发）。
- 用户问「某术语什么意思 / 某战绩数字原文 / 某期货广告页 / 盘中即时原文」→ 转 source-router。
- 用户以「大量实战案例 / 自报战绩 / 图表 / 精确到个位」当有效性证据 → 转 system-overclaim-review 绩效口径审计 / 零统计核查。
- 用户索要 2026 年 A 股 / 可转债当下事实 → 标注时效「2009 年成书 / 2007–2014 案例 / 0 统计验证 / 不可证伪」。
