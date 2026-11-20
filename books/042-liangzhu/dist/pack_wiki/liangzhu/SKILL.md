---
name: liangzhu
description: |
  《量柱擒涨停》（黑马王子）系列的来源路由入口。以下场景直接问它：
  看到某根量柱要定性（高量/低量/倍量/缩量）、判断黄金柱买点是否成立、
  找底部与涨停前兆（百日低量/凹底/长腿踩线/谷底线）、识别骗线与洗盘（假阳真阴/现场直憨/黄金劫）、
  执行无条件离场（双阴出货）、画各种量线（精准线/平衡线/斜衡线/通道线/黄金线等）、
  做测幅与目标位估算，以及用跨体系视角给判据加边界（道氏/海龟/祖鲁/李杰）。
  更高频的两条独立意图已晋级为独立 Skill，可直接调用。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0 (wiki-pack variant)
  cangjie.variant: router
  cangjie.bundle-id: bundle.042-liangzhu-wiki
  cangjie.capability-count: 37
  cangjie.entrypoint-count: 3
---
# 量柱擒涨停 — 来源路由入口（wiki 包装 pack）

## 触发与不触发

**适用**：与「量柱/量线」能力域相关的咨询与任务（见下方路由表的意图列）。

**不适用**：
- 具体个股、板块、转债的买卖推荐与点位预测
- 基本面财报建模、宏观政策解读（祖鲁/李杰/四把尺仅作选股过滤的 context，不产出买卖点）
- 期货双向、做空、期权、保证金、T+0 高频回转策略——一律 `not_applicable`（用户铁律）
- 保证收益、确定盈利、以及任何消除亏损的承诺
- 把股票量柱判据平移到可转债（T+0、±20% 无板、强赎/下修/回售、溢价率、存续期差异）——本包**未平移可转债**

## 核心原则（常驻速览）

1. 量柱体系全部推理起点是「三先规律」：卖在买先、价在量先、庄在散先。
2. 量柱看「柱」，量线看「线」；线能反证点，这是量柱做不到的（姊妹篇关系）。
3. 唯一可画在图上、可机械复核的买点是**黄金柱**：基柱合王牌柱三原则 + 后三日收盘均值 > 基柱实顶 + 后三日价升量缩。
4. 七种量线本质都是「平衡线」；平衡线天然，切切不可人为规定。
5. 所有胜率、涨幅、案例均为**作者自述**，无第三方复核 → `unverifiable`；首版 2009，时效性按 CLAUDE.md 4.6 `待复核`。
6. 本库立场：只登记不自裁决；与缠论/道氏/海龟等体系冲突时并列来源与适用范围，由用户拍板。
7. **方法论评估，不构成投资建议。**

## 能力路由（先读本表，按意图加载 1 张能力卡）

### 一、理论基石与量柱形态
| 用户意图 | 先读 | 备注 |
|---|---|---|
| 量柱三先规律怎么理解；涨停后量柱缩小说明什么；卖在买先/价在量先/庄在散先 | references/capabilities/liangzhu-sanxian.md | 已晋级独立 Skill `liangzhu-sanxian`（优先直接使用） |
| 这根是什么量柱；高/低/平/倍/梯/缩量柱怎么定性 | references/capabilities/liangzhu-liu-yuansu.md | — |

### 二、买点与牛股判据
| 用户意图 | 先读 | 备注 |
|---|---|---|
| 黄金柱怎么判断；可机械复核的买点；基柱后三日价升量缩 | references/capabilities/huangjinzhu.md | 已晋级独立 Skill `huangjinzhu`（优先直接使用） |
| 王牌柱三级怎么分；将军柱与黄金柱区别；基柱够不够格 | references/capabilities/wangpai-zhusanj.md | — |
| 倍量伸缩是什么意思；涨停大概在第几天 | references/capabilities/beiliang-shensuo.md | — |
| 凹底淘金怎么用；凹口与凹底区别 | references/capabilities/aodi-taojin.md | `draft` 状态如实标注 |
| 一剑封喉战法；怎么解决入场时机问题 | references/capabilities/yijian-fenghou.md | — |
| 涨停基因是什么；这票会不会涨停 | references/capabilities/zhangting-jijin.md | wiki 称可用于转债，本包按铁律不平移 |
| 黄金梯怎么画；以二测四 | references/capabilities/huangjinti.md | — |
| 黄金线是什么；跌破黄金线怎么办 | references/capabilities/huangjin-xian.md | — |
| 黄金十字架怎么找；顶底重合确认 | references/capabilities/huangjin-shizijia.md | — |

### 三、底部与涨停前兆
| 用户意图 | 先读 | 备注 |
|---|---|---|
| 百日低量/百日低量群；地量见底吗 | references/capabilities/bairi-di-liang.md | — |
| 长腿踩线是什么；长阴踩线后怎么走 | references/capabilities/changtui-caixian.md | — |
| 谷底线怎么画；谷底线捉涨停 | references/capabilities/gudi-xian.md | — |

### 四、骗线、洗盘与离场
| 用户意图 | 先读 | 备注 |
|---|---|---|
| 假阳真阴怎么看；这根阳线是不是诱多 | references/capabilities/jiayang-zhenyin.md | — |
| 现场直憨/现场直憋是什么；假突破还是真突破 | references/capabilities/xianchang-zhihan.md | OCR 错字待校对，不静默改原文 |
| 黄金劫是什么；凹口淘金十拿九稳吗；洗盘识别 | references/capabilities/huangjin-jie.md | "十拿九稳" unverifiable |
| 双阴出货是什么；两根阴线要不要卖 | references/capabilities/shuangyin-chuhuo.md | 无条件离场，与黄金劫「识别例外」并存 |

### 五、量线体系
| 用户意图 | 先读 | 备注 |
|---|---|---|
| 精准线怎么画；低点重合说明什么 | references/capabilities/jingzhun-xian.md | 判据最硬的一条线 |
| 平衡线怎么画；过线看涨触线看跌 | references/capabilities/pingheng-xian.md | — |
| 峰顶线与平衡线总纲；七种量线都是平衡线 | references/capabilities/fengding-pingheng-zonggang.md | — |
| 斜衡线怎么画；一剑三缩；下行斜衡线 | references/capabilities/xieheng-xian.md | 上行斜衡线只作预警；双向/做空用法 not_applicable |
| 高级斜衡线/一剑封喉线；量价双条件 | references/capabilities/xieheng-tongdao.md | OCR 不完整如实标注 |
| 通道线怎么画；越轨后怎么办 | references/capabilities/tongdao-xian.md | "必回通道"无失效条件→须自设失效 |
| 太极线是什么；跌破太极线怎么办 | references/capabilities/taiji-xian.md | — |
| 灯塔线怎么用；四区四决 | references/capabilities/dengta-xian.md | — |
| 峰谷线是什么；只攻不守的线 | references/capabilities/fenggu-xian.md | — |
| 黄金道怎么用；三维通道 | references/capabilities/huangjin-dao.md | `draft`，只作观察窗口 |
| 真底真顶怎么定义；量线七元素 | references/capabilities/zhen-di-zhen-ding.md | — |
| 量线系统是什么；量线和量柱区别 | references/capabilities/liangxian-xitong.md | — |
| 量线七元素有哪些 | references/capabilities/liangxian-qi-yuansu.md | 导航页，正文在 zhen-di-zhen-ding |

### 六、跨体系上下文（非量柱判据，不产出买卖点）
| 用户意图 | 先读 | 备注 |
|---|---|---|
| 四把尺/六道门槛；能力圈 | references/capabilities/siba-chi-liudao.md | 选股过滤 context-only |
| 唐奇安通道；海龟突破系统 | references/capabilities/donchian-channel.md | 做空/期货部分 not_applicable |
| 道氏三种运动；主要趋势 | references/capabilities/dow-three-movements.md | 趋势层级 context-only |
| 道氏理论准确率；技术分析边界 | references/capabilities/dow-limits.md | 边界/批判视角 |
| 祖鲁法则 PEG；三道筛选 | references/capabilities/zulu-peg.md | 英国制度专属 not_applicable；不推荐个股 |
| 李杰散户修养；对象时机力度；凯利公式 | references/capabilities/lijie-sanhu.md | `draft`；认知层 context-only |

**非能力类查询**：
- 体系概览/结构 → references/overview.md
- 术语解释 → references/glossary.md
- 决策规则速查 → references/cheatsheet.md
- 完整意图与关键词索引 → references/capability-index.md

## 加载规则

- 每次任务先读本文件，再按路由表加载 **1** 张能力卡；任务明确跨域时最多加载 2 张。
- 概览/术类问题不加载能力卡，用「核心原则」与 overview.md / glossary.md 回答。
- 路由表与 capability-index.md 都无法命中的意图，明确告知超出本书范围，不要硬套。

## 边界与判停

- 用户索要确定的涨跌判断、具体买卖点位或个股推荐 → 明确告知超出范围。
- 用户要求期货/做空/期权/保证金/T+0 高频具体操作 → 明确 `not_applicable`，不生成任何交易指令。
- 用户要求把股票量柱判据平移到可转债 → 告知本包**未平移可转债**，仅可作方法论对照，不直接照搬。
- 用户引用胜率/涨幅/「必胜」「十拿九稳」当证据 → 标 `unverifiable`，要求样本外自行复核。
- 跨体系结论与量柱冲突时（缠论/道氏/海龟等）→ 并列来源与适用范围，不裁决，交用户拍板。
- 全部输出附：「方法论评估，不构成投资建议。」
