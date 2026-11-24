# candidates/counter-examples.md · 010《股市无敌》反例类候选

> 阶段 1 并行提取产物。每条标注 `layer` 与 `applicability`。
> 反例用于下游 critical_only 审查卡（overclaim-review / institution-boundary-audit）与 source-router 史料路由。

---

### ce01 「股市致胜的法宝 / 方法对我而言都取得了成功」
- layer: idea / applicability: transferable
- 内容：「这本书里的方法对我而言都取得了成功，我想也应该能成为诸位股市致胜的法宝」（OCR 页 9）——过度断言，无成功率/失败率/成本统计。
- 来源：OCR 页 9（行 207–208）。
- 双轴判定：作 overclaim-review 核心证据；同时 `rejected/ce01-success-claim.md` 保留不失联。

### ce02 「能量盒是帮助你赚钱的最快、最轻松的途径」
- layer: idea / applicability: stock-only
- 内容：「这些能量盒是帮助你赚钱的最快、最轻松的途径」（OCR 页 133）——营销式过度断言，`unverifiable`。
- 来源：OCR 页 133（行 4645–4646）。
- 双轴判定：作 overclaim-review 核心证据；同时 `rejected/ce02-fastest-way.md` 保留不失联。

### ce03 参数寻优以单一股票历史进行、无样本外 → 曲线拟合
- layer: stock-tech / applicability: stock-only
- 内容：EOM 测试 1–125、VAMA 测试 4–100，均「取决于各个特定股票的图形」、以过去 4 年资料寻优；作者自承「最有利的水平也随着股票的不同而变化」（OCR 页 64）——无样本外/无失败率，典型数据窥探。
- 来源：OCR 页 43–46、60–64。
- 双轴判定：作 overclaim-review 证据；同时 `rejected/ce03-curve-fit.md` 保留不失联。

### ce04 寻优明确「委托佣金予以忽略」、无滑点/成本
- layer: stock-tech / applicability: stock-only
- 内容：「假定每次交易额为 1000 美元，而不考虑交易之前的盈亏情况，委托的佣金也予以忽略」「每个交叉都进行交易，而不去判断它的正确性」（OCR 页 60）；低 VAMA 水平交易次数 218 次、手续费「令人目瞪口呆」（OCR 页 44、63）却未计入寻优业绩。
- 来源：OCR 页 44、60、63。
- 双轴判定：作 overclaim-review 绩效口径审计证据。

### ce05 自报战绩无对账/无样本区间
- layer: idea / applicability: transferable
- 内容：4467.62 美元（4 年 1000 美元）、250 美元增值、6.47 美元损失等〔OCR识别产物，参数/数字需回查原书核对〕均为自报寻优数字，无对账单、无样本外、无可复核算式。
- 来源：OCR 页 43、62。
- 双轴判定：作 overclaim-review 证据；全部标 `unverifiable`。

### ce06 证券经纪人 / 工具发明者立场
- layer: idea / applicability: transferable
- 内容：「我过去三十余年发明的每一个技术分析工具都为我或我的客户做出了更好的决策」（OCR 页 4）；收入与工具/客户业绩相关，存在把自身工具箱当普适方法的倾向。
- 来源：OCR 页 4。
- 双轴判定：作 overclaim-review 立场盲点证据。

### ce07 作者自承 AI 不能精确定位反转、不能综合考虑所有因素
- layer: idea / applicability: transferable
- 内容：「阿姆斯指数并不一定能够精确地显示出在哪儿会发生反转，也不能作为一个综合考虑了股市所有影响因素的指标而使用」（OCR 页 122）；又自承 1987/海湾战争信号「太晚」（OCR 页 88）。
- 来源：OCR 页 88、122。
- 双轴判定：作 overclaim-review「自承局限」证据；削弱精确择时宣称。

### ce08 「我们研究的并非交易系统，而是交易原则」——不可证伪免疫化
- layer: idea / applicability: transferable
- 内容：「我们在这里所研究的并非交易系统，而是交易原则……这种简单的解决办法并不相容于任何像股票或商品市场这样复杂的对象……判断和抉择是交易者的责任」（OCR 页 194）。
- 来源：OCR 页 194（行 6258–6265）。
- 双轴判定：作 overclaim-review 核心证据——诚实但使体系无法整体证伪（任何失败都可归为「未组合判断」）。

### ce09 「没有两幅图完全相同」与「规律大同小异」并存
- layer: idea / applicability: transferable
- 内容：「我从未见过完全相像的两幅股票行情图」（OCR 页 193）与「情绪化反应却是重复的……形态大同小异」（OCR 页 193–194）并存；任何预测失败都可解释为「这次图形不同」。
- 来源：OCR 页 193–194。
- 双轴判定：作 overclaim-review 不可证伪结构证据。

### ce10 卖空 / 股指期货 / 日内多次进出（制度层）
- layer: institution / applicability: not_applicable
- 内容：第十四章卖空什么/何时卖空/如何卖空、第十六章股票市场期货（S&P）杠杆「双刃剑」、「一天之内反复进出市场数次」（OCR 页 168–192）。
- 来源：OCR 页 168–192。
- 双轴判定：`not_applicable`，禁止生成任何做空/期货/股指期货/T+0 高频具体交易指令；作 institution-boundary-audit 审查素材。

### ce11 卖空委托规则 / 融券 / 保证金账户
- layer: institution / applicability: not_applicable
- 内容：「不允许交易者在比上次交易更低的价位上卖空股票。这就是说，你只能在股价上涨时卖空」；卖空须在保证金账户内进行、涉及融券（OCR 页 168、176）。
- 来源：OCR 页 168、176、5578–5593、5797–5809。
- 双轴判定：`not_applicable`，仅史料挂 source-router；不生成卖空指令。

### ce12 期货合约成交量累计 / 商品交易限制
- layer: institution / applicability: not_applicable
- 内容：「期货合约有时间限制……处理这种情况最好的方法是仅将已交易合约的交易价格绘图，但成交量数字采用所有合约的累计值」；「商品交易也存在交易限制……交割停止因而扭曲价格和交易量」（OCR 页 184–186）。
- 来源：OCR 页 184–186、6009–6039。
- 双轴判定：`not_applicable`，仅史料挂 source-router。

### ce13 回补空头仓 / 恐惧综合症
- layer: institution / applicability: not_applicable
- 内容：第十五章「当你正确时回补空头仓」「当你错误时回补空头仓」「恐惧综合症」（被坏消息带来的抛售狂潮误导、1970–1972 做空者 1973 崩盘前缴械）（OCR 页 177–183）。
- 来源：OCR 页 177–183。
- 双轴判定：回补操作 `not_applicable` 仅史料；「恐惧综合症」思想层（不被坏消息/恐惧驱使）可迁移为认知自检。

### ce14 可转债全文 0 命中
- layer: idea / applicability: transferable
- 内容：对 `source.txt` 全文检索：`可转债 / 转股溢价率 / 强赎 / 下修 / 回售` **0 命中**（2026-11-23 实测）；本书为美国股票原生语境、未涉及可转债任何机制。
- 来源：全文检索（2026-11-23）。
- 双轴判定：作 institution-boundary-audit「股票判据不可平移可转债」硬证据。

### ce15 1995 年成书语境 / 1915–1995 旧生态案例
- layer: idea / applicability: transferable
- 内容：「从 1982 年直到写此书之时（1995 年末）」（OCR 页 88）；案例与工具语境为 1915–1995 美国股市、DialData 30 美元/月、Metastock、莲花软件、CD-ROM（OCR 页 143–144、194）。
- 来源：OCR 页 88、143–144、194。
- 双轴判定：作 overclaim-review 时代局限注脚；不得当作 2026 年 A 股/可转债当下事实。

### ce16 软件 / 数据源采购信息（非交易方法）
- layer: institution / applicability: not_applicable
- 内容：DialData 平台每月 30 美元、莲花财务计划软件包、元股票视窗软件、自建 1969 年起数据库、CD-ROM 历史资料商（OCR 页 39、143–144、194）〔OCR识别产物，参数/数字需回查原书核对〕。
- 来源：OCR 页 39、143–144、194。
- 双轴判定：工具采购信息、非交易方法 → 仅史料挂 source-router、不建卡。
