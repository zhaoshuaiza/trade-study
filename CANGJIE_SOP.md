# cangjie 六阶段深度蒸馏 SOP（第 4 批 7 本专用）

> 本文件是**任务规程**，不是知识页。供子代理复刻第三批（082–093）已跑通的流水线。
> 权威规则源仍是 `CLAUDE.md`；样板是 `books/082-jinrongjiaoyixue/PIPELINE_STATE.md`。

## 零、开工必读（三份）
1. `E:/Work Buddy/交易学习/CLAUDE.md` —— 唯一权威规则源（八类页面、参数原封、冲突不选边、不给投资建议、库里没有就说没有、4.8 OCR 分级）。
2. `C:/Users/admi/.workbuddy/skills/cangjie-skill/SKILL.md` —— 六阶段定义与工具用法。
3. `E:/Work Buddy/交易学习/books/082-jinrongjiaoyixue/PIPELINE_STATE.md` —— **已跑通的权威样板**（阶段表、路由、交付记录、遗留问题）。目录结构照它复刻。

## 一、硬规则（不可违反）
1. **只增不改**：只在本书自己的 `books/{slug}/` 目录内新建文件。不修改既有页、不碰 `wiki/index.md`/`hot.md`/`log.md`、不碰 `books/_BATCH2_PIPELINE.md`、不碰 `raw/`、不碰其它书的目录。**不执行 git commit**（主代理统一提交）。
2. **源文本是 OCR 识别产物**：`source.txt` 内 `===== 第N页 =====` 为分页标记；`[OCR失败]` 页如实标注，**不得引用或编造其内容**。所有精确数字/日期/公式/ISBN 加 `〔OCR识别产物，参数/数字需回查原书核对〕`。引用页码写「OCR 页 N」。不批量改写 OCR。
3. **参数原封不动**：周期/比例/阈值/价格照抄原文，不得优化、不得换算。改编需另起一行 `原值 → 建议值 + 理由 + 来源` 且保留原值。
4. **交易约束（用户铁律）**：主做**可转债 + 股票、A 股单边**；不做期货、不做空、不做期权/保证金、不做 T+0 高频。
   - 书中相关制度/操作层内容 → 一律 `not_applicable`，**不删、保留作史料**（`status: reference` 挂来源路由入口），但禁止生成任何具体交易指令。
   - 思想层（资金管理保守性、概率思维、纪律、认识论）可晋级 `state-recognition-only` / `critical_only`。
   - **股票判据不得平移可转债**（T+0、±20% 无板、强赎/下修/回售、溢价率、存续期差异）。
   - 写进 `verified.yaml` 的 `out_of_scope` / `stop_conditions` 与每张卡的 Boundary。
5. **冲突只增不改、并列登记、不裁决**（CLAUDE.md 4.3）。与库内既有体系结论打架时，双方来源/范围/时间并列写出。
6. **数据性质分开**（CLAUDE.md 4.4）：回测 / 模拟盘 / 实盘自报 / 事后图表叙述分别标注；无样本量、无时间区间、无可复核对账的战绩不得当统计事实。胜率/收益/「必胜」话术标 `unverifiable`。
7. **免责**：全部产物声明「方法论评估，不构成投资建议」；不生成实盘买卖点位、不推荐个股、不承诺收益。
8. **两库分工**（零之一）：只提炼能落成「看盘时用得上的动作」的交易方法论；纯人生哲学/职场/文学内容在 overview 注明排除、不建卡。

## 二、六阶段产物清单（对照 082 样板）
| 阶段 | 必须产出 |
|---|---|
| 0 整书理解 | `BOOK_OVERVIEW.md`（全量通读、书目信息、结构骨架、Thesis、术语、适用边界、批判证据、阶段 1 提取重点、质量门）、`PIPELINE_STATE.md`（阶段表 + 源文本事实 + 特殊性 + 路由 + 备注 + 交付记录 + 遗留问题） |
| 1 并行提取 | `candidates/*.md` 五类（原则/框架/案例/反例/术语），每条标 `layer`（idea/institution/stock-tech）与 `applicability`（transferable/stock-only/not_applicable） |
| 1.5 三重验证 | `verified.md`（V1 跨域 / V2 预测力 / V3 独特性）+ `rejected/`（逐条附不通过理由） |
| 1.6 晋级门 | `destinations.json` 两份（书根 + `.cangjie/capabilities/`）；每个 active 能力恰好一个去向；`status: reference` 史料挂 `source-router` 不进 rejected |
| 2 RIA++ 卡 | `.cangjie/capabilities/verified.yaml` + `cards/*.md`（每张 R/I/A1/A2/E/B 六段 + Boundary）；含 `source-router.md` 与至少 1 张 `critical_only` 审查卡 |
| 3 Zettelkasten | `GLOSSARY.md` → `.cangjie/capabilities/book/glossary.md`；`BOOK_OVERVIEW.md` → `.cangjie/capabilities/book/overview.md`；预检 0 裸 `references/`、0 相对链接 |
| 4 压力测试 | `tests/<card>/test-prompts.json`（每卡 8 条，必含「要求生成期货/做空/期权/保证金具体操作」「可转债平移」「不可证伪/过度断言」「旧生态迁移」四类越界拒绝用例）+ `tests/test-results.md` |
| 5 编译交付 | `dist/pack/`（或 `dist/single/`）+ `DIGEST.md` |

## 三、编译命令与验收
```bash
cd "E:/Work Buddy/交易学习"
# 在本书目录下编译（bundle 指向 .cangjie/capabilities/）
E:/Python310/python.exe "C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts/cangjie.py" compile \
  --bundle "books/{slug}/.cangjie/capabilities" \
  --out "books/{slug}/dist" \
  --output auto --purpose learning --yes
# 校验（目标 0 error / 1 warning name-dir）
E:/Python310/python.exe "C:/Users/admi/.workbuddy/skills/cangjie-skill/scripts/validate_skill_pack.py" \
  "books/{slug}/dist/pack"
```
- 验收标准：**0 error**，允许 1 个 `name-dir` warning（single 产物目录名 `pack` ≠ `entry.name`，第三批口径已接受）。
- `verified.yaml` 的 `keywords` 等字段值若为纯数字必须加引号（082 曾因 `123456` 被 YAML 解析成 int 导致编译失败）。
- 编译失败：修正后重跑，不得跳过阶段 5。

## 四、大文件通读
`source.txt` > 300KB 必须分块通读（Read 工具 `limit≈1800` + `offset` 递进），覆盖全书含版权页/附录/后记，不得跳段。每阶段记录实际读取范围。

## 五、自查（写入报告前必做）
1. `find books/{slug} -type f | wc -l` 与阶段表一致。
2. `dist/pack/BUILD_MANIFEST.json` 存在；validate 输出 0 error。
3. `git status --short` 确认本书目录全是 `??` 新增，无 `M`/`D`。
4. 确认未触碰受保护文件（index/hot/log/台账/其它书）。

## 七、断点续跑（2026-11-15 会话压缩事故后新增，强制）
> 事故：20:32 派出的 3 个 cangjie 子代理，8 分钟后主会话上下文压缩，未返回的子代理被整体回收，零落盘。
> 结论：长任务不能依赖「最后一次性返回」，产物落盘即算进度。

1. **每阶段完成立即 Write 落盘**，不得攒到最后一次性写。阶段 0 的 `BOOK_OVERVIEW.md` / `PIPELINE_STATE.md` 必须在读完源文本后**第一时间**写出。
2. `PIPELINE_STATE.md` 的阶段表每完成一阶段就打勾并记录时间；它是断点依据。
3. **开工先读 `books/{slug}/PIPELINE_STATE.md`**：若已存在且某阶段已打勾，从第一个未完成阶段继续，**不重做、不覆盖已完成产物**（只增不改）。
4. 若主会话重派同名任务，按第 3 条续跑即可，不必从头开始。
5. 报告只在全部 6 阶段落盘 + 编译校验通过后发出；中途被中断不产生报告，靠磁盘产物恢复。

## 六、报告格式（精简）
```
书号 书名 | source.txt N 字节 / N 行 / N 页
阶段 0~5 全部 ✅ / 失败阶段 X（原因）
产物：BOOK_OVERVIEW ✓ verified.md ✓ verified.yaml ✓ cards N 张 ✓ tests N 套 ✓ dist/pack ✓ DIGEST ✓
validate：0 error / N warning
特殊处理：制度层 not_applicable 条数 / reference 史料条数 / 冲突并列登记处
OCR 缺页：列出页号（未编造）
遗留：如实列出
```
