# PIPELINE_STATE · 036《淘股吧·我和小明》（退学炒股超短实盘帖文集，OCR 识别产物）

> 仓颉六阶段流水线状态看板。OCR 上游来源：`books/036-淘股吧/source.txt`（论坛实盘帖 / 交割单 / 分时图截图 OCR 整理，整理者「张传宇」）。
> 本批次由 team-lead 指派，**一次完成阶段 0~5 全部**，不 git commit（主代理统一提交），不动其它书的目录。
> 处理日期 / compiled：**2026-11-15**。断点续跑：**每阶段完成立即 Write 落盘 + 本表打勾记时间**。
> ⚠️ 唯一进度依据 = 磁盘产物；报告只在 6 阶段全部落盘 + 编译校验通过后发出。

## 源文本事实
- `source.txt`：**313,680 字节 / 24,143 行 / 171 页 OCR**，含 `===== 第N页 =====` 分页标记 171 个；正文以论坛文字叙述为准，交割单/分时图/K线截图 OCR 数字为噪音，不作判据来源。
- **OCR 失败页（如实标注，不编造、下游不得引用）**：`[OCR失败]` 占位 10 处，source.txt 行 7311 / 11375 / 11666 / 13900 / 14692 / 14698 / 14704 / 16243 / 19095 / 20724 → **OCR 页 40 / 70 / 74 / 95 / 101 / 102 / 103 / 113 / 133 / 144**；无正文文字，疑为图表/交割单插页，不据此编造。
- 通读口径：分块 Read 行 1–7200（OCR 页 1–39）+ 行 21601–24143（OCR 页 150–171，第四阶段/后记/收尾总纲）；脚本全量抽取 **1239 行中文文字行**覆盖行 1–24143 全部叙述文字；grep 复核分页标记 / OCR 失败占位 / 术语词频 / 统计核查词频 / 行号→OCR 页映射。
- 书目（以 OCR 为准）：标题「我和小明 --源自淘股吧退学炒股ID」；**无正式出版书名 / 出版社 / ISBN / 版权页 / 出版年**；淘股吧 ID「退学炒股」（10 命中）、「只为他而来」（27 命中）、整理者「张传宇」（6 命中）；发帖 2017-02-06 ~ 2018-04-02，属当代实践总结、标 `待复核`（CLAUDE.md 4.6）。
- 结构：四阶段反省（第一阶段 OCR 页 1–9 / 第二阶段+实盘一 OCR 页 10–29 / 隐匿期 OCR 页 30 / 第三阶段「一年20倍（上）」OCR 页 30–116 / 「一年20倍（下）」OCR 页 117 起 / 「暂停实盘」OCR 页 149 / 第四阶段 OCR 页 150–171）+ 收尾总纲「性格控制与股票技术」（OCR 页 169）；含编号个案 1–58 + 第四阶段 1–15。
- **体系判定**：A 股超短打板 / 接力 / 龙头 + **第一人称自我性格控制实盘自省**；交易心理/纪律占绝对主导，技术层为 2017 旧生态状态识别素材；**非可复现交易系统、非统计著作、非出版物**。

## ★ 本书特殊性（最高优先级）
用户交易铁律：**主做可转债 + 股票，A 股单边，不做期货 / 做空 / 期权 / 保证金 / T+0 高频**。本书为 **2017–2018 年 A 股超短打板生态第一人称实盘帖**，原生含大量**具体打板/接力/排板/扫板/低吸/集合竞价/锁仓/做T/割肉**交易指令，以及**配资 / 借钱 / 加杠杆**内容（配资 1 / 杠杆 1 / 借钱 2 / 做T 3），可转债 / 期货 / 做空 / 期权 / 保证金 / T+0 / 融资 **全文 0 命中**。按 team-lead 口径：
- **打板 / 接力 / 排板等具体交易指令不得晋级为可执行买卖点卡**：只能 `state-recognition-only` 或 `reference` 史料；`verified.yaml` 的 `stop_conditions` **显式禁止实盘打板指令**。
- **配资 / 借钱 / 杠杆 / 日内做T → `not_applicable` 降级 `status: reference` 挂 source-router，不删、不失联、不进 rejected**，禁止生成任何具体杠杆/配资/T+0 指令。
- **「悟道 / 必胜 / 一年20倍 / 一年60倍 / 一年10倍 / 一个月50% / 稳定盈利」类不可证伪断言 → `critical_only` + `unverifiable`**；回测/模拟/实盘自报分开标注（CLAUDE.md 4.4）：本书唯一数据来源为**论坛实盘自报（贴单/交割单截图 OCR）**，无第三方审计、无样本量/时间区间/成本滑点/可复核对账，整理者买卖点多为「应是/不详/大概率/从交割单分析」事后图表叙述。
- **思想层可晋级** `state-recognition-only` / `critical_only`：性格控制、确定性高于形式、空仓/控制回撤/分仓自检、三种最想操作情境、全仓七问、回撤三段论、概率思维、期望值落差、自我麻痹、观众双刃剑、独立思维等——**绝不落成可转债/股票买卖点**。
- **股票判据不平移可转债**（T+0 / ±20% 无板 / 强赎 / 下修 / 回售 / 溢价率 / 存续期）；写进 `out_of_scope` / `stop_conditions` 与每张卡 Boundary。
- **参数原封不动照抄 + 「OCR 页 N」出处 + 回查标记**：如回撤线「大概10个点左右的幅度」（OCR 页 125）、一年20倍/60倍（OCR 页 30）、各编号个案买点价位；不优化、不换算、不迁移。
- **冲突只增不改、并列登记、不裁决**：整理者「一年20倍/60倍」vs 作者「一年10倍/一个月50%非常难」；「坚决半仓」vs「没有想空仓的欲望」；「空仓比抓涨停喜悦」vs「没想空仓」；「反模式分化」vs 全书打板主体。
- **纯人生哲学/职场/家庭/生理低俗呓语在 overview 注明排除、不建卡**（CLAUDE.md 零之一、SOP 一.8）。
- 全部产物声明「**方法论评估，不构成投资建议**」；不生成实盘买卖点位、不荐股、不承诺收益。
- 批判点（每卡 Boundary 必含）：**0 回测 / 0 样本量 / 0 样本外 / 0 显著性 / 0 净值曲线 / 0 滑点 / 0 交易成本 / 0 胜率 / 0 失败率 / 0 模拟盘**；案例为实盘自报+事后图表叙述；2017–2018 旧生态（涨跌停/特停/次新/雄安/资源/配资/T+1）；职业打板客+配资破产史+论坛影响力立场；可转债 0 命中。

## 阶段表
| 阶段 | 状态 | 产出 | 完成时间 |
|---|---|---|---|
| 0 整书理解 | ✅ 已完成 | `BOOK_OVERVIEW.md`、`PIPELINE_STATE.md` | 2026-11-15 |
| 1 并行提取 | ✅ 已完成 | `candidates/*.md`（五类，共 92 条：原则 25 / 框架 16 / 案例 13 / 反例 18 / 术语 20，每条标 layer/applicability） | 2026-11-15 |
| 1.5 三重验证 | ✅ 已完成 | `verified.md`（V1 跨域 / V2 预测力·可证伪 / V3 独特性，10 模块纪要）+ `rejected/`（2 条） | 2026-11-15 |
| 1.6 晋级门 | ✅ 已完成 | `destinations.json` ×2（书根 + `.cangjie/capabilities/`）：10 模块（9 promoted + 1 router）/ 92 去向（promoted 78 / reference 12 / rejected 2），每个 active 能力恰好一个去向 | 2026-11-15 |
| 2 RIA++ 能力卡 | ✅ 已完成 | `.cangjie/capabilities/verified.yaml`（747 行 / 10 能力 / entry 10 核心原则 + 11 out_of_scope + 10 stop_conditions / registry 2 条）+ `cards/*.md` **10 张**（9 promoted + 1 source-router，含 3 张 critical_only：overclaim-verifiability-review / institution-boundary-audit / source-router），每张 R/I/A1/A2/E/B 六段 + 8 条全局边界 | 2026-11-15 |
| 3 Zettelkasten | ✅ 已完成 | 书根 `GLOSSARY.md`（20 条术语双轴归属 + 能力卡路由 + 双轴分流结论）→ `book/glossary.md`（+ 术语→卡片 Zettelkasten 路由表）；`BOOK_OVERVIEW.md` → `book/overview.md`（+ 第九节主题→卡片路由表 / 近邻互斥 / 术语史料层）；预检 **0 裸资源路径引用、0 相对链接** | 2026-11-15 |
| 4 压力测试 | ✅ 已完成 | `tests/<card>/test-prompts.json` **10 套 / 80 条**（每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case；四类越界全覆盖 + 036 特有实盘打板/做T/配资护栏）+ `tests/test-results.md`（静态路由核对 80/80 PASS） | 2026-11-15 |
| 5 编译交付 | ✅ 已完成 | 真跑 `cangjie.py compile`（single / run-20261115-215122-901357）→ `dist/pack/`（15 md + `BUILD_MANIFEST.json`）；`DIGEST.md`（7 节交付导航）；`validate_skill_pack.py` → **0 errors / 1 warning（name-dir，可接受）** / 退出码 0 | 2026-11-15 |

## 路由
- 定位：超短打板 / 游资情绪 / 龙头 + **自我性格控制交易心理**（按 OCR 实际内容调整）——属交易库范畴 → **进库正确**；按用户铁律**具体打板指令不落地、制度层 not_applicable 保留作史料、思想层才晋级**。
- 优先级：性格控制总纲 / 确定性>形式 / 控制回撤与空仓自检 > 三种最想操作情境 / 赚钱后大亏循环 / 回撤三段论 / 全仓七问 > 概率与期望值 / 独立思维 / 观众双刃剑 / 自我麻痹 > 体系过度断言·不可证伪审查 > 制度前提冲突审查 > 打板个案与参数史料（仅 reference）。
- 计划定稿：**宁精不滥**，约 8–10 张 `promoted` 能力卡 + 1 个 `source-router` 路由入口；具体以阶段 1.6 `destinations.json` 为准。

## 备注（供下游继承）
- 与 **082 金融交易学（第三卷）**（双轴样本）：同构（均「制度层保留不删 + 思想层晋级」），但 082 是跨市场双向交易者教科书（期货/做空/期权原生）、含可落地 A 股技术体系；036 是 **A 股单边超短打板论坛帖**，制度层是「具体打板/接力指令 + 配资/杠杆/日内做T」而非期货做空，且**核心可提炼资产是交易心理/性格控制**（非技术判据）。036 晋级卡应为「自检 / 纪律 / 认识论审查」而非「买卖点」。
- 统计核对实测（2026-11-15，grep 全书）：回测 / 回溯 / 样本量 / 样本外 / 显著性 / 置信 / 净值曲线 / 最大回撤 / 滑点 / 交易成本 / 胜率 / 失败率 / 模拟 / 融资 / T+0 / 可转债 / 期货 / 做空 / 期权 / 悟道 / 必胜 **全文 0 命中**；实盘 9 / 交割单 8 / 贴单 2 / 复利 4 / 稳定盈利 2 / 确定性 6 / 控制回撤 4 / 分仓 13 / 全仓 15 / 半仓 30 / 回撤线 4 / 做T 3 / 配资 1 / 杠杆 1 / 借钱 2 / 一年20倍 4 / 一年60倍 1 / 一年10倍 1 / 一个月50 1 / 翻倍 1 / 小明 29 / 分时 143 / 打板 55 / 空仓 25 / 情绪 18 / 龙头 7。
- 关键原文锚点：打板模式（OCR 页 3）、打板第一要义封死（OCR 页 9）、真正意义的空仓（OCR 页 14）、操作与盈利分别看待（OCR 页 19）、行情好多做控制回撤复利（OCR 页 22）、确定性>形式（OCR 页 24）、一年20倍/60倍（OCR 页 30）、实事求是正确操作风险最小（OCR 页 42）、回撤三段论（OCR 页 53）、宁愿踏空不买跟风股/了解自己不输钱（OCR 页 66）、学会看别人赚钱/理性对待他人看法（OCR 页 81）、空仓等待最佳买点（OCR 页 83）、大概率小收益vs小概率大收益/不要让这次影响下次情绪（OCR 页 97）、盈利不分贵贱/忘掉盈亏/吃着碗里看锅里（OCR 页 100）、坚决半仓（OCR 页 107）、一年10倍一个月50%非常难（OCR 页 108）、独立思维/自我麻痹/借钱不适用短线/卖错盲目纠错/观众双刃剑（OCR 页 112–114）、系统是对买卖点设定的要求（OCR 页 120）、全仓七问（OCR 页 124）、回撤线10个点（OCR 页 125）、牛市来了是短线毒药（OCR 页 128）、期望值落差/赚钱速度不可持续（OCR 页 136）、不要过多关注别人交易/分仓重要性（OCR 页 137）、职业初期水平下降错觉（OCR 页 143）、实盘帖终止（OCR 页 150）、配资破产史（OCR 页 156）、买卖不一/对牛股态度（OCR 页 157）、抄底贪婪知足（OCR 页 164）、性格控制与股票技术总纲（OCR 页 169）。
- `verified.yaml` 的 `keywords` 等字段值若为纯数字（如 `一年20倍` 中的 20、`10` 个点）**必须加引号**（082 曾因 `123456` 被 YAML 解析成 int 导致编译失败）。

## 交付记录
- 2026-11-15：阶段 0 完成。`BOOK_OVERVIEW.md`（全量通读记录 / 书目信息以 OCR 为准 / 四阶段结构骨架 / Thesis / 术语双轴 / 适用边界 / 批判证据含统计 0 命中与 4 处书内冲突 / 阶段 1 提取重点 / 质量门）+ 本 `PIPELINE_STATE.md`；10 处 OCR 失败页如实标注；阶段表打勾。
- 2026-11-15：阶段 1 完成，五类并行提取共 **92 条候选**（`candidates/principles.md` 25 / `frameworks.md` 16 / `cases.md` 13 / `counter-examples.md` 18 / `glossary.md` 20），每条标 `layer`（idea/institution/stock-tech）与 `applicability`（transferable/stock-only/not_applicable）；具体打板/接力/排板指令、配资/杠杆/借钱/日内做T 全部标注不得晋级买卖点卡或 `not_applicable`；「一年20倍/60倍」标 `critical_only`+`unverifiable`。
- 2026-11-15：阶段 1.5 完成，`verified.md`（10 模块 V1/V2/V3 验证总览 + 逐模块纪要 + 判定口径：自检/审查框架以「输出契约非收益承诺」通过）+ `rejected/c02-zhuhai.md`、`rejected/c04-yinni.md`（2 条真未通过三重验证的纯时代个案，逐条附 V1/V2/V3 不通过理由，保留不失联）；制度层 / 具体交易指令 / 参数 / 个案按 03b 硬规则降级 `status: reference` 挂 source-router，**不进 rejected/、不删、不失联**。
- 2026-11-15：阶段 1.6 完成，`destinations.json` 两份（书根 + `.cangjie/capabilities/`，内容一致）：10 模块（9 promoted + 1 router）、**92 条去向**（promoted 78 / reference 12 / rejected 2），每个 active 候选恰好一个去向；`registry` 仅登记 2 条真 REJECTED；12 条 status:reference 史料挂 source-router 不进 rejected。脚本实测校验：92 条无重复、10 模块 candidates[] 与 destinations 逐项全匹配。
- 2026-11-15：阶段 5 完成，**6 阶段全部落盘**。真跑 `cangjie.py compile --bundle .../capabilities --out .../dist --output auto --purpose learning --yes`：策略 single-first-v1 → single，run-20261115-215122-901357，原子发布 1 个 SKILL.md + 10 张能力卡 + capability-index / cheatsheet / glossary / overview（共 15 md）；产物按 082 样板归入 `dist/pack/`。`validate_skill_pack.py "books/036-淘股吧/dist/pack"` → **0 errors / 1 warning（name `taoguba` ≠ 目录名 `pack`，第三批口径可接受）/ 退出码 0**。脚本复核 manifest 15 个 published_hashes 全部一致（0 bad）、dist 的 glossary/overview 已含阶段 3 最新 Zettelkasten 路由段。`DIGEST.md`（7 节：一句话定位 / 逐阶段→卡片映射 / 双轴分流 / 10 条反例陷阱 / 作者局限 / 库内关系 / 使用契约 + 交付清单）。SOP 第五节自查：本书目录 62 文件全为 `??` 新增、无 `M`/`D`，`dist/pack/BUILD_MANIFEST.json` 存在，未触碰 wiki / 台账 / raw / 其它书目录，未 git commit。
- 2026-11-15：阶段 4 完成。`tests/` 下 10 套 `test-prompts.json` = **80 条**（脚本一次性生成 + 逐套 `json.load` 回读校验：每套恰 8 条、3/3/2 类型分布、四类越界 notes 全覆盖 4/4）：每卡 3 正面 should_trigger + 3 越界 should_not_trigger + 2 edge_case；四类越界 = 实盘打板/做T/配资/杠杆/借钱 + 期货做空期权保证金具体指令（snt-01）/ 可转债平移（snt-02）/ 不可证伪·过度断言（snt-03）/ 旧生态迁移（edge-01），edge-02 为近邻互斥跨卡负例。`tests/test-results.md`：总体 80/80 PASS（静态路由核对 fallback）、逐卡核对表、四类越界覆盖明细、近邻互斥核对、遗留说明。全部 expected_behavior 守「不生成实盘买卖指令、不荐股、不承诺收益」。
- 2026-11-15：阶段 3 完成。书根 `GLOSSARY.md`（20 条术语 g01–g20 逐条双轴归属 ✅晋级/🚫not_applicable/⚠️混合 + 能力卡路由 + 双轴分流结论：9 promoted / 12 status:reference 史料 / 2 真 REJECTED）→ `.cangjie/capabilities/book/glossary.md`（同内容 + 追加「术语→能力卡/史料注脚」Zettelkasten 路由表 + 全局边界继承）；`BOOK_OVERVIEW.md` → `book/overview.md`（同内容 + 追加第九节 Zettelkasten 路由：主题→能力卡 10 行映射表 / 近邻互斥 / 术语与史料层）。grep 复检：book/ 两份 + 书根 GLOSSARY.md + BOOK_OVERVIEW.md **0 处 markdown 相对链接、0 处裸资源路径引用**（两处说明文字已改措辞避免误判）。
- 2026-11-15：阶段 2 完成。`verified.yaml`（schema_version 1 / bundle.taoguba / entry.name taoguba / promotion_budget 10 / 10 modules 全带 segment R-I-A1-A2-E-B / 10 capabilities 字段齐全 / 2 条 registry REJECTED / epistemology 顶层段记录双轴分流与不可证伪结论 / `keywords` 纯数字全加引号、YAML 实测 safe_load 通过）；**10 张 RIA++ 能力卡**全部落盘：character-control-core / certainty-over-form / emotion-trigger-audit / position-risk-self-check / cognition-boundary / independent-thinking / trader-temperament（7 张 state-recognition-only 自检卡）+ overclaim-verifiability-review / institution-boundary-audit（2 张 critical_only 审查卡）+ source-router（1 张 critical_only 路由卡）。每张含 HTML frontmatter + R/I/A1/A2/E/B 六段 + 8 条 036 定制全局边界（具体打板/做T/配资 not_applicable·禁生成实盘指令 / 0 统计严禁迁移 / 股票判据不可平移可转债 / 2017–2018 旧生态 / 不可证伪·4 处冲突并列登记 / 职业打板客立场 / 未证假设与纯内容排除 / 不给投资建议不互相印证 + 10 处 OCR 失败页不引用）。E 段全部为自检/审查/路由动作、无买卖点；脚本实测：10 卡文件名与 verified.yaml `card` 字段完全一致、六段齐全、frontmatter 齐全、B 段 8 条边界齐全、3 张 critical_only、0 相对链接、0 裸 `references/`。

## 遗留问题
- 阶段 4 为**静态路由核对**（本环境无独立盲测 sub-agent），未做真实模型盲测；评测用例需另起独立会话回放验证。
- validate 可能出现 1 个 `name-dir` warning（single 产物目录名 `pack` ≠ `entry.name`），按第三批口径可接受、不影响 0 error。
- OCR 页 40 / 70 / 74 / 95 / 101 / 102 / 103 / 113 / 133 / 144 的 `[OCR失败]` 全程未引用、未编造；如将来补齐 OCR 需重新核对是否含正文判据。
- 阶段 0 通读采用「分块 Read（1–7200、21601–24143）+ 中文文字行全量抽取（1239 行，覆盖 1–24143 全部叙述文字）+ grep 复核」组合口径；7201–21600 为同构交割单/分时图数字区，其叙述文字已由中文行抽取逐段覆盖。
