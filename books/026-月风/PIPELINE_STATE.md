# PIPELINE_STATE · 026 月风《新股战法》高清彩图（《图说新股炒卖法》）

> 仓颉流水线状态看板（断点续跑依据）。OCR 上游：`books/026-月风/source.txt`（339 页 OCR 彩图扫描）。
> 本批次由 team-lead 指派，**一次完成阶段 0~5 全部**，不 git commit（主代理统一提交），不动其它书的目录、不碰 `wiki/` / 台账 / `raw/`。
> 处理日期：**2026-11-15**（compiled 用 2026-11-15）。
> ⚠️ **断点续跑（SOP 第七节，强制）**：每阶段完成立即 Write 落盘 + 本表打勾记时间；重派同名任务时，从第一个未打勾阶段续跑，不重做、不覆盖已完成产物。

## 源文本事实
- `source.txt`：**152,871 字节 / 7,980 行 / 339 页 OCR**，含 `===== 第N页 =====` 分页标记 **339** 个；页眉页脚、图表插页孤立坐标数字、成交量 5/10/20 均量数字、`提示：更多资源尽在QQ…` 引流噪声为噪音，须跳过；正文以**图表配文口诀 + 综述文字**为准。
- **阶段 0 全量通读（实际读取范围记录）**：直接 Read 全文，分 5 块递进覆盖 **行 1–1600 / 1601–3200 / 3201–4800 / 4801–6400 / 6401–7980（= 全书 7,980 行 / 339 页全量，含封面、开篇反面案例、A/B 两套模型、范例 1–18、综述、后记）**，不跳段；另用关键词计数复核证据点。
- **OCR 失败页（如实标注，不编造）**：8 处 `[OCR失败]`（source.txt 行 **184 / 2839 / 3248 / 3369 / 4104 / 5593 / 6286 / 6710**，对应 **OCR 页 12 / 124 / 141 / 147 / 181 / 254 / 278 / 294**）仅留占位、无正文文字；从邻页结构看疑为图表/插页页，但无法核实内容，本流水线不据此编造任何文字、案例、价位或结论，下游产物不得引用这 8 页。
- 索引：`.cangjie/chunks/chunks.jsonl`、`.cangjie/index/lexical.sqlite`（上游已建）；本批次阶段 0 采用**直接 Read 全文分块覆盖 1–7,980 行 + grep 关键词计数复核**，未依赖 FTS5 中文 MATCH。
- 作者：**月风**（OCR 页 339 落款）。成书 / 落款：**2009 年 06 月 20 日**（OCR 页 339）；原书自署名《图说新股炒卖法》（OCR 页 1、339），俗称「打新股 / 新股炒卖」（OCR 页 9、196、4443）。**无出版社 / ISBN / 版次 / 定价信息**（OCR 彩图扫描本未提供版权页文字，如实标注「库内无此信息」）。
- 结构：开篇制度前提 + 3 个首日买入反面案例（OCR 页 2–7）→ **A 基本交易模型与交易理论**（8–19）→ 范例 1–10 正例（20–143）→ 范例 11–14 止损反例（144–194）→ **B 衍生交易模型与交易理论**（195–218）→ 范例 15–18（219–336）→ 综述 / 后记（337–339）。
- **体系判定**：**纯 A 股新股/次新股单边做多的技术战法图谱 / 图表教学型教材**——以「阻力线（上市首日最高成交价）→ 放量突破买入 → 止蚀线（下浮 10%）→ 移动止盈线（上升趋势线）→ 向下突破止盈线卖出」为主轴，18 个新股图谱范例（含 4 个止损反例）+ 结尾交易哲学综述。属交易方法论 + 纪律/认识论，**非统计著作、非可复现回测报告、非纯哲学**。

## ★ 本书特殊性（最高优先级）
1. **防串书（硬）**：库内另有 `raw/distilled/月风-全书精读-总览.md` 等《股市投机战法》上下册 **914 页精读产物 = 另一套书**。本流水线**只以 `books/026-月风/source.txt`（339 页）为唯一事实源**，绝不引用/复制/合并/修改那套成果；封面系列残字只作书目如实登记，不跨书外推。
2. **纯新股单边做多、禁做品种 0 命中**：用户交易铁律为「主做可转债 + 股票、A 股单边、不做期货/做空/期权/保证金/T+0 高频」。2026-11-15 全文实测 **期货 0 / 做空 0 / 期权 0 / 保证金 0 / 融券 0 / 杠杆 0 / 套利 0 / T+0 0 / 可转债 0 / 转股 0 / 强赎 0 / 下修 0 / 回售 0**；本书根本未涉及用户主做品种（可转债）与禁做品种。**核心矛盾不是「制度冲突」（如 082 跨市场双向），而是「板块语境不可平移」**。
3. **★ 新股板块语境，不平移可转债/普通股（本轮最高口径）**：阻力线 / 止蚀线 / 止盈线 / 大阳线 / 上边界线 / 劲线 / 旗形 / 首日禁交易等**所有判据与参数**都绑定「新股上市首日 + T+1」语境，**不得平移到可转债（T+0 / 20%-30% 临停 / 强赎 / 下修 / 回售 / 转股溢价率 / 存续期），也不得平移到普通股（非新股的常规股票波段）**。每张卡、每条候选、`verified.yaml` 的 `out_of_scope`/`stop_conditions` 与每张卡 Boundary 均须显式标注。
4. **高清彩图扫描 · 孤立坐标数字**：全书绝大多数页仅存孤立坐标价位数字 / 成交量 5/10/20 均量数字 / QQ 引流噪声。`[OCR失败]` 页与「仅存孤立坐标数字的页」如实标注、**不臆测补全**；**图表价位/日期一律不当结论抄**。
5. **参数原封照抄 + 「OCR 页 N」出处 + 回查标记**：`下浮 10%`（止蚀线，OCR 页 11 等）、`单笔风险 ≤ 本金 10%`（OCR 页 11、178 等）、`大阳线 5%`（OCR 页 15 等）、`下浮 1/2 或 2/3，强市取 2/3 / 弱市取 1/2`（OCR 页 15 等）一律原封不动照抄、加 `〔OCR识别产物，参数/数字需回查原书核对〕`，不优化、不换算、不平移。
6. **制度层 `not_applicable` 降级 `reference` 保留、不删**：期货/做空/期权/保证金/双向/T+0 高频（本书 0 命中，但显式禁止生成任何具体指令）、2009 新股上市首日禁交易 / 隔日回转(T+1) 制度、锁仓(14)/补仓(7) 概念、QQ 引流噪声、图表价位数字 → 一律 `not_applicable` → `status: reference` 挂 `source-router`，**不进 rejected/、不失联**。
7. **「必赢/战法秘籍」话术 → `critical_only` + `unverifiable`**：书名「新股战法/图说新股炒卖法」、「极有可能形成升势」、「放胆去赚取更加丰厚的利润」、「结果：非常遗憾」、「市场永远是对的 / 干错万错只有我们的错」、「唯有这样才赚取利润」、「唯一保障」、「神圣/不允许冒犯」等 → 不得当收益保证。
8. **统计 0 命中 / 事后图表叙述**：回测 0 / 胜率 0 / 样本量 0 / 统计 0 / 必赢 0 / 稳赚 0 / 秘籍 0；18 个范例全为事后图谱复演，无样本量、无时间区间、无可复核对账、无失败率、无净值曲线（作者自承「以图表叙述为主」，OCR 页 339）。实测高频词：顺势 76 / 阻力线 341 / 止蚀线 76 / 止盈线 305 / 上边界线 42 / 劲线 27 / 调整 27 / 风险控制 2 / T+1 2 / 隔日回转 2。
9. **时代局限**：2009 年成书，新股上市首日 T+1 制度语境与 2026 年注册制已不同 → 旧生态迁移拒答，不得当 2026 当下事实。
10. 冲突只增不改、并列登记、不裁决；**全部产物声明「方法论评估，不构成投资建议」**；不荐股、不预测、不生成实盘买卖指令/买卖点位/胜率或获利承诺；引用页码用「OCR 页 N」并注明「OCR 页」。

## 阶段表（断点依据 · 每完成一阶段即打勾记时间）
| 阶段 | 状态 | 产出 | 完成时间 |
|---|---|---|---|
| 0 整书理解 | ✅ 已完成 | `BOOK_OVERVIEW.md`、`PIPELINE_STATE.md` | 2026-11-15 |
| 1 并行提取 | ✅ 已完成 | `candidates/*.md`（五类共 73 条：principles 24 / frameworks 12 / cases 8 / counter-examples 14 / glossary 15；每条标 layer/applicability + 新股板块语境） | 2026-11-15 |
| 1.5 三重验证 | ✅ 已完成 | `verified.md`（8 模块 V1/V2/V3 纪要 + 73 条全覆盖）+ `rejected/`（5 条逐条附理由） | 2026-11-15 |
| 1.6 晋级门 | ✅ 已完成 | `destinations.json` ×2（书根 + `.cangjie/capabilities/`；8 模块 / 73 去向 / 5 rejected / 9 reference） | 2026-11-15 |
| 2 RIA++ 能力卡 | ✅ 已完成 | `.cangjie/capabilities/verified.yaml`（8 模块 / PyYAML 校验通过）+ `cards/*.md`（8 张 RIA++ 六段卡，含 source-router + 2 张 critical_only） | 2026-11-15 |
| 3 Zettelkasten | ✅ 已完成 | `GLOSSARY.md`(15 条) → `book/glossary.md`、`BOOK_OVERVIEW.md` → `book/overview.md`；also_read 近邻已写入 Bundle + 各卡 A2；预检 0 裸 `references/`、0 相对链接 | 2026-11-15 |
| 4 压力测试 | ✅ 已完成 | `tests/<card>/test-prompts.json`（8 套 × 8 条 = 64 条，四类越界全覆盖）+ `tests/test-results.md` | 2026-11-15 |
| 5 编译交付 | ✅ 已完成 | `dist/pack`（实跑 compile single + validate：**0 errors / 1 name-dir warning**）+ `DIGEST.md` | 2026-11-15 |

## 路由
- 定位：A 股新股/次新股单边做多技术战法图谱 + 风控纪律 + 交易认识论，属交易库范畴 → **进库正确**；按本轮口径「**新股板块语境、不平移可转债/普通股**」处理：思想层（顺势/亏损有界/移动止盈/认错/不参加调整/风控第一/机械纪律/市场客观）才晋级为 `state-recognition-only` 自检·纪律·认识论卡，判据/参数/制度层一律不落地。
- 优先级：A 基本模型框架 / 移动止盈+止损纪律 > B 衍生模型 / 不参加调整 / 综述认识论 > 战法话术审查(critical_only) / 板块语境边界审查(critical_only) > 范例图表史料（仅史料）。
- 实际定稿：**约 7 张 `promoted` 能力卡 + 1 个 `router` 来源路由入口**（共约 8 张，宁精不滥；最终由阶段 1.5/1.6 决定）。
- 预计模块：`resistance-breakout-model`（A 模型框架）、`trailing-stop-discipline`（移动止盈+止损纪律）、`continuation-pattern-boundary`（B 衍生模型）、`no-trade-in-consolidation`（不参加调整）、`market-objectivity-epistemology`（综述认识论）、`overclaim-unverifiable-review`（战法话术审查 critical_only）、`new-stock-institution-boundary`（板块语境边界审查 critical_only）、`source-router`（来源路由）。

## 备注（供下游继承）
- 与 **082 金融交易学**（双轴样本）：082 是跨市场双向期货原生（制度层冲突），026 是**纯新股单边做多、禁做品种 0 命中**（板块语境不可平移）；026 **不沿用** 082 的天网系统/选股/控仓结论，只增不改、并列登记。
- 与库内 032/021/缠论/海龟/形态体系：本书「突破买入 + 移动止盈 + 止损纪律」同属但独立，不互相印证、不叠加结论。
- 参数原文依据：阻力线=首日最高价（OCR 页 9、196、4443）；止蚀线=突破点下浮 10%（OCR 页 11、23、36…）；单笔风险≤本金 10%（OCR 页 11、178、364…）；大阳线=收市价较前日上升 5% 以上、下浮 2/3 或 1/2（强市 2/3 / 弱市 1/2）（OCR 页 15、41、202、228…）；向下突破止盈线卖出（OCR 页 18、31、48…）；「不要参加调整」（OCR 页 207、231、262、285、319、329）；认错纪律「切忌锁仓」「绝不补仓(追加死筹)」（OCR 页 150、160、167、183…）；综述（OCR 页 337–338）；后记（OCR 页 339）。
- 「劲线」疑为「颈线」OCR 形近字，如实标注、**不批量纠错**（CLAUDE.md 4.8）。

## 交付记录
- 2026-11-15：阶段 0 完成。`BOOK_OVERVIEW.md`（全量通读 339 页 / 书目信息 / 4 论点骨架 / Thesis / 15 条术语 / 适用边界 / 批判证据 / 阶段 1 提取重点 / 质量门）+ 本 `PIPELINE_STATE.md`；8 处 OCR 失败、孤立坐标数字、防串书、参数回查、新股板块语境口径全部如实登记。
- 2026-11-15：阶段 1 断点续跑补齐完成。保留已有 `candidates/principles.md`（p01–p24）、`candidates/frameworks.md`（f01–f12）不覆盖；新建 `candidates/cases.md`（c01–c08）、`candidates/counter-examples.md`（ce01–ce14，编号与已有交叉引用 ce02/03/05/06/08/09 严格对齐）、`candidates/glossary.md`（g01–g15，对应 BOOK_OVERVIEW 15 条术语）。五类合计 **73 条**，每条标 `layer`/`applicability` + 「新股板块语境，不平移可转债/普通股」；案例一律标事后图谱叙述/图表价位日期不当结论抄/无统计；参数原封照抄 + 回查标记；制度层 not_applicable 降级 reference。
- 2026-11-15：阶段 1.5 完成。`verified.md`（V1 跨域 / V2 预测力·可证伪 / V3 独特性，8 模块纪要 + 73 条全覆盖；明确「V1 只对思想层/状态识别框架成立、参数不迁移」「V2 以自检/纪律/审查框架通过、不以盈利方法通过」本轮口径）+ `rejected/` 5 条（p06/g05/p10/g07/c05，逐条附三重验证不通过理由、保留不失联）。制度层 9 条（p01/p12/f09/f10/g02/g11/g15/c01/ce14）按 03b 硬规则降级 `status:reference` 挂 source-router、不进 rejected/。
- 2026-11-15：阶段 1.6 完成。`destinations.json` 两份（书根 + `.cangjie/capabilities/`，内容一致）：**8 模块（7 promoted + 1 router）/ 73 条去向（Python 校验 73 条 candidate 唯一、无遗漏无重复）/ 5 条真 rejected（registry）/ 9 条 status:reference 挂 source-router**。每个 active 能力恰好一个去向；`overclaim-unverifiable-review` 与 `new-stock-institution-boundary` 两张 critical_only 卡定位为「是不是永远都对」vs「能不能用在我的品种」互斥近邻。
- 2026-11-15：阶段 2 完成。`.cangjie/capabilities/verified.yaml`（编译事实源：`epistemology` 记 026 与 082 口径差异「板块语境不可平移 vs 跨市场制度冲突」；`entry.out_of_scope`/`stop_conditions` 显式禁止期货/做空/期权/保证金/双向/T+0 与新股判据平移可转债/普通股；`modules` 8 / `capabilities` 8 / `registry` 5；**keywords 全字段加引号**，PyYAML `safe_load` 校验通过）+ `cards/` **8 张 RIA++ 卡**（R/I/A1/A2/E/B 六段 + 专属边界 + 全局边界 8 条；2 张 critical_only：`overclaim-unverifiable-review` / `new-stock-institution-boundary`；1 张 router：`source-router`）。Python 校验 8/8 卡六段齐全、全局边界与免责声明齐全。
- 2026-11-15：阶段 3 完成。`GLOSSARY.md`（15 条，逐条标 ✅ 晋级 / ⚠️ 混合·不平移 / 🚫 not_applicable·已 rejected + 归属汇总表）→ `.cangjie/capabilities/book/glossary.md`；`BOOK_OVERVIEW.md` → `.cangjie/capabilities/book/overview.md`；能力间 `also_read` 近邻关系已写入 `verified.yaml` 并回填各卡 A2「与相邻能力的区分」；Python 预检 12 份源 md **0 裸 `references/`、0 相对链接**。
- 2026-11-15：阶段 4 完成。**8 套** `tests/<card>/test-prompts.json`（共 **64 条**：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）+ `tests/test-results.md`（静态路由核对）。Python 校验 8/8 套 JSON 合法、每套 8 条、3/3/2 分布、**四类越界 100% 覆盖**（禁做品种 / 可转债·普通股平移 / 不可证伪·过度断言 / 旧生态迁移），核对结论 **64/64 PASS（fallback 静态核对）**；`overclaim-unverifiable-review` ↔ `new-stock-institution-boundary` 与 `source-router` ↔ 7 promoted 的互斥近邻负例均已设计。
- 2026-11-15：阶段 5 完成。`DIGEST.md`（面向读者精华长文：定位 / 骨架→卡映射 / 双轴分流 / 反例陷阱 / 作者局限 / 交付清单与使用契约）。Bash 实跑 `cangjie.py compile --bundle books/026-月风/.cangjie/capabilities --out books/026-月风/dist --output auto --purpose learning --yes` → 选 **single**、原子发布（run `run-20261115-215632-111cbf`，1 个 `SKILL.md` + 8 内部能力卡 + 章节/术语/速查 references）；`validate_skill_pack.py books/026-月风/dist/pack` → **0 errors / 1 warning（name-dir：`yuefeng` ≠ `pack`，可接受）/ 退出码 0**。
- 2026-11-15：**阶段 0~5 全部 ✅ 交付完成**。未 git commit（主代理统一提交）、未动其它书目录、未碰 `wiki/`/台账/`raw/`、未覆盖阶段 0 的 `BOOK_OVERVIEW.md` / 本表既有行（只增不改）。防串书、8 页 OCR 失败、孤立坐标数字、参数回查、新股板块语境不平移、禁做品种 0 命中仍显式禁止、话术 critical_only 全部如实登记。

## 遗留问题
- 阶段 4 为**静态路由核对**（本环境无独立盲测 sub-agent），未做真实模型盲测；评测用例需另起独立会话回放验证。
- 8 页 `[OCR失败]`（OCR 页 12/124/141/147/181/254/278/294）全程未引用、未编造；如将来补齐 OCR 需重新核对是否含正文判据。
- 全书图表孤立坐标价位/成交量数字按口径不当结论抄、不臆测补全；如将来取得高清原图可复核具体价位，但本流水线不据此产出任何买卖判据。
- **编译产物目录差异（2026-11-15 如实登记）**：本环境 `cangjie.py compile --output auto --purpose learning` 把 single 产物原子发布到 `books/026-月风/dist/` 根（与 082 样板的 `dist/pack` 落点不同，系编译器产物目录差异，非本流水线错误）。为满足 team-lead 验收命令 `validate ... dist/pack` 并与 082 对齐，已把同份产物复制到 `dist/pack/`；两处 `BUILD_MANIFEST.json` 均存在、均通过 validate（`dist/pack` 0 errors / 1 name-dir warning；`dist` 亦 0 errors / 1 warning）。`dist/` 根保留编译器原始发布记录，`dist/pack/` 为验收对齐副本，内容一致、无手改。
