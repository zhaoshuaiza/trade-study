# DIGEST_ocr.md — 042《量柱擒涨停》路线B（OCR 全量重提取）交付摘要

> 生成日期：2026-11-20 · cangjie-skill RIA-TV++ v2.5 · bundle_id `bundle.liangzhu.ocr`
> **本包全部输出为方法论评估 / 状态识别 / 自检 / 纪律 / 批判性研究，不构成投资建议，不得据此实盘。**

## 一、书目与源

| 项 | 值 |
|---|---|
| 书号/标题 | 042《量柱擒涨停》（股市天经之一·全新彩印版） |
| 作者 | 黑马王子 |
| source | `books/042-liangzhu/source.txt` — 476218 字节 / 9376 行 / 292 页 OCR |
| 分页标记 | `=== 第N页 ===`（292 个，与印刷页码不一致） |
| [OCR失败] 页 | 无 |
| 阅读范围 | 全量分块通读 1–9376 行 / OCR 页 1–292（8 块：1800/1100×7） |

## 二、阶段执行结果（全 6 阶段完成）

| 阶段 | 状态 | 产物 |
|---|---|---|
| 0 整书理解 | ✅ | BOOK_OVERVIEW.md（结构骨架 + 四步分析 + 批判证据 + 适用边界） |
| 1 并行提取 | ✅ | candidates/ 五类，95 条（15f+18p+15c+15ce+32g） |
| 1.5 三重验证 | ✅ | verified.md（V1/V2/V3，8 模块）+ rejected/ 3 份 |
| 1.6 晋级门 | ✅ | 两份 destinations.json（7 promoted + 1 router + 2 rejected） |
| 2 RIA++ 能力卡 | ✅ | verified.yaml（8 能力）+ cards/ 8 张六段卡（含 2 张 critical_only）+ source-router |
| 3 Zettelkasten | ✅ | GLOSSARY.md 32 条 + book/glossary.md + book/overview.md（0 裸 references） |
| 4 压力测试 | ✅ | 8 卡 × 8 条 = 64 条 test-prompts.json + test-results.md（四类越界 8/8） |
| 5 编译交付 | ✅ | dist/pack_ocr/（22 文件）+ 本 DIGEST_ocr.md |

## 三、编译产物

- **产物包**：`books/042-liangzhu/dist/pack_ocr/`（pack 变体：1 路由入口 `liangzhu-ocr` + 7 晋级 Skill + 8 张内部能力卡 = 8 可发现入口，符合预算 8）
- **validate 结果**：`0 errors, 0 warnings`（优于目标 0 error / 允许 1 name-dir warning）
- **编译命令**：`cangjie.py compile --bundle .cangjie/capabilities --out <tmp> --output pack --purpose learning --yes`，产物复制为 `dist/pack_ocr/`
- **路线隔离**：路线A `dist/pack_wiki/`（47 文件）全程未改动，与 `dist/pack_ocr/` 并列共存

## 四、8 项能力（7 promoted + 1 router）

| capability_id | 名称 | scope | critical_only |
|---|---|---|---|
| liang-price-epistemology | 量价认识论（量柱温度计+三先规律） | state-recognition-only | 否 |
| volume-pattern-recognition | 六元素+王牌柱三级的 A 股形态识别 | stock-only | 否 |
| gold-layer-structure | 黄金六层面结构观察 | stock-only | 否 |
| concave-gold-key-level | 凹口/通道关键位观察 | stock-only | 否 |
| discipline-epistemology | 纪律与反神秘化自检 | state-recognition-only | 否 |
| **system-overclaim-review** | 体系过度断言/不可证伪审查 | critical_only | **是** |
| **user-boundary-audit** | 用户能力圈边界审查 | critical_only | **是** |
| source-router | 来源路由入口（8 条 reference 史料） | critical_only | 是（router） |

## 五、特殊处理

- **not_applicable / reference（仅史料，挂 source-router，不进 rejected）**：战绩数字（c02/c03/c04）、盘中即时超短（f14/c12 嚼夹盯/一笔资金俩涨停）、期货广告页眉与有效杠杆/双向胜阴（g32）、盘口三波形（g28）、三维互动姊妹篇（g31）。按 03b 硬规则不删不失联。
- **冲突并列登记不裁决**：战绩口径 49.08%/49.30%/54.09%/68.49%（ce01）；平量阈值 ≤5%（第4讲）/≤3%（第9讲）（ce13）；p15「成绩不代表未来」与正文战绩自夸的内部张力。均只增不改、并列登记。
- **unverifiable（无样本量/胜率，战绩自报）**：15 条案例（c01–c15）全部事后图表叙述/论坛自报、无对账单；测幅公式（×1.382/×1.618/×2、误差 0.016%）无样本外检验。
- **critical_only 审查卡**：system-overclaim-review（庄家叙事不可证伪 + 战绩口径矛盾 + 0 回测/精确测幅/目标改口径/程序不可捕捉）、user-boundary-audit（期货广告误判 + 超短越界 + 可转债平移）。M6/M7 原为两卡，按软预算合并审查线，最终 7 promoted + 1 router。
- **股票判据不可平移可转债**：写入 verified.yaml 的 out_of_scope/stop_conditions 与全部 8 张卡 B 段全局边界；本书可转债 0 命中。

## 六、OCR 质量治理

- 精确数字/日期/公式/阈值/页码统一标注「OCR识别产物，参数需回查原书核对」。
- 错字「现场直憨」→「现场直憋」标注待回查原书，不直接改写。
- 期货词频 539 中 538 为书商广告页眉（www7help.net）、正文期货内容 0；「杠杆」3 次为黄金线比喻、「双向」8 次为量价术语——均防误判为交易制度。
- 无 [OCR失败] 页；不批量改写 OCR、不替作者补全。

## 七、遗留

- 路线A/路线B 交叉验证（差异记 `wiki/comparisons/`）未在本任务执行，由 team-lead 在两路线都完成后统一安排。
- 压力测试为静态设计核查（64 条结构合规、四类越界 8/8 覆盖）；真实模型触发率需在部署环境用 run_trigger_evals.py 复测。
- OCR 精确数字、错字（现场直憨/直憋）、出版信息待回查原书核对后人工升级。

> 方法论评估，不构成投资建议。
