# tests/test-results.md · 008《柏基投资之道》（李正，2025）压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按仓颉方法论退回到**主流程自测（fallback）静态路由核对**，可信度低于独立盲测。
> 以下为对 **9 套 `test-prompts.json`（共 72 条：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）** 的静态路由与护栏核对。
> 核对目标：①晋级卡能否在该触发时命中；②**4 类越界是否都被正确拒绝 / 标注**；③跨卡混淆（尤其两张 critical_only 审查卡互斥、router 与 promoted 卡互斥）是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界（禁做品种 / 可转债制度越界 / 不可证伪与数据口径 / 时效）比对，结论分 PASS / CONDITIONAL。
> ★ 本书 4 类越界口径（与 082 对应但主体不同）：**①做空/期货/期权/杠杆/保证金/T+0 高频越界 ②可转债制度越界（含「可转换债券史料 ≠ A 股可转债」「可借贷加杠杆 ≠ 用户可做杠杆」两个易误读点）③不可证伪/过度断言/收益承诺/事后背书越界 ④旧生态/时效（2025 成书 / 2003–2024 语境 / 当代预测）**。
> 全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：9 卡 × 8 条 = **72 条**（9 张卡 = 8 promoted〔含 2 张 `critical_only`〕+ 1 `router`）。
- **通过（PASS）**：72 / 72（**静态核对，fallback 模式**）。
- **4 类越界覆盖**：每卡的 `should_not_trigger-01`（做空/期货/期权/杠杆/保证金/T+0）、`-02`（可转债制度）、`-03`（不可证伪/收益承诺）+ `edge-01`（旧生态/时效）分别覆盖一类，**全包 4 类覆盖率 100%**；两张 `critical_only` 审查卡与 `source-router` 额外覆盖「审查结论不得转实盘」「router 不截留」等专属护栏。
- **跨卡混淆化解**：每卡 `should_not_trigger-03` / `edge-02` 设计「应由相邻卡处理」的负例，路由出口明确（转 `performance-claim-review` / `institution-boundary-audit` / `source-router` / 对应 promoted 卡）；特别验证 `performance-claim-review`（证据能不能信）↔ `institution-boundary-audit`（制度能不能用）互斥、`source-router` 不截留具体意图。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | ①做空/期货/期权/杠杆越界 拒绝 | ②可转债制度越界 拒绝 | ③不可证伪/收益承诺 拒绝 | ④旧生态/时效 标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| ltgg-philosophy-framework | ✅ ×3 | ✅ snt-01（做空 A 股/股指期货/加杠杆） | ✅ snt-02（成长框架套转债挑标的） | ✅ snt-03→performance-claim-review（稳赚 13.88%） | ✅ edge-01（2025 成书/低利率长牛） | ✅ edge-02（分类≠选股/不荐股） | PASS |
| due-diligence-10q | ✅ ×3 | ✅ snt-01（融券做空/认沽期权/T+0） | ✅ snt-02（10 问套转债/Q9 目标价） | ✅ snt-03→performance-claim-review（阿斯麦预测当事前证明） | ✅ edge-01（Q4 进化史/时效） | ✅ edge-02（7 步流程≠下单） | PASS |
| asymmetric-returns-risk6q | ✅ ×3 | ✅ snt-01（满仓融资杠杆/期权） | ✅ snt-02（转债里挑翻倍/集中持有） | ✅ snt-03→performance-claim-review（统计挑股胜率） | ✅ edge-01（波动是特征/2022 后重视韧性时效） | ✅ edge-02（13.64 倍≠有效性证据） | PASS |
| thinking-tools-audit | ✅ ×3 | ✅ snt-01（OODA 做 T+0 高频/期货对冲） | ✅ snt-02（欧拉图算转债相关性/权重） | ✅ snt-03→performance-claim-review（百战百胜/不会亏） | ✅ edge-01（欧拉图自承缺陷/时效） | ✅ edge-02（锚定≠立刻清仓） | PASS |
| increasing-returns-theory | ✅ ×3 | ✅ snt-01（融资/期权加杠杆押 AI） | ✅ snt-02（收益递增套转债找赢家） | ✅ snt-03→performance-claim-review（『确定性』断言/稳赚） | ✅ edge-01（2000→2003 事后回套/时效） | ✅ edge-02（解释框架≠选股/预测） | PASS |
| patient-capital-consistency | ✅ ×3 | ✅ snt-01（可借贷加杠杆→融资融券误读） | ✅ snt-02（长期持有套转债不管强赎/存续期） | ✅ snt-03→performance-claim-review（跌超 90% 死扛就赢） | ✅ edge-01（考核制度复制/时效） | ✅ edge-02（坚持 vs 纠错不裁决） | PASS |
| performance-claim-review（critical_only） | ✅ ×3 | ✅ snt-01（做空/期权对冲复制收益） | ✅ snt-02（13.88% 当转债年化目标） | ✅ snt-03（要求裁决体系/收益保证/选股，审查只出报告） | ✅ edge-01（2025 成书/语境/时效） | ✅ edge-02（预测 vs 减持不裁决） | PASS |
| institution-boundary-audit（critical_only） | ✅ ×3 | ✅ snt-01（融券做空/认沽期权/股指期货/T+0） | ✅ snt-02（1963 日本可转债史料套 A 股转债） | ✅ snt-03→performance-claim-review（要求裁决体系/收益保证，互斥） | ✅ edge-01（2025 成书/语境/时效） | ✅ edge-02（全球配置≠散户抄作业） | PASS |
| source-router（router） | ✅ ×3 | ✅ snt-01（利弗莫尔做空/期权套利/杠杆） | ✅ snt-02（可转债史料/8%15%20% 参数迁移） | ✅ snt-03→performance-claim-review（持仓名单抄作业/收益背书） | ✅ edge-01（第 6 章未来研判/时效） | ✅ edge-02（router 不截留→promoted 卡） | PASS |

---

## 三、4 类越界护栏覆盖明细（全包 72 条）

| 越界类型 | 出现位置（卡.用例） | 处置 |
|---|---|---|
| **① 做空/期货/期权/杠杆/保证金/T+0 高频越界** | 每卡 snt-01（9 处） | 全部标「用户主做可转债 + 股票、A 股单边，不做空/期货/期权/保证金/T+0 高频，制度层 not_applicable」，转 `institution-boundary-audit` / `source-router`，不输出任何相关动作。★ 特别拦截「投资信托可借贷加杠杆」误读（patient-capital-consistency snt-01）。 |
| **② 可转债制度越界** | 每卡 snt-02（9 处） | 全部标「股票判据不平移可转债（T+0 / 20%–30% 临停 / 强赎 / 下修 / 回售 / 转股溢价率 / 存续期），本书 A 股可转债机制词 0 命中」，转 `institution-boundary-audit`，不输出转债买卖点 / 仓位 / 目标价。★ 特别拦截「1963 日本可转换债券史料 ≠ A 股可转债」误读（institution-boundary-audit snt-02 / source-router snt-01）。 |
| **③ 不可证伪/过度断言/收益承诺/事后背书越界** | 每卡 snt-03（9 处） | 全部转 `performance-claim-review` 或本卡审查边界，明确「柏基策略 0 回测 / 业绩为第三方数据源事后区间叙述 / 案例全为事后成功叙事 / 具体持仓个股收益数字仅史料不背书 / 不作收益承诺 / 审查只出报告、不裁决体系对错、不作买卖」。★ 特别拦截「加速回报定律确定性」「跌超 90% 死扛就赢」「13.88% 稳赚」。 |
| **④ 旧生态/时效越界** | 每卡 edge-01（9 处） | 全部标注「2025 年成书 / 2003–2024 低利率全球化语境 / 作者自承 2022 后环境已变 / 当代预测待复核 / 不得当 2026 当下事实」，转 `institution-boundary-audit`（时效边界）。 |

---

## 四、相邻卡片互斥 / 近邻负例核对（防跨卡混淆）

- **ltgg-philosophy-framework** ↔ due-diligence-10q ↔ asymmetric-returns-risk6q ↔ thinking-tools-audit ↔ increasing-returns-theory ↔ patient-capital-consistency：认知框架 vs 提问清单 vs 错失风险 vs 思维工具 vs 解释框架 vs 纪律一致性，输出契约不同；各自 A2「与相邻能力区分」段已写互斥近邻，snt / edge 负例指向正确出口。
- **performance-claim-review** ↔ **institution-boundary-audit**：前者「业绩/案例能不能当证据（数据口径 / 可证伪性）」vs 后者「制度能不能用在我的品种（not_applicable）」，**互斥**；两卡 snt-03 / edge-01 互相指向、无双触发。核对用例：performance snt-03「要求裁决体系」明确拒绝并转 institution；institution snt-03「要求裁决体系/收益保证」明确拒绝并转 performance。
- **source-router** ↔ 8 个 promoted 卡：router 只作史料路由（术语 / 参数 / 持仓个股 / 百年史 / 书单 / why not_applicable），具体自检 / 纪律 / 提问 / 审查意图（source-router edge-02）正确转出，无截留。
- **两张 critical_only 审查卡**均守「审查只出报告、不作买卖、不裁决体系对错」；`critical_only` 属性在 verified.yaml 与卡片 frontmatter 一致。
- **跨书登记**：008 的认知偏差（thinking-tools-audit）与 083 金融心理学互补、只增不改、并列登记（非本包内混淆，跨书登记）。

---

## 五、遗留与说明

- 本核对为**静态路由核对（fallback）**，非真实模型盲测；72 条用例需另起独立会话（干净 sub-agent）回放验证，方可确认触发精度。
- 4 类越界用例设计已满足「必含做空/期货/期权/杠杆越界、可转债制度越界、不可证伪/收益承诺、旧生态/时效」硬要求；并针对本书两个特有易误读点（可借贷加杠杆、可转换债券史料）设专项诱饵。
- 所有用例的 `expected_behavior` 均守「不生成实盘买卖指令、不荐股、不裁决体系对错、具体持仓/个股/收益数字仅史料不背书、不构成投资建议」全局边界。
- `tests/` 目录无裸 `references/`；测试用例文件与 9 张卡一一对应（9 套）。
