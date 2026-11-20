# PIPELINE_STATE — 042《量柱擒涨停》

> cangjie-skill RIA-TV++ v2.5 流水线状态文件。中断后从此续跑，不要从头重来。
> **2026-10-27 更新：用户决定两条路线并行，都做。**

## 元信息
- **slug**: 042-liangzhu
- **标题**: 量柱擒涨停（股市天经之一·全新彩印版）
- **作者**: 黑马王子
- **源文件**: `raw/distilled/md阅读版/量柱擒涨停-OCR-简体.md`（已剥 YAML 头 → `books/042-liangzhu/source.txt`，187,313 字符）
- **原始 PDF**: `E:/笔记Obsidian/电子书/黑马王子系列/股市天经之一 量柱擒涨停 全新彩印版(高清).pdf`（292 页，彩印扫描）
- **文本类型**: OCR 识别稿（有错字/广告段；正文前有多页读者诗词与期货开户广告，提取阶段自然过滤）
- **使用目的**: 接入交易学习工作流 + 跨书组合 → **pack**（与 032 同构）

---

## ⚠️ 双路线并行计划（2026-10-27 用户拍板）

> **两条路线都做，互不替代，最终交叉验证。**

### 路线 A — 复用 wiki 已有内容包装成 Skill 包

| 项 | 说明 |
|---|---|
| **输入** | `wiki/sources/量柱擒涨停.md` + 30+ 个 verified concept 页 + entities/syntheses/claims/comparisons |
| **做什么** | 不重新提取知识，把已验证的 wiki 页**包装成可调用 Skill**：触发路由（什么时候用量柱判据）+ A2 边界（什么情况下失效）+ 压力测试（极端行情下判据是否成立） |
| **产出** | `dist/pack_wiki/`（Skill 包，与 032 的 dist/pack 同构）+ DIGEST_wiki.md |
| **优势** | 快（不重读 18 万字 OCR）、基于已验证内容、与 wiki 双链天然一致 |
| **风险** | wiki 可能遗漏 OCR 原文里的判据（毕竟是轻量管线产物，不是全量提取） |
| **对应阶段** | 跳过 0/1/1.5，直接从 1.6 晋级门开始，把 wiki 页映射成能力卡 |

### 路线 B — 从 OCR 原文全量重提取

| 项 | 说明 |
|---|---|
| **输入** | `books/042-liangzhu/source.txt`（187,313 字符 OCR 稿） |
| **做什么** | 走完整 cangjie RIA 流水线：整书理解 → 五类提取 → 三重验证 → 晋级门 → 能力卡 → 术语表 → 压力测试 → 编译交付 |
| **产出** | `candidates/`（framework/principle/case/counter-example/glossary）+ `verified.md` + `dist/pack_ocr/` + DIGEST_ocr.md |
| **优势** | 完整覆盖原文、独立于 wiki 管线、能发现 wiki 遗漏的判据 |
| **风险** | 慢（18万字 OCR 稿，需分批读）、可能重复已有内容、OCR 错字需人工校对 |
| **对应阶段** | 从阶段 0 开始走完整流水线 |

### 两条路线的交叉验证

| 对比点 | 路线A（wiki包装） | 路线B（OCR重提取） |
|---|---|---|
| 判据数量 | 以 wiki 已有为准（30+ 页） | 以原文全量提取为准 |
| 差异点 | wiki 有但 OCR 没提到 → 可能是 wiki 过度解读 | OCR 有但 wiki 没收录 → wiki 遗漏，需补建 concept 页 |
| **差异处理** | 差异统一记录到 `wiki/comparisons/量柱体系·wiki与OCR交叉验证.md`，不自行覆盖，等用户裁决 | 同左 |

---

## 库内已有内容清单（路线A的输入，2026-10-24 核查）

- **source 页**：`wiki/sources/量柱擒涨停.md`（172 行，status: verified，176,261 字）
- **concept 页**（30+ 页，均已 verified、带原文引用与可执行判据）：
  量柱三先规律、量柱六元素、黄金柱、王牌柱三级、倍量伸缩、凹底淘金、假阳真阴、双阴出货、长腿踩线、精准线、灯塔线、峰谷线、平衡线、斜衡线、太极线、谷底线、黄金线/梯/道/十字架/劫、黄金六层面、涨停基因、百日低量与百日低量群、一剑封喉、现场直憨、真底真顶与量线七元素、量线系统、涨停密码·牛股三绝与涨停板基因
- **entities**：黑马王子
- **syntheses**：`量柱体系在可转债上的适用性.md`、`转债量柱实证验证框架.md`
- **claims/comparisons**：五条跨体系判据能否带来超额、牛股三绝能否预测上涨、缩量三一二一能否预报批量涨停、离场理由分歧
- 全库 **195 个 wiki 页**引用「量柱/量线/黑马王子」

---

## 阶段进度

| 阶段 | 路线A（wiki包装） | 路线B（OCR重提取） |
|---|---|---|
| 0 整书理解 | ⏭ 跳过（wiki已有37 verified页） | ✅ 2026-11-20（BOOK_OVERVIEW.md，全量通读292页/9376行） |
| 1 并行提取 | ⏭ 跳过（wiki已有） | ✅ 2026-11-20（candidates/ 五类，95条=15f+18p+15c+15ce+32g，全量292页） |
| 1.5 三重验证 | ⏭ 跳过（wiki已verified） | ✅ 2026-11-20（verified.md V1/V2/V3，8模块=7promoted+1router；rejected/ 3份） |
| 1.6 晋级门 | ✅ 2026-11-20（capability-destinations.json：2 promoted + 35 served_by） | ✅ 2026-11-20（两份 destinations.json，95候选=7promoted+1router+2rejected，8模块） |
| 2 RIA++ 能力卡 | ✅ 2026-11-20（37张完整卡=34 verified+3 draft，每卡路由/A2/压力三要素齐全） | ✅ 2026-11-20（verified.yaml 8能力=7promoted+1router + cards/ 8张六段卡 + 2张critical_only审查卡） |
| 3 Zettelkasten | ✅ 2026-11-20（liangzhu/references/{overview,glossary,cheatsheet,capability-index}.md） | ✅ 2026-11-20（GLOSSARY.md 32条 + book/glossary.md + book/overview.md，0裸references） |
| 4 压力测试 | ✅ 2026-11-20（37卡压力测试内嵌于各卡 + 极端行情边界） | ✅ 2026-11-20（8卡×8条=64条 test-prompts.json + test-results.md，四类越界8/8覆盖） |
| 5 编译交付 | ✅ 2026-11-20（dist/pack_wiki/ 47文件，validate 0 errors/0 warnings；DIGEST_wiki.md） | ✅ 2026-11-20（dist/pack_ocr/ 22文件，pack变体8入口，validate 0 errors/0 warnings；DIGEST_ocr.md） |
| 交叉验证 | ✅ 2026-11-20（`wiki/comparisons/量柱体系·wiki与OCR交叉验证.md`：共同核心9/A有B无27/B有A无37/冲突并列8，全部不裁决） | 同左 |

## 交付记录（2026-11-20 双路线全收官）

- 路线A：`dist/pack_wiki/` 47文件（37卡）、validate 0 error / 0 warning。
- 路线B：`dist/pack_ocr/` 22文件（8入口）、validate 0 error / 0 warning；六阶段中间产物齐全（BOOK_OVERVIEW / candidates95 / verified / rejected3 / destinations×2 / verified.yaml / cards8 / GLOSSARY32 / tests64）。
- 交叉验证：`wiki/comparisons/量柱体系·wiki与OCR交叉验证.md`，差异只并列登记、不裁决、等用户拍板。
- 恢复插曲：路线B首次编译 auto 选 single 变体误移 pack_wiki，已从 pre-run 快照完整恢复（47文件逐字节一致），改用显式 `--output pack` 重编；dist/ 下最终仅 pack_wiki + pack_ocr。
- 待用户裁决：8处冲突（战绩49.08/49.30/54.09/68.49、平量阈值≤5%/≤3%、现场直憨→直憋、涨停基因可用转债vs不平移等）——**本轮补建未碰，仍只并列不裁决**。
- ⭐ 2026-11-20 补建执行：用户对「B有A无37条是否补建wiki页」拍板「补建」→已补建36新页（16 concepts + 20 claims，g19黄金仓已存在跳过），规格 `books/042-liangzhu/_补建规格.md`，验收 36/36、免责36/36、双链249处0死链；登记见交叉验证页第八节。

> 路线B（liangzhu-B）阶段0 关键判定：本书为**纯 A 股股票涨停板技术书**，正文 `做空/期权/可转债/融券/保证金/T+0` 全部 0 命中；"期货"539 命中中 538 为书商广告页眉（http://www7help.net），正文期货内容 0。无 `[OCR失败]` 页；无 082 式跨市场制度分流。0 回测/0 样本/0 胜率，战绩口径矛盾（49%–68%）。分页标记 `=== 第N页 ===`（292 个，与印刷页码不一致）。

---

## 备注
- 本书是黑马王子系列的「量柱」总源头，其余 5 本（量线捉涨停/伏击涨停/涨停密码/操盘手记 1-5/系列总览）是其延续，不重复蒸馏。
- B 段须标注适用边界：A 股涨停板制度专属；首版 2009，数据案例时效性按 CLAUDE.md 4.6 处理。
- OCR 稿有错字（如"现场直憨"应为"现场直憋"），路线B提取时需对照原文修正。
