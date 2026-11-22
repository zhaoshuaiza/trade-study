# 全库六阶段深度精读 · 统一规格（158 本）

> 用户 2026-11-22 拍板：「新增精读页，仓颉六阶段深度 全部书精读」。
> 权威规则源 `CLAUDE.md`；流程 SOP `CANGJIE_SOP.md`；样板 `books/082-jinrongjiaoyixue/`。

## 一、任务定义

对 `raw/distilled/_full_deepread_manifest.json` 登记的 158 本全文，逐一做**仓颉六阶段深度精读**，产物分两处（均为新增，不覆盖既有）：

1. **`books/{slug}/`** —— 六阶段完整产物（若该目录已有 `dist/`，视为已完成，跳过不重做，仅补第②项）。
2. **`wiki/deep-read/{书名}.md`** —— ⭐ 本轮新增的「精读页」（每本一页，六阶段成果的 wiki 入口，汇总能力卡/术语/审查/边界）。

## 二、硬规则（不可违反）

1. **只增不改**：只新建自己的 `books/{slug}/` 内文件 + 自己的 `wiki/deep-read/{书名}.md`。不改任何既有 wiki 页、不碰 index/hot/log/台账、不碰 raw/、不碰其它书目录、不 git commit。
2. **源文本是 OCR/直抽产物**：`===== 第N页 =====` 为分页标记；`[OCR失败]` 页如实标注、不引用不编造。精确数字/日期/公式/ISBN 加 `〔OCR识别产物，参数/数字需回查原书核对〕`（直抽本标 `〔直抽文本，需回查原书核对〕`）。引用写「OCR 页 N」/「全文第 N 页」。
3. **参数原封不动**：周期/比例/阈值/价格照抄，不优化不换算。
4. **交易约束**：主做可转债+股票A股单边；不做空/期货/期权/保证金/T+0高频。书中相关制度层一律 `not_applicable`、保留作史料不删、禁生成交易指令。思想层（概率/纪律/资金管理保守性）可晋级。股票判据不平移可转债。
5. **冲突只增不改、并列不裁决**；数据性质分开（回测/模拟盘/实盘自报/事后图述）；战绩无样本/区间/对账标 unverifiable。
6. **免责**：全部产物「方法论评估，不构成投资建议」；不给买卖点/个股推荐/收益承诺。
7. **两库分工**：只提交易方法论；纯人生哲学/职场/文学内容在 overview 注明排除、不建卡。
8. **断点续跑**：每阶段完成立即落盘，不攒批。开工先读 `books/{slug}/PIPELINE_STATE.md`，已打勾阶段不重做、不覆盖。

## 三、六阶段产物清单（照 082 样板）

| 阶段 | 产物 |
|---|---|
| 0 整书理解 | `BOOK_OVERVIEW.md`（结构/Thesis/术语/边界/批判证据/提取重点）、`PIPELINE_STATE.md`（阶段表+源文本事实+路由） |
| 1 并行提取 | `candidates/{principles,frameworks,cases,counter-examples,glossary}.md`，每条标 layer + applicability |
| 1.5 三重验证 | `verified.md`（V1/V2/V3）+ `rejected/` |
| 1.6 晋级门 | `destinations.json` 两份（书根 + `.cangjie/capabilities/`） |
| 2 RIA++ | `.cangjie/capabilities/verified.yaml` + `cards/*.md`（六段+Boundary）+ source-router + ≥1 张 critical_only |
| 3 Zettelkasten | `GLOSSARY.md` → `capabilities/book/glossary.md`；overview → `capabilities/book/overview.md`；0 裸 references/ |
| 4 压力测试 | `tests/<card>/test-prompts.json`（每卡8条，含4类越界拒绝）+ `test-results.md` |
| 5 编译交付 | `dist/pack/` + `DIGEST.md`；validate 0 error |

## 四、精读页 `wiki/deep-read/{书名}.md` 格式（本轮新增核心）

```markdown
---
type: deep-read
status: draft
book_no: "{编号}"
verifiable: {partially-verifiable|unverifiable}
method: cangjie-6stage
source_file: "raw/distilled/{全文文件名}"
pages: {N}
compiled: 2026-11-22
category: {01价值投资|02趋势技术|03游资超短|04基金可转债|05其他}
tags: [...]
---

# {书名} · 六阶段深度精读

> 一句话定位（按 CLAUDE.md 判据：能否落成看盘动作）。

## 出处与源文本
| 项 | 值 |
（原PDF/页数/文字层/全文文本/六阶段产物目录 books/{slug}/）

## 整书理解（阶段0）
- Thesis / 结构骨架 / 作者立场与时代前提 / 数据性质

## 核心能力（阶段2，逐卡摘要）
| 能力ID | 路由 | 一句话 | 可执行判据 | 边界 |
（3-8 张，链 `books/{slug}/.cangjie/capabilities/cards/xxx.md`）

## 可执行判据汇总
（动词+触发条件+出处页码；参数原值+回查标记）

## 反例与审查（阶段1.5/2）
（critical_only 审查卡要点；不可证伪/过度断言/战绩口径；冲突并列不裁决）

## 适用边界与用户约束
（not_applicable 层；股票判据不平移可转债；不做空/期货/期权/保证金/T+0高频）

## 术语（阶段3）
（GLOSSARY 关键术语）

## 来源与声明
回链：[[sources/{既有source页}]]（若存在）——⭐ 用户 2026-11-22 拍板：精读页**回链现有 sources 页**（存在才链），但**不修改现有页内容**（只增不改）
六阶段产物：`books/{slug}/`
> 本页为方法论评估，不构成投资建议，不得据此实盘。
```

## 五、编译命令

```bash
E:/Python310/python.exe "C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts/cangjie.py" compile \
  --bundle "books/{slug}/.cangjie/capabilities" --out "books/{slug}/dist" \
  --output auto --purpose learning --yes
E:/Python310/python.exe "C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts/validate_skill_pack.py" "books/{slug}/dist/pack"
```
目标 0 error（允许 1 name-dir warning）。`verified.yaml` 纯数字字段加引号。

## 六、验收

- `wiki/deep-read/{书名}.md` 存在、frontmatter 全、免责声明、双链无死链。
- 六阶段产物齐全（若无既有 dist）：BOOK_OVERVIEW/PIPELINE_STATE/verified.md/cards/tests/dist/DIGEST。
- validate 0 error。
- `find books/{slug} -type f` 与阶段表一致。
- 不碰受保护文件。
