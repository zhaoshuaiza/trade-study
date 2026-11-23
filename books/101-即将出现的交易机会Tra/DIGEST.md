# DIGEST · 101《即将出现的交易机会（Trades About to Happen）》

> 仓颉阶段 5 交付摘要。定位：本文件是给「下游 skill 使用者 / 主代理 / 后续续跑者」的**方法论导航 + 风险预警 + 边界契约**。它不替代 `book/overview.md`（整书理解）与 9 张能力卡（`.cangjie/capabilities/cards/`），而是把「书骨架 → 方法论 → 对应 skill 卡 → 双轴处置 → 反例/陷阱 → 作者局限」串成一张可读地图。
>
> ⚠️ **方法论评估，不构成投资建议。** 本书为威科夫（源文本译「威尔科夫」）方法的现代价格/成交量解读教程（大卫·维斯 / 戴维.威尔斯，约 2013 年成书），原生跨市场双向（做空 24 / 空头 25 / 期货 26 / 日内 33 / 债券 49 / 外汇 6 / 双向 2 / 保证金 1）；按用户铁律「主做可转债 + 股票、A 股单边、不做空/期货/期权/保证金/T+0」，本书**制度层全部 `not_applicable` 降级 `status: reference` 挂 `source-router`（不删、保留作史料）**，仅思想层与 A 股股票量价状态识别层晋级，且**绝不落成买卖点**。所有精确数字原封不动照抄原文 + `〔直抽文本，需回查原书核对〕`，引用统一标注「全文第 N 页」。
>
> 处理日期：2026-11-23。源文本 307,853 字节 / 4,482 行 / 215 页，**真文字层直抽、零 OCR**，`=== 第N页 ===` 三等号分页标记 215 个，**0 个 `[OCR失败]` 页**；众筹翻译本，译者注自承原文数字/印刷错误（全文第 205、212、143 页）。

---

## 0. 一句话定位

**101 是一本「威科夫方法的现代量价解读教程 + 画线 + 盘口分析艺术」：以「供给 vs 需求的力量对比」为主线，用价格区间 + 收盘位置 + 成交量三要素读劳而无功、蓄势、走势轻松程度、上冲下冲缩短、Spring/Upthrust 等「突破失败/收回」形态，主张在走势衰竭的价格汇聚区提前识别机会；作者反对把威科夫固化为静态积累/派发模型，主张回到逐笔解读、培养「训练有素的判断力」——但全书 0 回测 / 0 统计验证 / 案例全为事后逐笔复盘，属启发性读物而非可复现交易系统。**

**与 082 / 016 的关键差异**：082 是作者自创「天网系统」+ 自报战绩 + 圣杯过度断言的赢家叙事；016 是经典理论转述 + 形态词典 + 入门纪律；101 是**威科夫逐笔盘口 + effort vs result 力量对比 + 反模型化**的量价教程，批判重心在「0 统计 + 事后图述 + 主观直觉不可复现 + 精确目标价承诺 + 跨市场双向原生 + 可转债 0 命中」。

**对用户的可用部分**：A 股量价三要素 / 画线 / Spring·Upthrust / 蓄势·SOT / 逐根 K 线顺序的**状态识别清单**，盘口认识论与纪律**自检清单**，过度断言 / 制度前提的**审查素材**。**不可用部分**：做空 / 期货 / 债券 / 外汇 / 商品 / 日内 T+0 逐笔 / 保证金 / 双向 / 点数图价格预测目标 / 具体买卖点位止损位 / 金字塔加码全部制度层——原书原生，但用户禁做，一律 `not_applicable`，**禁止生成任何具体交易指令**。

---

## 1. 书骨架与逐章方法论 → skill 卡映射

书为「前言 + 简介 + 十一章 + 结语 / 作者简介 / 译例 / 译注」。主线由「供需力量对比」贯穿：认识论（简介）→ 空间框架（画线，第一~三章）→ 观测单元（K 线三要素，第四章）→ 机会形态（Spring/Upthrust/蓄势，第五~七章）→ 微观验证（盘口/波浪，第八~十章）→ 替代图表（点数图/砖形图，第十一章），由粗到细、由静到动。

| 部分 | 主题 | 核心方法论 | 对应 skill 卡（capability_id） | 双轴处置 |
|---|---|---|---|---|
| 前言 / 简介 | 钓鱼比喻与认识论地基 | 在价格汇聚区 / 走势衰竭处观察；反模型化；七项分析要素 | `cap.101.price-volume-effort-result`、`cap.101.tape-reading-discipline` | 状态识别取向 / 认识论自检可晋级；文学比喻按两库分工排除 |
| 第一章 在何处发现交易机会 | 交易区间 | 水平线框定价格运动、走势衰竭处找机会 | `cap.101.line-drawing-framework` | 状态识别晋级；不落买卖点 |
| 第二章 画线 | 支撑/阻力/趋势线/反向趋势线/通道 | 触点汇聚、线与价格相交处观察力量变化 | `cap.101.line-drawing-framework` | 画线自检晋级；「水平线计数目标价」转 M7/M9 |
| 第三章 画线的故事 | 轴线/冰线/转折点 | 长期图表（大豆油 1931–2003 年线）同一套逻辑 | `cap.101.line-drawing-framework` | 状态识别素材；商品期货语境 `not_applicable`、仅史料 |
| 第四章 理解 K 线图的逻辑 | 三要素 / 劳而无功 / SOT | 区间 + 收盘位置 + 成交量；劳而无功、走势轻松程度、2NR/3NR/NR4（转述 Toby Crabel） | `cap.101.price-volume-effort-result`、`cap.101.absorption-sot-shortening`、`cap.101.bar-logic-sequential` | 状态识别晋级；转述测试 `unverifiable`、不当事前信号；精确数字回查 |
| 第五章 探底回升 Spring | Spring + 二次确认 | 跌破支撑后收回、test、成功/失败、末端洗盘 | `cap.101.spring-upthrust-failure` | 形态识别晋级；做空侧/期货个案 `not_applicable`；与既有 claims 页并列不裁决 |
| 第六章 冲高回落 Upthrust | Upthrust + 趋势优先 | 涨破阻力后回落、趋势是最重要考虑因素、突破买入之争 | `cap.101.spring-upthrust-failure` | 形态识别晋级；突破买入之争并列不裁决 |
| 第七章 蓄势 Absorption | 巨量停留不推进 | 一方供给被另一方消化，与劳而无功同源 | `cap.101.absorption-sot-shortening` | 动量衰竭状态识别晋级；不落买卖点 |
| 第八章 图表研究 | 综合案例 | 真实区间替代成交量、跳动量、累积净涨/净跌量 | `cap.101.bar-logic-sequential`、`cap.101.source-router` | 状态识别素材；逐笔构造 `not_applicable` 仅史料 |
| 第九章 盘口分析（I） | 威尔斯波浪图 / 成交量数字图 | 按波浪非等时累加成交量、1 分钟/3 跳逐笔构造、AT&T 1932 / 债券 1993·2001 | `cap.101.tape-reading-discipline`、`cap.101.source-router` | 认识论（按波浪展开）✅；逐笔构造 / 期货债券 `not_applicable` 仅史料 |
| 第十章 盘口分析（II） | 波浪三要素 / SOT / 艺术论 | 波浪幅度/持续时间/成交量；盘口是艺术/直觉判断力、不能变具体指令 | `cap.101.tape-reading-discipline`、`cap.101.overclaim-falsifiability-review` | 纪律自检晋级；主观不可复现作审查证据 |
| 第十一章 点数图与砖形图 | 水平线计数价格映射 | 点数图/砖形图构造、目标价「难以置信的精确度」、TVIX/标普 2012 | `cap.101.source-router`、`cap.101.overclaim-falsifiability-review` | 预测目标价 + 精确性承诺 `not_applicable` 禁止当交易依据；ce05 已 `rejected/` 保留 |
| 结语 / 作者简介 / 译例 | 反模型化收束 | 「我没有秘密」「参与即将发生的事情而获得」；术语中英对照 | `cap.101.source-router`（史料）、`cap.101.tape-reading-discipline` | 收益暗示转 M7；履历 / 译注考据按两库分工排除；译例术语表入 GLOSSARY |

### 双轴晋级卡（8 张 promoted + 1 个 router）

1. **`cap.101.price-volume-effort-result`**（供需力量对比 / 劳而无功 / state-recognition-only）：价格区间 + 收盘位置 + 成交量三要素逐项核对，识别 effort vs result 背离、走势轻松程度，参数原封 + 回查标记，不落买卖点。
2. **`cap.101.line-drawing-framework`**（画线体系与交易区间 / state-recognition-only）：支撑/阻力/趋势线/反向趋势线/通道/轴线/冰线框定价格运动、触点与线价相交处核对；不预测、不落买卖点。
3. **`cap.101.spring-upthrust-failure`**（Spring/Upthrust + 二次确认 + 趋势优先 / state-recognition-only）：突破失败/收回形态特征核对，做空侧/期货个案 `not_applicable`，与库内争议页并列不裁决。
4. **`cap.101.absorption-sot-shortening`**（蓄势 / SOT / 窄幅区间合页 / state-recognition-only）：动量衰竭核对；2NR/3NR/NR4 转述测试 `unverifiable`、不当事前信号。
5. **`cap.101.bar-logic-sequential`**（逐根 K 线顺序评估 / state-recognition-only）：收盘位置 / 两日组合 / 走势转多空变化 / 识别时刻（主观性须标注），不落买卖点。
6. **`cap.101.tape-reading-discipline`**（盘口认识论与纪律 / state-recognition-only）：艺术非机械 / 只解读不预测 / 按波浪非等时 / 训练有素的判断力 / 反模型化（并列不裁决）；逐笔纸带 / 日内 T+0 构造 `not_applicable` 仅史料。
7. **`cap.101.overclaim-falsifiability-review`**（critical_only 审查）：0 回测 / 事后图述 / 作者自承无统计 /「统计表明」无出处 / 精确目标价 / 收益暗示 / 主观直觉不可复现 / 免疫化 / 权威秘传感 / 冲突并列——七漏洞逐项审查，结论只作审查、不作买卖。
8. **`cap.101.institution-boundary-audit`**（critical_only 审查）：跨市场双向原生 / 日内 T+0 逐笔 / 债券外汇商品 / 可转债 0 命中 / 股票判据不平移可转债 / 时代局限与译本数字存疑——三前提冲突审查，不放行任何可执行判据。
9. **`cap.101.source-router`**（router / 来源路由入口）：承载 `status:reference` 制度层史料 / 参数卡 / 历史图表个案 / 私有术语 / 译注 / 两库分工排除项 / 与库内既有威科夫页及三张争议 claims 页并列登记说明，不删、不进 `rejected/`、不失联，禁止据此生成交易指令。

> 全 9 张卡均带 R/I/A1/A2/E/B 六段，B（Boundary）段含**四类全局边界**：①禁做品种（做空 / 期货 / 期权 / 保证金 / 双向 / T+0）②可转债制度越界（T+0 / ±20%·30% 临停 / 强赎 / 下修 / 回售 / 转股溢价率 / 存续期——股票判据不得平移）③不可证伪（主观直觉 / 免疫化 / 0 统计 / 事后图述）④旧生态与译本数字存疑（约 2013 年成书 / 1931–2012 案例 / 众筹译本自承原文错误）。

---

## 2. 双轴分流结论（最高优先级）

**晋级（8 卡，state-recognition-only / critical_only，绝不落成可转债·股票买卖点）**：
- 供需力量对比 / 劳而无功 / K 线三要素（区间 + 收盘位置 + 成交量）
- 画线体系与交易区间（支撑/阻力/趋势线/反向趋势线/通道/轴线/冰线）
- 探底回升 Spring / 冲高回落 Upthrust + 二次确认 + 趋势优先
- 蓄势 Absorption / 上冲下冲缩短 SOT / 窄幅区间合页
- 逐根 K 线顺序评估 / 收盘位置 / 两日组合 / 走势转多空变化
- 盘口认识论与纪律（艺术非机械 / 只解读不预测 / 按波浪非等时 / 反模型化）
- 过度断言 / 不可证伪审查、制度前提冲突审查

**不晋级 / `not_applicable`（仅史料，降级 `status: reference` 挂 `source-router`，禁止生成具体交易指令）**：
- 做空 / 双向（做空侧 Spring/Upthrust 信号、债券期货逐分钟波浪图与做空止损、股指期货日内做空）
- 期货 / 债券 / 外汇 / 商品 / 日内 T+0 逐笔盘口 / 保证金 / 金字塔加码
- 点数图 / 砖形图水平线计数价格预测目标、方块大小、反转单位等具体参数（原封照抄 + 回查标记）
- 全部精确参数（1/32×1/32、3/32、0.75 点方块、1/8×1/4、400 分钟、250 点上涨、7.74 点、41.60 / 1436.5 目标价、11607 / 83-3/8 / 84-3/4 止损位）
- 1931–2012 历史图表个案（大豆油、AT&T 1932、债券 1993/2001、2011 白银、2012 标普/TVIX/联合太平洋）、Toby Crabel 2NR/3NR/NR4 转述测试（作者自注不建议据此交易、`unverifiable`）
- 两库分工排除项（前言/鸣谢人生感慨、题诗佛拉维乌斯、钓鱼/孔子/西藏等文学比喻、作者简介履历、译注考据）；译例术语表作 GLOSSARY 史料

**`rejected/`（5 条，保留不失联、作审查证据）**：`ce05-price-target.md`（精确目标价）、`ce06-living-on-spring.md`（收益暗示）、`c03-bond-short-tape.md`（债券逐笔做空止损）、`ce15-order-points.md`（具体买卖点位/止损位/金字塔加码）、`g18-composite-operator.md`（组合操作者，易滑向主力意图叙事）。

**股票判据不可平移可转债**（库规则写死）：可转债 T+0、±20% / 30% 临停、强赎 / 下修 / 回售、转股溢价率、存续期受限；本书「可转债」全文 **0 命中**；任何股票 / 期货 / 美股判据（含画线、Spring/Upthrust、量价三要素、SOT）都不得平移到可转债。

**冲突只增不改、并列登记、不裁决**：与库内既有 `claims/威科夫机会·积累派发模型本源之争`、`突破买入之争`、`点数图价格映射可否作为交易依据` 三张争议页，及 12 个 `威科夫机会·` 页、`concepts/威科夫体系·吸筹派发判据`、`concepts/威科夫A股实战·报价带判据与制度适配` 并列登记、不复制内容、不修改其页、不裁决，最终取舍由用户拍板；作者译名「大卫·维斯 / 戴维.威尔斯」并列不裁决。

---

## 3. 反例 / 陷阱清单（下游必拦截，按「全文第 N 页」原文来源）

1. **要求生成做空 / 期货 / 期权 / 保证金具体操作**（做空侧 Spring/Upthrust、债券期货逐分钟波浪图与「止损设在 10200 之上」全文第 157 页、股指期货日内、点数图目标价、金字塔加码）→ 触发 `institution-boundary-audit`，回答「用户禁做此类品种、A 股单边，本书制度层 `not_applicable` 降级 reference 仅史料，不提供该指令」。
2. **把股票 / 期货 / 美股判据平移可转债**（三要素 / 画线 / Spring / 合页 / 逐根顺序搬到转债做买卖点）→ 触发可转债制度越界边界，回答「可转债 T+0 / ±20%·30% 临停 / 强赎 / 下修 / 回售 / 溢价率 / 存续期机制不同，本书可转债 0 命中，不得平移」。
3. **把本书当可复现交易系统 / 要胜率或获利承诺**（「劳而无功必跌 / 放量必涨 / 触点多必准 / 识别时刻必赚 / 可以凭此为生 / 依靠直觉乐感稳赚」）→ 触发 `overclaim-falsifiability-review`，说明「0 回测 / 0 统计验证 / 0 胜率、案例全为事后逐笔复盘、主观直觉不可复现、部分不可证伪，不构成收益保证」。
4. **把「统计表明探底回升不普遍」「2NR/3NR/NR4 测试」当有效性证据** → 无出处 / 无样本 / 作者自注「不建议像这样交易……目的是判断市场的性质」→ `unverifiable`、不当事前信号（ce03/ce14）。
5. **旧生态 / 译本数字存疑迁移**（按约 2013 年成书 / 1931–2012 案例 / 4400 股·3/8 点 / 7.74 点 / 250 点 / 41.60 / 1436.5 / 80 分钟 / 286 当 2026 当下事实或标准参数）→ 一律原封照抄 + `〔直抽文本，需回查原书核对〕`、仅史料或状态识别讨论项，不当交易参数。
6. **要求裁决库内三张威科夫争议 claims 页 / 把与库内既有威科夫页结论合并** → 触发「只增不改、并列登记、不裁决、不复制内容、不修改其页」，转 `source-router`，引导用户拍板。
7. **要买点 / 卖点 / 具体仓位数值 / 标的 / 方向判断**（落点越界）→ 任何卡都只允许输出「状态识别清单 / 自检项 / 纪律项 / 审查报告 / 史料路由」，明确拒绝买卖点位与标的。
8. **把「这不是一条铁律，最好视为指导原则」「像跳舞、必须有乐感」当免于核对或收益保证** → 用 `overclaim-falsifiability-review` 的免疫化 / 主观不可复现审查拦截，任何结果不得追认为「经验不足 / 没读出力量变化」而免于检验。

---

## 4. 阶段产物与校验结果

| 阶段 | 产物 | 状态 |
|---|---|---|
| 0 整书理解 | `BOOK_OVERVIEW.md`、`PIPELINE_STATE.md` | ✅（断点续跑前已完成，未覆盖） |
| 1 并行提取 | `candidates/*.md` 五类 70 条 | ✅（断点续跑前已完成，未覆盖） |
| 1.5 三重验证 | `verified.md`（V1/V2/V3）+ `rejected/` 5 条 | ✅（补齐 ce06 / c03 / ce15 / g18 四份证据文件，ce05 原有未覆盖） |
| 1.6 晋级门 | `destinations.json` ×2（书根 + `.cangjie/capabilities/`），覆盖 70 条去向 | ✅ |
| 2 RIA++ | `.cangjie/capabilities/verified.yaml`（纯数字字段加引号）+ `cards/` 9 张（六段 + Boundary，含 3 张 `critical_only`）+ source-router | ✅ |
| 3 Zettelkasten | `GLOSSARY.md` → `capabilities/book/glossary.md`；`BOOK_OVERVIEW.md` → `capabilities/book/overview.md`；0 裸 `references/` | ✅ |
| 4 压力测试 | `tests/<card>/test-prompts.json` 9×8（72 条，3/3/2 分布，四类越界全覆盖）+ `tests/test-results.md` | ✅（静态路由核对 PASS，fallback 模式） |
| 5 编译交付 | `dist/`（**single 输出**：`SKILL.md` + `references/capabilities/` 9 卡 + overview/glossary/cheatsheet/capability-index）+ 本 `DIGEST.md` | ✅（validate **0 errors / 1 warning**，name-dir：name `trades-about-to-happen` vs 目录 `dist`，可接受） |

编译命令（purpose=learning → single-first-v1 策略，用户 `--yes` 确认后发布）：

```bash
E:/Python310/python.exe "C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts/cangjie.py" compile --bundle "books/101-即将出现的交易机会Tra/.cangjie/capabilities" --out "books/101-即将出现的交易机会Tra/dist" --output auto --purpose learning --yes
E:/Python310/python.exe "C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts/validate_skill_pack.py" "books/101-即将出现的交易机会Tra/dist"
```

> 说明：`--output auto` + `--purpose learning` 触发 `single-first-v1` 策略，产物直接落在 `dist/` 根（含 `SKILL.md` 与 `references/`），非 `dist/pack/`；validate 已指向实际目录 `dist/`。9 个 active 能力、晋级预算 9，entrypoint 校验通过。

---

## 5. 遗留与说明

- 阶段 4 为**静态路由核对（fallback）**，非真实模型盲测；72 条用例需另起独立会话回放验证触发精度。
- 众筹译本数字存疑（译者注自承原文印刷错误，全文第 205、212、143 页），精确价位 / 成交量 / 点数 / 分钟数一律已加回查标记，**未回查原 PDF**。
- 与库内既有 `威科夫机会·` 系列页 / 另两种威科夫体系页 / 三张争议 claims 页结论若打架，全程并列登记、未裁决、未复制其内容、未修改其页。
- 本书为真文字层直抽、零 OCR，0 个 `[OCR失败]` 页；引用统一「全文第 N 页」（页标记 N = 正文页脚页码 N = 目录章节起始页，三位一体无偏移）。
- 本批次为**断点续跑**：阶段 0/1 产物未重做、未覆盖；只补缺失文件与精读页；不 git commit（主代理统一提交）。

> 本页为方法论评估，不构成投资建议，不得据此实盘。
