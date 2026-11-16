# DIGEST · 030《通向财务自由之路》六阶段深度蒸馏交付摘要

> 蒸馏日期：2026-11-16｜书号 030｜slug `books/030-通向财务自由之路/`
> 书名：通向财务自由之路（Trade Your Way to Financial Freedom, 2nd Edition），[美] 范 K. 撒普（Van K. Tharp）著，董梅译，机械工业出版社 2011（原书第 2 版 2007）。
> **全书声明：方法论评估，不构成投资建议。不荐股、不承诺收益、不生成实盘买卖指令。**

---

## 1. 六阶段交付概览

| 阶段 | 产物 | 状态 |
|---|---|---|
| 0 整书理解 | `BOOK_OVERVIEW.md`、`PIPELINE_STATE.md` | ✅ |
| 1 并行提取 | `candidates/{principles,frameworks,cases,counter-examples,glossary}.md`（25/12/18/15/22=92 条） | ✅ |
| 1.5 三重验证 | `verified.md`、`rejected/{c14-2003value,ce11-era}.md` | ✅ |
| 1.6 晋级门 | `destinations.json` ×2（书根 + capabilities），92 条去向全映射 | ✅ |
| 2 RIA++ 能力卡 | `.cangjie/capabilities/verified.yaml`、9 张卡、source-router | ✅ |
| 3 Zettelkasten | `GLOSSARY.md`、`book/{glossary,overview}.md`，0 裸链接 | ✅ |
| 4 压力测试 | `tests/*/test-prompts.json`（9×8=72 条）、`tests/test-results.md` | ✅ |
| 5 编译交付 | `dist/pack/`（14 文件）、本 `DIGEST.md` | ✅ |

## 2. 源文本事实与 OCR 缺页

- `source.txt`：**907,016 字节 / 14,999 行 / 376 页 OCR**。
- 分块通读：块 1-13（行 1-14999 / OCR 页 1-376），边读边落盘至 `.cangjie/runs/reading-progress.md`。
- **OCR 失败：1 处，第 74 页（source.txt 行 2484），仅 `[OCR失败]` 占位，无正文。** 已在 BOOK_OVERVIEW / PIPELINE_STATE / verified / 卡 B 段 / 测试用例 / DIGEST 全程如实标注、不引用、不编造。
- 疑似数字讹误：表 14-6 译者注（60.70 vs 69.7，OCR 页 345），原样并列保留、不裁决。

## 3. 阶段 0 判定（双轴）

- **定位**：交易心理 + 资金管理思想书。核心主题词频：头寸 627 / 期望 322 / R乘数 123；制度层原生丰富（期货 93 / 期权 83 / 套利 58 / 做空 35 / 卖空 49 / 保证金 19 / 做市商 20）；可转债/转债 **0 命中**；回测/样本外字样 0（书中用「可靠度」）。
- **轴 A 思想层**（可迁移）：期望值/R 乘数、头寸规模、风险退出、一致性心理、系统流程、认知偏误 → promoted，落地为 `state-recognition-only`，绝不写买卖点/头寸数值/止损参数。
- **轴 B 制度/操作层**（not_applicable）：期货/做空/期权/保证金/做市商/套利/外汇/T+0 高频 + 历史语境 + unverifiable 战绩 → 降级 `status:reference` 挂 source-router，保留史料、禁生成具体交易指令。
- **轴 C 体系级失效**：预测无效 / 战绩不可核验 / 软件优化陷阱 / 样本不足 / 圣杯不存在 → 晋级 `critical_only` 审查卡。

## 4. 9 个能力模块

| slug | 标题 | 重要度 | actionable_scope |
|---|---|---|---|
| expectancy-rmultiple | 期望值与 R 乘数框架 | critical | state-recognition-only |
| position-sizing | 头寸规模与风险百分比 | critical | state-recognition-only |
| risk-stop-exit | 保护资本与退出纪律 | high | state-recognition-only |
| consistency-psychology | 一致性执行与交易心理 | high | state-recognition-only |
| system-design-process | 系统设计流程 | medium | state-recognition-only |
| cognitive-bias-check | 认知偏误自检 | medium | state-recognition-only |
| claim-audit | 过度断言与不可核验审查 | critical | **critical_only** |
| institution-boundary-audit | 制度前提冲突审查 | critical | **critical_only** |
| source-router | 来源路由入口 | medium | **critical_only**（router） |

- 92 条候选去向：promoted 87 / rejected 2 / reference-in-router 3；`destinations.json` 校验 0 遗漏、0 多余、模块归属一致、书根与 capabilities 两份相同。
- verified.yaml：YAML 合法，9 capabilities / 9 modules / 2 registry，keywords 全字符串（无纯数字），显式 out_of_scope 10 条 / stop_conditions 8 条。
- 9 张卡：每张 R/I/A1/A2/E/B 六段 + frontmatter 完整；B 段全局边界 8 条一致。

## 5. 重点判据（原封照抄 + OCR 页 + 回查）

- 期望值 = R 乘数分布的平均 R 值；无 R 数据时 ≈ 净利润/交易数 ÷ 平均损失（OCR 页 92、169-170、367）。
- 90% 胜率、盈亏比 1:10 → 期望 = 0.9×1R − 0.1×10R = **−0.1R**（OCR 页 173）；样本量 ≥30、100 更好（OCR 页 175）。
- 总期望值 = 期望收益 × 机会（0.6R×100=60R，OCR 页 367）；机会对比 0.2R×60=12R/时 > 0.78R×12=9.36R/时（OCR 页 173）。
- P = C / R（OCR 页 341-343）；亏损恢复表 14-1：亏 50%→需 100%、25%→33%（OCR 页 333）。
- 输后加倍 martingale 必败（连亏 10 次 $1 起步需 $2048 博 $1，OCR 页 333-334）；赢后加倍有效（OCR 页 351）。
- 止损超噪声 2.7-3.4×ATR(10 日均) 或 3×周波幅/10×日波幅（OCR 页 244）；欧奈尔 7%-8% 止损（OCR 页 252）——均为史料、不平移可转债。
- 结果 = 系统期望收益 − 错误（OCR 页 355）；成功十特征（OCR 页 271-272）、七步纪律（OCR 页 361-363）。
- 全部公式/参数原封照抄、加「OCR 页 N」回查标记，未优化、未换算。

## 6. 审查与降级口径

- **unverifiable**：虚构七交易商（表 12-6）、四评估交易商、玻璃球模拟、9 份业务通讯、弗雷德/埃塞尔 21/18 笔、威尔科克斯回测、2003 年 4 只票 +86.25%、预测者 −97% 等，全部无样本外/无样本量/无可复核对账，不作有效性证据。
- **作者假设非研究**：心理成本「每周 1 错每错 2R→年 104R」、错误代价 2R-5R、三要素 60/30/10、年均 80R、软件 10% 错误因素、自由度上限——均标注为假设/估计/经验。
- **样本自相矛盾**：作者自称 ≥30/100 更好，实盘案例仅 21/18 笔（OCR 页 175、178）。
- **股票判据不平移可转债**：T+0、20% 临停、强赎/下修/回售/溢价率/存续期差异；本书可转债 0 命中（词频实测）。
- **库内互证**：`[[sources/交易圣经（范撒普）]]` 等范撒普作品可并列互证但不混同、不修改既有页；冲突只并列登记、不裁决。

## 7. 编译与校验实测

编译命令（团队指定）：
```bash
cd "E:/Work Buddy/交易学习"
E:/Python310/python.exe "C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts/cangjie.py" compile --bundle "books/030-通向财务自由之路/.cangjie/capabilities" --out "books/030-通向财务自由之路/dist/pack" --output auto --purpose learning --yes
E:/Python310/python.exe "C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts/validate_skill_pack.py" "books/030-通向财务自由之路/dist/pack"
```

- **编译策略**：single（requested auto，single-first-v1；用户目的 learning）；run `run-20261116-214142-503121`。
- **validate 实测**：扫描 14 个 .md（其中 1 个 SKILL.md）；**结果 0 errors, 1 warnings**；warning 为 `[name-dir] name `toward-financial-freedom` 与目录名 `pack` 不一致`——正是样板允许的 1 个 name-dir warning，符合验收标准。
- **dist/pack 产物**：`BUILD_MANIFEST.json` + `SKILL.md` + 9 张能力卡（`references/capabilities/*.md`）+ `references/{capability-index,cheatsheet,glossary,overview}.md`，共 14 文件；manifest published_hashes 14 项、capability_count 9、promoted_count 8、bundle_id `bundle.toward-financial-freedom`。

## 8. 压力测试

- 9 卡 × 8 条 = **72 条**（每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case），JSON 结构校验全过。
- 四类越界（做空/期货/期权、可转债制度、不可证伪/收益保证、历史语境）覆盖 100%。
- 逐卡静态路由核对 **72/72 PASS**（fallback 自测，非真实盲测；需另起独立 sub-agent 回放确认触发精度）。

## 9. 遗留问题

1. **OCR 缺页**：第 74 页（行 2484）无正文，永久缺失；全程标注、不引用、不编造。
2. **数字讹误**：表 14-6 译者注（60.70 vs 69.7，OCR 页 345），原样并列保留、不裁决。
3. **unverifiable 战绩**：全部 R 乘数业绩无样本外验证，统一标注，不得表述为有效战绩或收益证据。
4. **fallback 压力测试**：72 条为静态路由核对，非真实盲测，触发精度待独立会话回放验证。
5. **name-dir warning**：SKILL.md name 与目录名 `pack` 不一致，为 cangjie single 编译的预期行为，样板允许。
6. **compiled 日期**：固定使用 2026-11-16。

---

> 交付完成：六阶段全部落盘，真实编译 + 校验通过（0 error，1 允许 warning），SOP 第五节自查完成。**方法论评估，不构成投资建议。**
