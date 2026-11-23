# candidates/counter-examples.md · 101《即将出现的交易机会》反例 / 审查类候选

> 阶段 1 并行提取产物。每条标 `layer` + `applicability`。这些是「看起来像可执行判据、实则踩中边界 / 不可证伪 / 制度冲突」的失败模式，写入 `verified.yaml` 的 `out_of_scope` / `stop_conditions` 与每张卡 B 段。
> 引用「全文第 N 页」；参数原封不动照抄。**方法论评估，不构成投资建议**。

---

### ce01 全书 0 回测 / 0 统计验证（关键批判点）
- layer: idea / applicability: transferable（审查证据）
- 内容：逐词实测（2026-11-22）：回测 0 / 样本 0 / 胜率 0 / 失败率 0 / 净值 0 / 显著性 0 / 对账 0；「统计」仅 4 处且均非统计验证。
- 双轴判定：作为「不得把案例池 / 图表当有效性证据」的审查结论，挂 `overclaim-falsifiability-review`。→ promoted（critical_only）

### ce02 作者自承「我没有对这样的拉升做过统计研究」
- layer: idea / applicability: transferable（审查证据）
- 内容：「虽然我没有对这样的拉升做过统计研究，但是经验告诉我」（全文第 74 页附近，行 1533）。
- 双轴判定：作者亲口承认无统计、以经验代替 → 审查锚点。→ `overclaim-falsifiability-review`

### ce03「统计数据表明…」无出处 / 无样本
- layer: idea / applicability: transferable（审查证据）
- 内容：「统计数据表明，探底回升和冲高回落不像双顶和双底那样普遍」（全文第 105 页附近，行 2082）——无出处、无样本量、无区间。
- 双轴判定：统计话术无支撑，`unverifiable`；不得当事前频率事实。→ `overclaim-falsifiability-review`

### ce04 事后图表叙述 / 无对账 / 无样本 / 无区间
- layer: idea / applicability: transferable（审查证据）
- 内容：全书案例均为作者第一人称逐笔逐分钟复盘已走完行情（1931–2012），无可复核对账单、无样本量、无时间区间汇总、无事前预测记录。
- 双轴判定：案例池不得当有效性统计证据（CLAUDE.md 4.4）。→ `overclaim-falsifiability-review`

### ce05 精确目标价 / 精确性承诺（点数图·砖形图价格映射）
- layer: institution / applicability: not_applicable
- 内容：「它们具有难以置信的精确度」（行 4094）、「9 乘以 0.2，再加上低点 39.8，得到目标值为 41.60」（全文第 205 页）、「1455.25 这条线的计数所映射的下跌目标为 1436.5」（全文第 207 页）〔直抽文本，需回查原书核对〕。
- 双轴判定：**预测目标价 + 精确性承诺 `not_applicable`，禁止生成交易依据**；与库内既有 `claims/威科夫机会·点数图价格映射可否作为交易依据` **并列登记、不裁决**。→ `overclaim-falsifiability-review` + `source-router`

### ce06 「可以凭交易探底回升和冲高回落而生」收益暗示
- layer: idea / applicability: transferable（审查证据）
- 内容：「开篇我说到，交易者可以凭交易探底回升和冲高回落而生」（行 2082）及「参与即将发生的事情而获得」等措辞。
- 双轴判定：收益暗示 / 过度断言，不当获利承诺。→ `overclaim-falsifiability-review`

### ce07 主观不可复现（「盘口分析不能变为一套具体的指令…像跳舞…乐感」）
- layer: idea / applicability: transferable（审查证据）
- 内容：「威尔科夫知道盘口分析不能变为一套具体的指令。它像跳舞。你可以学会基本的舞步，但是为了跳舞，你必须有乐感」「开发一种直觉判断力」「训练有素的判断力」（全文第 150 页，行 3071–3075）。
- 双轴判定：任何结果都可被追认为「经验不足 / 没读出力量变化」→ **部分不可证伪**；同时是「不得据此实盘」的直接依据。→ `overclaim-falsifiability-review` + `tape-reading-discipline`

### ce08「这不是一条铁律，最好将它视为一种指导原则」免疫化
- layer: idea / applicability: transferable（审查证据）
- 内容：「不幸的是，和大多数盘口分析观察一样，这不是一条铁律。最好将它视为一种指导原则」（全文第 155 页，行 3181）；另有「变亮/变黑生活的每一面这种二元性，也存在于对市场的理解」（行 3184）。
- 双轴判定：作者主动为判据加免疫条款 → 判据不可事前严格证伪；审查锚点。→ `overclaim-falsifiability-review`

### ce09 权威 / 秘传感色彩（「它有效」「不为人知的交易秘密」）
- layer: idea / applicability: transferable（审查证据）
- 内容：「当我第一次听说威尔科夫方法时，它还只在私下被提起。没有人希望让太多的人掌握不为人知的交易秘密…原因很简单：它有效」（全文第 213 页，行 4409–4411）。
- 双轴判定：以「它有效」自证、无统计；权威立场盲点。→ `overclaim-falsifiability-review`

### ce10 制度前提冲突（做空 / 期货 / 外汇 / 债券 / 商品 / 日内 T+0 / 保证金 / 双向）
- layer: institution / applicability: not_applicable
- 内容：实测 做空 24 / 空头 25 / 期货 26 / 日内 33 / 债券 49 / 外汇 6 / 双向 2 / 保证金 1；「盘口交易者将会做空，并且将止损设在 10200 之上」（全文第 157 页）。
- 双轴判定：**全部 `not_applicable`，禁止生成任何具体交易指令**，仅史料。→ `institution-boundary-audit` + `source-router`

### ce11 可转债 0 命中 / 股票判据不平移可转债
- layer: institution / applicability: not_applicable
- 内容：实测 可转债 0 / 转股溢价率 0 / 强赎 0 / 下修 0 / 回售 0 / A股 0 / 涨跌停 0 / 集合竞价 0 / 期权 0 / 杠杆 0 / 套利 0 / T+0 0。
- 双轴判定：硬证据「本书无任何可转债机制」；可转债 T+0 / ±20%-30% 临停 / 强赎下修回售 / 溢价率 / 存续期，与 A 股 T+1 结构不同 → **任何股票 / 期货 / 美股判据不得平移到可转债**。→ `institution-boundary-audit`

### ce12 时代局限 + 众筹译本数字存疑
- layer: institution / applicability: not_applicable
- 内容：2013 年前言 / 1931–2012 案例 / TradeStation·MetaStock / 美股期货日内逐笔；译者注自承原文印刷错误（全文第 205 页「原文是 18…应是 80 分钟」、第 212 页「原文就是 286…应是 285」、第 143 页「原文很长，不在此引用」）。
- 双轴判定：不得当作 2026 年 A 股 / 可转债当下事实；精确数字一律回查。→ `institution-boundary-audit`

### ce13 与库内既有威科夫体系页的冲突（只增不改、并列不裁决）
- layer: idea / applicability: transferable（审查证据）
- 内容：本书作者「反积累/派发模型化」「不赞成突破买入」「点数映射难以置信精确度」，与库内既有 `claims/威科夫机会·积累派发模型本源之争` / `突破买入之争` / `点数图价格映射可否作为交易依据` 及 `concepts/威科夫体系·吸筹派发判据`、`concepts/威科夫A股实战·报价带判据与制度适配` 可能结论打架。
- 双轴判定：**只增不改、并列登记、不裁决、不复制内容、不修改其页**；最终取舍由用户拍板。→ `overclaim-falsifiability-review` + `source-router`

### ce14 转述他人测试被作者自注「不建议像这样交易」（2NR/3NR/NR4）
- layer: idea / applicability: transferable（审查证据）
- 内容：「尽管这些测试是在未经加工的系统下进行，但是不建议像这样交易它们。所有研究的目的是判断市场的性质」（全文第 71 页附近，行 1474）；ID/NR4「可以看到令人满意的测试结果」但样本/方法未给出。
- 双轴判定：**非本书实盘/回测统计、`unverifiable`；不得当事前信号或胜率依据**。→ `overclaim-falsifiability-review` + `absorption-sot-shortening`（素材）

### ce15 具体买卖点位 / 止损位 / 金字塔加码（落点越界）
- layer: institution / applicability: not_applicable
- 内容：书中大量「将保护性止损设在 11607 位置」「在 83-3/8 的建仓应该被清盘」「只要上升加速，我们就将最初的买入止损提高到 84-3/4」（全文第 143、148 页）〔直抽文本，需回查原书核对〕。
- 双轴判定：**全部 `not_applicable`，禁止生成任何具体交易指令 / 买卖点 / 止损位 / 仓位**；原封不动照抄仅作史料。→ `institution-boundary-audit` + `source-router`
