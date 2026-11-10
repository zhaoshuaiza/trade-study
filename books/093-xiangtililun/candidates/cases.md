# 阶段 1 · case 候选 —《股价波动原理与箱体理论》（093）

> extractor: case-extractor（全量扫描 274 页 / 9,722 行 / 39 chunks）· 不做筛选，交阶段 1.5 三重验证
> 引用页码一律「OCR 第N页」；参数原封不动照抄原文并标注「2014 第二版 / 案例 2005–2011 / 台股＋A 股旧生态 / 未验证」
> ⚠️ **案例性质口径（用户点名批判点 2）**：约 100+ 幅图例**绝大多数是「已发生行情的回看印证 / 事后成功图例」**，作者本人在结语点名「事后看图说故事人人会」；但**并非全部**——存在**少量带日期事前记录**（英群 2005 贴文、2005-10 转折预判）与**显式亏损样本**（哈兹两笔、散手两次止损、失败形态）。本文件对后者**单独标注、不抹平、不夸大**；所有案例统一标注「非统计验证、含后视镜偏误」。全部产物不构成投资建议。

```yaml
- id: c01
  title: 22 个箱型「实际运用范例」（美尔雅／兰花科创／上证指数／永大／国扬／泰山等）
  type: case
  source_chapter: 第三章 实际运用范例（OCR 第183–211页）
  source_quote: |
    "实际运用范例……美尔雅……兰花科创……上证指数……永大……国扬……泰山……"
  summary: |
    全书 22 个「实际运用范例」，逐个演示「取箱 → 标 A/B/C 信号 → 带量突破 → 堆箱算目标 → 随后涨到目标」。
    ★ 标注点全部落在**已发生行情**上，是「信号出现 → 随后涨了」的回看印证；无买入成本、无若不买对照、
    无失败率、无基准。**典型事后成功图例，非统计验证**（用户点名批判点 2 的主样本）。
  tags: [post-hoc-example, hindsight-bias, 22-examples, non-statistical, old-ecosystem]

- id: c02
  title: 永大例「从小箱变大箱」连续重新取箱
  type: case
  source_chapter: 第三章 实际运用范例（OCR 第199–204页）
  source_quote: |
    "从小箱变成大箱……重新取箱……日线／周线／月线切换……"
  summary: |
    同一段永大行情先后取出不同箱体、日／周／月／季线切换、箱幅「从小箱变大箱」重新取箱。
    ★ 这是「箱体边界由人选、可事后调整」的**图例级证据**（八种取箱法＋多周期切换＋重新取箱）。
    不是有效性验证，而是研究者自由度样本。
  tags: [box-boundary, re-boxing, multi-timeframe, degrees-of-freedom, critical]

- id: c03
  title: 宏碁 N 形法则测量（71.5＋66−55.5＝82 元）
  type: case
  source_chapter: 第三章 N 形法则（OCR 第167–168页）
  source_quote: |
    "目标 = H + L − L0 = 71.5 + 66 − 55.5 = 82 元。"
  summary: |
    以宏碁历史价位演示 N 形测幅得到 82 元目标。数值原样记录。
    ★ 公式可形式化，但属**事后测量图例**：目标由已发生的高低点推出，且作者自留「目标并非一定要满足」
    「测量仅为预估参考」。不作目标价、不作买卖触发。
  tags: [n-shape, post-hoc-measurement, target-not-binding, record-only, old-ecosystem]

- id: c04
  title: 维科精华跳箱等幅堆箱（6.99−6.2＝0.79 → 7.78 → 8.57 元）
  type: case
  source_chapter: 第三章 跳箱（OCR 第169–170页）
  source_quote: |
    "跳箱……窄幅箱突破后直接等幅堆箱……6.99 − 6.2 = 0.79 → 7.78 → 8.57 元。"
  summary: |
    演示窄幅箱突破后按箱幅等幅上推目标。数值原样记录。
    ★ 事后测量图例；且「两种计算方法可以交互使用，以达到最佳的推演效果」＝测量法可切换，
    是「目标测算事后调整」的证据。不作目标价。
  tags: [box-stacking, jump-box, open-hypothesis-space, record-only, old-ecosystem]

- id: c05
  title: ★ 英群案例 2005-12-18 / 2005-12-30 带日期事前贴文（少量事前记录）
  type: case
  source_chapter: 第一章 关卡（OCR 第42–44页）
  source_quote: |
    "引用笔者网站 2005-12-18、2005-12-30 的讨论区发言……"
  summary: |
    作者引用自己网站**带日期的事前发言**佐证关卡研判，而非纯事后图例。
    ★★ **须单独标注、不抹平**：这是全书少数「事前记录」之一，比 090「200+ 图例零事前记录」更诚实；
    但仅 1–2 例、无样本量、无基准、未汇总成失败率，仍不构成统计验证。与 090 **并列保留、禁止裁决**。
  tags: [dated-ex-ante-record,少数事前记录, hindsight-exception, parallel-with-090, do-not-flatten]

- id: c06
  title: ★ 2005 年 10 月转折预判（表4-2 统计截止 2005-09-30，先于事件）
  type: case
  source_chapter: 第四章 转折时间统计（OCR 第214–216页）
  source_quote: |
    "表4-2 统计到 2005-09-30……2005-10-21 / 2005-10-30 网站／研讨会发言记录……"
  summary: |
    表4-2 的月份频次统计截止 2005-09-30，**早于**作者 2005 年 10 月对台股中长线转折的预判，
    并附 2005-10-21／2005-10-30 发言记录——具**样本外使用**性质。
    ★★ **须单独标注、不抹平**：这是全书最「硬」的一处证据；但对象是「转折月份」不是箱型突破绩效，
    作者自承「样本数不足，容易造成研判上的误差」，无显著性检验。与 090 **并列保留、禁止裁决**。
  tags: [out-of-sample, turning-time-prediction, dated-ex-ante-record, parallel-with-090, do-not-flatten]

- id: c07
  title: ★ 哈兹法则综合运用范例逐笔盈亏（含两笔显式亏损、未扣成本）
  type: case
  source_chapter: 第四章 综合运用范例（OCR 第262–265页）
  source_quote: |
    "总计损失 34.3 − 34.1 = 0.2 元。"
    "这次操作导致亏损 33.1 − 31.7 = 1.4 元。"
    "这一次操作所得的利润不计算手续费等交易成本 = 33.15 − 29.7 = 3.45 元。"
    "投资者不能以本例获利增加，而轻率做出降低买卖的参考比例数据。"
  summary: |
    逐笔列出买价／卖价／获利率，**明确写出两笔亏损**（0.2 元、1.4 元），并明说「不计算手续费等交易成本」，
    且警告勿据单例调参。
    ★★ **须单独标注、不抹平**：这是全书唯一「显式亏损 + 未扣成本自承」的绩效样本，比 090「零失败复盘」
    诚实；但无净收益汇总、无对照基准、无样本量、无失败率汇总、成本未补回，**仍不构成策略绩效验证**。
    与 090 **并列保留、禁止裁决**。
  tags: [explicit-loss, cost-excluded, hutch, honesty-vs-validation, parallel-with-090, do-not-flatten]

- id: c08
  title: ★ 散手操作「两次止损」（股指期货 5 分钟，用户禁做期货）
  type: case
  source_chapter: 第二章 散手操作格局（OCR 第106–113页）
  source_quote: |
    "两次止损的交易……投资者可以利用这种技术现象进行股指期货的操作……以股指期货的高杠杆特性。"
  summary: |
    5 分钟 K 线台湾加权股指期货散手操作，记录「两次止损」。
    ★ 唯一带「止损次数」的记录，但属**股指期货高杠杆**语境（用户不能做期货），且无成本／基准／样本量。
    **仅作越界宣称反例保留，不得输出任何期货／高杠杆／T+0 高频动作**。
  tags: [futures-excluded, stop-loss-record, high-leverage, out-of-bound-example, no-trading-advice]

- id: c09
  title: ★ 失败形态样本（假底信号／虚攻诱多／第三个箱子下跌失败／研判错误错买）
  type: case
  source_chapter: 第一至三章（OCR 第130、134、190、201页）
  source_quote: |
    "假底信号……虚攻／诱多走势……第三个箱子的下跌失败……底部无效……研判错误产生错买……"
  summary: |
    书中确实存在若干「失败形态」描述，并非「全部成功图例」。
    ★★ **须单独标注、不抹平**：这是用户点名批判点 2 的**反例**，使 093 不能与 090「200+ 图例零失败」
    等量齐观；但这些失败**没有被汇总成失败率**，且多被「该涨不涨反为空」「改采逆向思考」「经验／策略弥补」
    吸收，没有一例「按箱型突破规则买入后亏损」的完整、带成本、带基准复盘。与 090 **并列保留、禁止裁决**。
  tags: [failure-patterns, not-all-success, absorbed-by-narrative, parallel-with-090, do-not-flatten]

- id: c10
  title: 台指期货 5 分钟散手操作格局（用户禁做期货 · 越界反例）
  type: case
  source_chapter: 第二章 散手操作格局（OCR 第106–113页）/ 第三章（OCR 第162页）
  source_quote: |
    "开高／开低四种散手……追空点、做空止损……目前的金融商品还有指数期货与选择权交易，这些商品的杠杆倍数高。"
  summary: |
    整节讲台湾加权股指期货 5 分钟 K 线开高／开低四种散手、追空点、做空止损，并建议「于股票箱内短线来回操作」。
    ★ **用户不能做期货、不能做空**：本例仅作「作者把股票箱型判据越界平移到期货／选择权／高杠杆」的
    反例保留，**不得输出任何期货／选择权／保证金／双向／T+0 高频动作**。
  tags: [futures-excluded, short-excluded, options-excluded, high-leverage, out-of-bound-example]

- id: c11
  title: 封涨停／涨停买不到（旧生态制度前提样本）
  type: case
  source_chapter: 第一章（OCR 第43页）/ 第二章（OCR 第153页）
  source_quote: |
    "以非常强劲的封涨停表示……"
    "前一根因为涨停，实际上不容易买到股票。"
  summary: |
    明确以 **10% 涨跌停 + 股票 T+1** 为前提（「涨停买不到」）。
    ★ 旧生态制度前提样本：下游引用须标注「2014 年第二版 / 案例 2005–2011 / 10% 涨跌停 / T+1 / 旧生态」，
    不得当作 2026 年 A 股／可转债当下事实；可转债无 10% 涨跌停（仅 20%／30% 临停），「封涨停」无对应物。
  tags: [price-limit, t-plus-1, old-ecosystem, cb-incompatible, time-boundary]

- id: c12
  title: Darvas 源流叙事（3000 美元→200 多万美元、《时代》杂志）
  type: case
  source_chapter: 第三章 箱型理论源流（OCR 第158页）
  source_quote: |
    "尼古拉斯·达拉斯（Nicolas Darvas）以 3000 美元起家赚进 200 多万美元……《时代》杂志报道……
    《我如何在股票市场赚进 200 万美元》。"
  summary: |
    以 Darvas 传奇为箱型理论背书：支撑压力互换、带量突破箱顶、设止损。
    ★ 属**权威／传奇叙事**而非统计验证；单例幸存者故事不能替代胜率／失败率。批判性保留，不作有效性背书。
  tags: [darvas-origin, authority-narrative, survivorship, non-statistical, critical]

- id: c13
  title: ⚠️ 2 页 OCR 失败（OCR 第213页、第271页）· 如实标注、不编造
  type: case
  source_chapter: 第三章末（行 7386）/ 第四章末（行 9663）
  source_quote: |
    "[OCR失败]"
  summary: |
    OCR 第213页（source.txt 行 7386）与 OCR 第271页（行 9663）仅 `[OCR失败]`，内容缺失。
    ★ 从目录与前后文判断应属章末重点整理尾段／图页或空白，但**本候选不臆测其文字、不补写、不编造**；
    下游任何引用涉及这两页时须显式标注「OCR 失败、内容缺失」。
  tags: [ocr-failure, do-not-fabricate, honesty, source-limitation]
```
