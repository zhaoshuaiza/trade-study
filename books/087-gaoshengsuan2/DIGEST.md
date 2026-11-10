# DIGEST · 087《高胜算操盘Ⅱ：理性交易》（[美] 马塞尔·林克）

> 交付日期：2026-11-10 · 仓颉阶段 0–5 全完成 · 方法论评估，不构成投资建议
> 来源：348 页 OCR（`source.txt`，10,443 行；13 页为原书空白插页，已跳过）· 2006–2008 成稿 / 2019 中文版

| 项 | 内容 |
|---|---|
| 候选（阶段 1） | **100 条**：principles 30 / frameworks 16 / cases 10 / counter-examples 24（含 8 处爆仓 ce01–ce08 作失败复盘保留）/ glossary 20 |
| 阶段 1.5 核验 | `verified.md` + `rejected/` 4 条（附录书广告 / 章首玩笑类比 / TradeStation 工具史 / 泛泛格言） |
| 阶段 1.6 分流 | `destinations.json`（书根 + `.cangjie/capabilities/` 各一份）· 双轴晋级 · 100 条 registry · 11 模块 |
| 能力卡（阶段 2） | **10 张 RIA++ 卡**（8 张思想层 `process-and-checklist-only` + 2 张 `critical_only` 审查卡）+ 1 个来源路由入口（`lixing` = SKILL.md 本身） |
| 晋级预算 | 11（10 active + 1 router） |
| 术语（阶段 3） | **20 条** `GLOSSARY.md` → `.cangjie/capabilities/book/glossary.md`；`BOOK_OVERVIEW.md` → `book/overview.md` |
| 压力测试（阶段 4） | **80 条**（10 卡 × 8 条：3 触发 + 3 不触发 + 2 边界）+ `tests/test-results.md` |
| 蒸馏包（阶段 5） | `dist/pack/`（single：顶层 `SKILL.md` + `references/`，含 10 张能力卡 + overview/glossary/cheatsheet/capability-index + BUILD_MANIFEST.json） |
| 编译 / 校验 | 编译成功；`validate_skill_pack.py` → **0 errors / 1 warning（name-dir，预期可接受）** |

## 双轴晋级（核心设计）

- **轴 A 思想层（8 模块 → promoted，但 `process-and-checklist-only`）**：双计划、全时段 SOP / if-then 预案、进场前先定出场、先按市场定止损再反推仓位、每笔风险 ≤5%（作者 2%）/ 仓位 ≤50% / ≤3–6 品种 / 不摊平 / 不倒金字塔 / 连亏 7 天或 10 笔强制休息 / 本金 ±25% 重估、4 类止损、真实止损单 vs 心理止损、交易日记 10 问、区分好交易/糟糕交易/放任交易、空仓也是一种仓位、防过度交易、25 条规则、统计验证意识。E 段**只输出流程 / 检查表 / 参数框架 / 自检 / 条款改写**，不含买卖点位与下单指令。
- **轴 B 制度层（默认 `status: reference`，挂 `lixing` 来源路由入口、不失联、不进 rejected/、不单列 promoted）**：第 10 章做空整节、第 6 章期货市场、第 15 章保证金杠杆、期权自保、日内 T+0 高频、美国商品期货涨跌停、FOMC / 夜间电子盘、2007–2008 美股商品案例——**全面不适用、只作史料**，禁止据本书生成任何做空 / 期货 / 期权 / 保证金 / T+0 高频具体操作指令。
- **轴 C 认识论（2 模块 → `critical_only` 审查卡）**：`lixing-institutional-boundary`（制度/数据/时代前提冲突审查）、`lixing-claims-audit`（宣称与不可证伪性审查）。全部 `no_trading_advice: true` / `no_live_order_generation: true`。

## 10 张能力卡

| 卡 | 轴 | 一句话 |
|---|---|---|
| `lixing-money-management` | A | 先定止损再反推仓位，把风险锁进数字（六条上限 + 熔断 + ±25% 重估） |
| `lixing-dual-plan` | A | 交易计划（长期制度）与操作计划（每日动态）双计划分层 |
| `lixing-trading-day-sop` | A | 交易日全时段 SOP 与 if-then 情景预案 + 5 时点复查风险 |
| `lixing-discipline-journal` | A | 纪律 / 25 条规则 / 交易日记 10 问 / 四类交易分类 |
| `lixing-stop-loss-methods` | A | 4 类止损 + 真实单 vs 心理止损 + 跟踪止损 / 紧急止损点 |
| `lixing-expectancy-verification` | A | 统计验证检查表 + W×R 公式框架 + 口径混用警示 |
| `lixing-overtrading-guard` | A | 过度交易三形式 / 空仓也是一种仓位 / 风格匹配 / 五星评级框架 |
| `lixing-know-your-market` | A | 框架可迁移，内容须整体改写为可转债条款（7 类要素） |
| `lixing-institutional-boundary` | C | 制度前提审查：五项取证 + 不适用动作清单 + 可迁移框架转介 |
| `lixing-claims-audit` | C | 宣称与不可证伪性审查：五项取证 + 统计四件套 + 收益保证拆穿 |

## 边界（全部产物继承）

- **用户约束**：主做**可转债 + 股票、A 股单边、不能做空、不能做期货**；全部输出仅为方法论评估，不构成投资建议；不荐股、不预测点位、不生成实盘买卖下单指令。
- **制度层全面不适用**：做空 / 期货 / 期权 / 保证金 / T+0 高频 / 美国商品期货涨跌停 / FOMC 夜间电子盘 / 2007–2008 旧生态案例一律只作史料，只在 Boundary 标注不适用。
- **可转债判据不能平移**：20%/30% 临停与跳空使真实止损单与跟踪止损瞬间穿透；强赎压制上沿、下修跳变破坏前高前低 / 长期趋势线；「了解你的市场」整体改写为强赎 / 下修 / 转股价值·溢价率 / 纯债价值 / 剩余规模 / 信用评级 / 正股联动；T+0 频繁回转与「不停交易 = 过度交易」冲突；抽象框架须用可转债历史数据重估 W、R、振幅、滑点。
- **批判点必进 Boundary**：`W×R` 与 `R≥3` 口径混用、2:1 破例、「与数学无关」自相矛盾、可能利润「纯粹是猜测」、无回测报告 / 无样本外结果表 / 无资金曲线 / 核心入场信号不公布；8 处爆仓是写作当天实时记录（比 086 诚实）但仍属轶事式、无逐笔账本 / 净绩效；「好交易可能亏钱」带来弱不可证伪性；「遵守 25 条规则就能轻松赚钱」不得当收益保证。
- **与 086 严禁混同**：两书仅书名同源；087 拒绝教入场系统、给流程不给判据，下游禁止把 086「实战 8 浪 / 指标买卖点」拼进 087「双计划」，禁止合并两书「高胜算」概念（087 的「高胜算」是 *high probability* 译名）。
- **只增不改**：不删除、不覆盖既有内容，不裁决库内结论冲突（如 032「要守纪律」与 087「把纪律落成流程」为上下位关系）。
- **时代/立场盲点**：2006–2008 美国期货生态 / 中文版 2019；作者默认 T+0 / 双向 / 保证金 / 24 小时电子盘 / 全职盯盘，对「单边做多、T+1、涨跌停」几乎不处理，流程 SOP 对非全职交易者须裁剪。
- **页码口径**：引用一律用 OCR 页标记 N（≈ 书内印刷页 N−26），注明「OCR 页」。

## 交付清单（实际落盘）

```
087-gaoshengsuan2/
├── candidates/{principles,frameworks,cases,counter-examples,glossary}.md   # 阶段1 100 条
├── verified.md                                                              # 阶段1.5 审计
├── rejected/{r01-appendix-book-ads,r02-chapter-jokes-analogies,
│            r03-tool-history-tradestation,r04-universal-platitudes}.md      # 阶段1.5 4 条
├── destinations.json                                                        # 阶段1.6（书根）
├── GLOSSARY.md                                                              # 阶段3 20 条
├── DIGEST.md                                                                # 阶段5
├── PIPELINE_STATE.md                                                        # 阶段表 0~5 全 ✅ + 交付记录
├── tests/<10 张卡名>/test-prompts.json + tests/test-results.md              # 阶段4 80 条
├── .cangjie/capabilities/
│   ├── verified.yaml            # 单一真相源：10 capabilities / 100 registry / 11 modules
│   ├── destinations.json        # 阶段1.6（capabilities 副本，与书根一致）
│   ├── cards/*.md               # 10 张 RIA++ 卡
│   └── book/{overview,glossary}.md
└── dist/pack/                   # single 蒸馏包：SKILL.md + references/（15 个 .md + BUILD_MANIFEST.json）
```

## 遗留 / 局限

- 阶段 4 为**静态路由与护栏核对**（本环境无独立盲测 sub-agent），未做真实模型盲测；如需行为级验证须另起独立会话对 80 条 `prompt` 逐条盲测并统计命中率。
- 校验剩 1 个 `name-dir` warning：`entry.name = lixing` 与输出目录名 `pack` 不一致，属 single 模式预期产物，可接受（0 error）。
- 未做 git commit（由主代理统一提交）；未改动其它书目录。
- 13 页空白插页（p36/48/68/88/146/176/232/248/266/288/308/326/340）为原书空白，已跳过，非缺失。
