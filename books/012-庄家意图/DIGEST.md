# DIGEST · 012《庄家意图：股市技术图表背后的庄家操盘手法》

> 仓颉六阶段深度精读交付摘要。处理日期 2026-11-23。**方法论评估，不构成投资建议，不得据此实盘。**

## 书目与源文本
- 书名：《庄家意图：股市技术图表背后的庄家操盘手法》，作者**麻道明**，中国经济出版社 2019-03 第1版第1次印刷，ISBN 978-7-5136-5489-0〔OCR识别产物，参数/数字需回查原书核对〕。
- 与 011《庄家克星》**同作者不同书，防串书不混同**；封面「庄家克星麻道明倾心力作」为另一书推荐语、非本书名。
- `source.txt`：736,540 字节 / 11,171 行 / **319 页 OCR**，含 `===== 第N页 =====` 分页标记 319 个。
- **13 处 `[OCR失败]` 页**：第 10/71/100/103/138/156/237/238/246/271/272/288/317 页，无正文文字、不引用、不编造。
- 上游 OCR：`raw/distilled/012庄家意图-OCR-简体.txt`。

## 六阶段产物
| 阶段 | 产物 | 状态 |
|---|---|---|
| 0 | `BOOK_OVERVIEW.md`、`PIPELINE_STATE.md` | ✅ |
| 1 | `candidates/{principles,frameworks,cases,counter-examples,glossary}.md`（**95 条**：原则28/框架18/案例16/反例15/术语18） | ✅ |
| 1.5 | `verified.md`（V1/V2/V3）+ `rejected/`×2（p28 成交量公式、c01 讲故事案例群） | ✅ |
| 1.6 | `destinations.json` ×2（书根 + `.cangjie/capabilities/`），95 条去向全覆盖 | ✅ |
| 2 | `.cangjie/capabilities/verified.yaml` + `cards/`×8（六段+Boundary）+ 2 张 critical_only + source-router | ✅ |
| 3 | `GLOSSARY.md`（18 条）→ `book/glossary.md`、`BOOK_OVERVIEW.md` → `book/overview.md`；0 裸 references/、0 相对链接 | ✅ |
| 4 | `tests/<card>/test-prompts.json` ×8（每卡8条，共**64条**，含4类越界拒绝）+ `tests/test-results.md` | ✅ |
| 5 | `dist/`（single，13 个 md：SKILL + 8 卡 + 章节/术语/速查/索引 + BUILD_MANIFEST）+ `DIGEST.md` | ✅ |

## 8 张能力卡
1. `zhuangjia-intent-framework`（promoted / state-recognition-only）庄家意图总框架 + 高抛低吸/筹码滚动 + 坐庄六阶段
2. `chart-fake-trap-identification`（promoted / state-recognition-only）图可被刻意做假 / 反骗线（假指标/假K线/假波浪/假形态/三脸）
3. `wash-distribution-distinction`（promoted / state-recognition-only）洗盘 vs 出货辨析（11条 + 结束三形式）
4. `rally-rebound-risk-discipline`（promoted / state-recognition-only）拉升真假 + 见顶六法 + 反弹高风险纪律
5. `build-tryout-detection`（promoted / stock-only）建仓/试盘阶段识别（公式仅史料）
6. `system-unfalsifiability-review`（**critical_only**）体系不可证伪审查（悟性兜底/0统计/事后叙述/自相矛盾）
7. `institution-illegal-boundary-audit`（**critical_only**）制度违法层冲突审查（坐庄/对敲/配资/可转债平移）
8. `source-router`（router / critical_only）来源路由入口（制度违法层史料/散户出招史料/私有术语/13处OCR失败页说明/全局边界注脚）

## 编译与校验
- 命令：`cangjie.py compile --bundle books/012-庄家意图/.cangjie/capabilities --out books/012-庄家意图/dist --output auto --purpose learning --yes` → `single`（learning 目的），产物直接在 `dist/` 根。
- `validate_skill_pack.py books/012-庄家意图/dist` → **0 errors / 1 warning**（`name-dir`：`zhuangjiayitu` ≠ 目录名 `dist`，按口径可接受），退出码 0。
- `verified.yaml` 纯数字字段已加引号；YAML `safe_load` 通过（8 capabilities / 8 modules）。

## 特殊处理
- **制度与违法层全面 `not_applicable`（禁止生成任何具体指令）**：坐庄/对敲（41）/对倒（42）/内幕（5）/财务造假/散布假消息/配资（2）/公关/化整为零规避监管/温州帮操盘模式，仅作史料、挂 source-router 不失联。
- **含买卖点的散户出招 16 招**：买卖点/高位卖点/挂单技巧/止损价位 `not_applicable`，仅保留状态识别/纪律内核晋级。
- **思想/风险识别层晋级**：高抛低吸、图可被做假、洗盘出货辨析、反弹高风险纪律等 → 5 张 state-recognition-only / stock-only 卡，绝不落买卖点。
- **2 张 critical_only 审查卡**：不可证伪审查（悟性兜底）+ 制度违法层审查（合规冲突）。
- **冲突只增不改、并列登记、不裁决**：与 011 同作者不同书防串书；与 089 主力叙事立场不同；与 082 制度层不同（082 期货做空期权用户禁做但保留，012 操纵市场用户禁做且违法）。
- **股票判据不可平移可转债**：本书可转债/溢价率/强赎/下修/回售 0 命中（ce14 铁证）。
- **统计核对**：回测/样本/胜率/失败率/净值曲线 0 命中；「统计」11 处多为口语引用；案例全为事后叙述与个股故事、无对账 → `unverifiable`。
- **不可证伪自白**：作者后记自承「结果是否正确完全在于个人的悟性」「意图难事先掌握」（OCR 页 11135–11138）。

## 遗留
- 阶段 4 为静态路由核对（无独立盲测 sub-agent），64 条用例需另起独立会话回放验证。
- 第 10 页 `[OCR失败]` 为目录缺页段（招数9–13/第六章/第七章前半目录），正文对应页（OCR 页 217–292）完整、不影响提取；其余 12 处多为个股 K 线图例插页，未引用、未编造。
- validate 的 1 个 `name-dir` warning 为 single 产物目录名 `dist` 与 `entry.name=zhuangjiayitu` 不一致所致，按口径可接受、不影响 0 error。
- 未 git commit（主代理统一提交）；未动其它书目录；未覆盖 `source.txt` / `.cangjie/chunks` / `.cangjie/index` 既有缓存。

> 本摘要为方法论评估，不构成投资建议，不得据此实盘。
