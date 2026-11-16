# DIGEST · 031《市场奇才——顶级交易员的经验》

> 仓颉六阶段深度蒸馏交付摘要。处理日期：**2026-11-16**。
> 来源：`books/031-市场奇才/source.txt`（205,556 字节 / 3,520 行 / 145 页 OCR）。
> **方法论评估，不构成投资建议。**

## 书目
- 书名：市场奇才——顶级交易员的经验
- 作者：杰克·D. 施瓦格（Jack D. Schwager），陈佶译
- 出版：上海财经大学出版社，2018-05；ISBN 978-7-5642-3029-6；115 千字
- 定位：顶级交易员访谈精要集 / 交易心理与纪律经验谈 / 认识论启发读物
- **非**统计著作、**非**可复现系统、**非**交易技术手册。作者前言明确「不打算介绍如何进行交易，也不提供如何赚财富的建议」（OCR 页 16）。

## 六阶段结果
| 阶段 | 结果 | 关键产物 |
|---|---|---|
| 0 整书理解 | ✅ | `BOOK_OVERVIEW.md`（145 页全量通读 + 6 组骨架 + 12 术语 + 4 类批判 + 质量门） |
| 1 并行提取 | ✅ | `candidates/*.md`（框架 16 / 原则 26 / 案例 18 / 反例 16 / 术语 14 = 90 条 + 8 制度层登记） |
| 1.5 三重验证 | ✅ | `verified.md`（90 条 V1/V2/V3）+ `rejected/` 4 条 |
| 1.6 晋级门 | ✅ | `destinations.json` ×2（10 模块 / 98 去向 / 4 rejected 登记） |
| 2 RIA++ 能力卡 | ✅ | `.cangjie/capabilities/verified.yaml`（10 caps / 9 promoted + 1 router）+ `cards/` 10 张 |
| 3 Zettelkasten | ✅ | `GLOSSARY.md` → `book/glossary.md`、`BOOK_OVERVIEW.md` → `book/overview.md` |
| 4 压力测试 | ✅ | `tests/<card>/test-prompts.json` 10 套 ×8 条（80 条）+ `tests/test-results.md`（静态核对 fallback） |
| 5 编译交付 | ✅ | `dist/pack`（single）+ 本 `DIGEST.md`，compile + validate 通过 |

## 能力包
- `bundle_id`：`bundle.shichangqicai`；`schema_version: 1`；晋级预算 10；**9 promoted + 1 router**。
- 10 能力 slugs：`risk-first-discipline`、`loss-acceptance-probability`、`patience-inaction`、`flexibility-market-response`、`trader-mindset-discipline`、`error-journal-review`、`personal-edge-method`（以上 9 张 promoted）+ `system-overclaim-review`、`institution-boundary-audit`（2 张 `critical_only` 审查卡）+ `source-router`（来源路由入口）。
- 全部卡 `state-recognition-only` / `critical_only`：仅状态识别 / 自检 / 纪律 / 认识论审查，**0 买卖点、0 标的推荐、0 收益承诺**；`no_trading_advice: true` + `no_live_order_generation: true`。

## 编译与验收（实测）
```
compile  → single 产物发布 dist/pack (run-20261116-214405-c8c9e9)
validate → 结果: 0 errors, 1 warnings
warning  → [name-dir] name `shichangqicai` 与目录名 `pack` 不一致（预期，可接受）
```
- `dist/pack/BUILD_MANIFEST.json` 存在；variant=single；capability_count=10 / promoted_count=9；15 个 `.md`（1 SKILL.md + 10 卡 + index/cheatsheet/glossary/overview）。

## 特殊处理（本书口径）
- **制度层全面 `not_applicable`**：期权 121 / 做空 34 / 期货 29 / 对冲 9 / 杠杆 8 / 套利 6 / 保证金 1 → 全部降级 `status: reference` 挂 `source-router`，仅作史料；**禁生成任何期货/做空/期权/保证金/双向/T+0 高频具体交易指令**（写入 `out_of_scope` / `stop_conditions` 与每卡 Boundary）。期权附录（OCR 页 142–145）仅史料。
- **自报战绩 `unverifiable`**：琼斯 62%/三位数、布莱克 45%/65 连正、柯夫纳 87%、索普 19.1%、德鲁肯米勒近 30%、格林布拉特 50%、SAC 63% 等全为访谈自报，无审计/样本/对账；全书 0 回测 / 0 样本量 / 0 显著性 / 0 净值曲线。
- **`critical_only` 审查卡** 2 张：不可证伪话术（自信即成功 / 直觉=潜意识经验 / 好交易毫不费力 / 找到适合个性就能成功）与制度前提冲突。
- **冲突并列登记、不裁决**：技术分析 vs 基本面、集中重仓 vs 保守控仓、严守纪律 vs 与时俱进、止损 vs 期权替代止损、逆势加仓 vs 反趋势论；依据 CLAUDE.md 4.3，不选出最优。
- **股票判据不可平移可转债**：可转债 T+0 / 20%-30% 临停 / 强赎 / 下修 / 回售 / 转股溢价率 / 存续期差异；本书品种制度词 0 命中，参数原封照抄仅作史料、不迁移。
- **来源路由 reference 史料 8 条**：p-i1~4、g-i1~4，不进 `rejected/`、不失联。

## OCR 缺页（未编造）
- 19 页 `[OCR失败]`：**11、12、14、21、22、23、24、25、27、28、29、34、35、36、52、62、77、78、105**。全程不引用、不补全。
- 第二章「什么不重要」主体因第 27–29 页连续失败缺失，仅第 26 页罗杰斯片段可见；不据此建卡。

## 遗留
- 阶段 4 为**静态路由核对**（本环境无独立盲测 sub-agent），可信度低于独立盲测；如具备条件应补做独立应答测试。
- validate 的 1 个 `name-dir` warning 按 team-lead 口径可接受，不影响 0 error。
- 19 个 OCR 失败页若将来补齐需重新核对；第二章缺失内容不补全。
- 本批次不执行 `git commit`，由主代理统一提交。
