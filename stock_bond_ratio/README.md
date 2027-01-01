# 股债累计收益比 · 大盘估值位置（最小看板）

复刻抖音「估值实验室」视频里的"股债两线一碰就是大底"指标，先跑通口径与历史分位，再决定是否进 TSP 仓位灯。

## 一、指标口径

- **分子**：沪深300全收益指数 `H00300`（分红再投资累计）
- **分母**：中证债券型基金指数 `H11023`（历史长、连续；`930610` 普通债基 2015 年后断续，仅对照，未采用）
- **比值 R = 股票累计 ÷ 债基累计**

> ⚠️ 两条指数基日不同，**R 的绝对值不能当"碰线=1"用**。本脚本一律用**历史分位**判贵贱：
> R 分位越低 → 股票相对债券越便宜 → 越偏底部区域。

## 二、用法

```powershell
# 增量更新：读本地缓存，只补尾部缺失交易日（日常/定时用这个）
python stock_bond_ratio.py

# 或用包装脚本（带日志 raw\update.log，退出码透传）
powershell -NoProfile -ExecutionPolicy Bypass-File .\update.ps1

# 强制全量重拉官网（官网限流 403 时隔一段时间再用）
python stock_bond_ratio.py --refresh
```

- 缓存：`raw/H00300.csv`、`raw/H11023.csv`（按交易日落盘；增量模式只拉尾部年份，不重复打历史）
- 输出：
  - `ratio_report.json` / `ratio_report.md` — 完整结果（人读 + 机器读）
  - `ratio_light.json` — **看板/后端桥只读接口**，schema `stock-bond-ratio-light/v1`
  - `ratio_series.json` — 比值历史序列（日期 + 比值，供后续画曲线）

## 三、灯号口径（对齐现有 position_light）

- 主分位 `pct_main`：优先取**近10年分位**（受基日扭曲小），缺失时退回全样本分位。
- 偏多分 `bull_score = (1 − pct_main) × 100`：股债越便宜（分位越低）→ 分越高 → 越偏多。
- 灯色阈值与现有仓位灯一致：**绿 ≥70**、**黄 50–70**、**红 <50**。
- 方向提醒：这是**中长期估值背景**，便宜后仍可能磨底，灯号不接短线买卖点。

`ratio_light.json` 字段：

| 字段 | 含义 |
|---|---|
| `as_of` | 数据截止交易日 |
| `updated_at` | 脚本运行时间 |
| `ratio` | 当前 R = H00300 / H11023 |
| `pct_main` / `pct_full` / `pct_10y` / `pct_5y` | 各口径升序分位（0~1） |
| `bull_score` | 偏多分 0~100 |
| `light` | `green` / `yellow` / `red` |
| `zone` | 文字判读 |
| `source_ok` | 数据源是否可用 |

## 四、判读阈值（按全样本升序分位）

| 分位区间 | 判读 |
|---|---|
| ≤ 10% | 历史极便宜区（估值底特征） |
| 10% ~ 30% | 偏低估区 |
| 30% ~ 70% | 中性区 |
| 70% ~ 90% | 偏贵区 |
| > 90% | 历史偏贵区 |

## 五、当前结果（截止 2026-12-30）

- 当前 R = **1.7932**
- 全样本分位 **59.6%**　近10年 46.7%　近5年 52.8%
- 距全样本最低点 +135.3%（最低 0.7619，2005-07-11，受基日扭曲，参考意义弱）
- 判读：**中性区**

### 视频历次低点对照（脚本实测分位）

| 低点 | 日期 | 比值 R | 全样本分位 |
|---|---|---|---|
| 2008 全球金融危机底 | 2008-11-04 | 1.0609 | 6.4% |
| 2012-13 磨底段 | 2013-07-09 | 1.2219 | 9.7% |
| 2016 熔断底 | 2016-01-28 | 1.3647 | 17.6% |
| 2019 年初底 | 2019-01-03 | 1.3864 | 18.9% |
| 2022 震荡底 | 2022-10-31 | 1.5690 | 33.8% |

历次底部分位都在 34% 以下；当前 59.6% 不在底部区域。2022 那次分位最高（33.8%），与视频"差 5% 没碰上"一致。

## 六、数据源与已知限制（进看板前必读）

1. **数据源**：中证指数官网公开接口（免费、免 token）。东财历史行情在本机网络断连，腾讯/新浪不收录全收益与债基指数，本地通达信库也无这两个代码——目前只有中证官网一条路。
2. **官网会临时限流 403**：连续请求后可能封一段时间（几十分钟到数小时）。脚本已带退避重试和缓存；线上跑不能每次都打官网，必须先落本地、定时增量更新。
3. **全样本最低值受基日扭曲**：2005 年的 0.76 是两条指数起点差异造成，不代表极端便宜；判断贵贱优先看**近10年 / 近5年分位**。
4. **样本少、后视偏差**：历史只有 5~6 次底部，后续涨幅叠加当时流动性与政策，不能线性外推。
5. **分位低 ≠ 马上涨**（可能磨底两年），分位高 ≠ 马上跌。这是大盘估值大环境参考，**不构成买卖建议**，不替代盈利、情绪、资金面判断。

## 七、定时增量调度（计划任务已注册 · HEDGE 本机）

`update.ps1` 已跑通（退出码 0，日志写 `raw/update.log`）。计划任务 `StockBondRatio_Update` 已在本机注册：工作日 16:30 触发，运行身份 admi / Interactive / Limited，掉线补跑（StartWhenAvailable），时限 10 分钟。已手动触发端到端验收：`LastTaskResult=0`，日志 `update ok`，灯号 JSON 回写正常。

```powershell
# 查看/修改任务
Get-ScheduledTask -TaskName 'StockBondRatio_Update'
# 手动补跑一次
Start-ScheduledTask -TaskName 'StockBondRatio_Update'
```

> 注：指数日线收盘后才定版，16:30 触发；若当天官网 403 限流，脚本保留旧缓存、不写脏数据，下个交易日再补。Python 走绝对路径 `E:\Python310\python.exe`（带 pandas），勿用 PATH 里的 `python`。

## 八、进 TSP 仓位灯的进度

- [x] H00300 / H11023 日线落本地 CSV，脚本支持增量更新。
- [x] 产出只读灯号接口 `ratio_light.json`（schema v1）。
- [x] TSP 后端只读桥已落地并真机验收（见下节）。
- [x] 灯色口径与现有 `position_light` 对齐，只做"大盘估值背景灯"，不接短线买卖点。
- [x] 前端展示：TSP 扩展页 `/ratio-light`（导航名"股债估值"），与仓位灯并列展示，**不并入仓位灯合成分、不触发下单**；已真机验收。
- [x] 前端用 Shadow DOM + 内联手写 CSS，未用 Tailwind `dark:` / `:is()/:where()/:has()`，不踩通达信 CEF81 老坑。
- [x] 改造遵循"先备份、只加不改"，不动 TSP 主程序源码。

## 九、后端只读桥（已落地 · 2027-01-01 验收）

**模块**：`D:\TSP053\_internal\app\custom\ratio_light.py`（新增唯一文件，未改动任何现有模块）。

- **路由**：`GET /api/custom/ratio-light/current`（同源免密，与现有 position-light 同口径）。
- **行为**：只读本地 `ratio_light.json` 透传，不联网、不写账户、不下单；JSON 缺失/解析失败一律返回 `source_ok:false`，不抛 500。
- **路径覆盖**：默认读 `E:\Work Buddy\交易学习\stock_bond_ratio\ratio_light.json`；可在 `data/user_data/extensions/ratio_light/settings.json` 里用 `json_path` 字段覆盖（搬家后只改这个）。
- **验收**：重启 TSP 后实测 `200`，返回 `bull_score=53.3 / light=yellow / zone=中性区 / source_ok=true`；同时抽查 position-light、div-signal、statement-export 现有路由均 `200`，未影响其他扩展。
- **回滚**：删除该 `.py` 后重启 TSP 即恢复；备份件在 `_backup_custom_20270101/ratio_light.py`，目录清单 `custom_dir_list.csv`。
- **边界提醒**：官网 403 限流导致离线脚本未更新时，前端必须区分"数据过期/缺失"，不得拿旧值当当前灯号。
- **升级覆盖风险**：模块位于 `_internal/app/custom/`，TSP 升级/重装理论上可能覆盖；upgrade_guard 升级前会留底 `app/custom` 快照，重装修复时按本备份件放回即可。

## 十、前端扩展页（已落地 · 2027-01-01 验收）

**目录**：`D:\TSP053\data\ext_pages\ratio_light\`（`bundle.js` + `page.json`），导航名"股债估值"，路由 `/ratio-light`。

- **数据链路**：前端同源 `fetch /api/custom/ratio-light/current`，只读 Shadow DOM 渲染，不写账户、不下单、不并入仓位灯合成。
- **真机验收**：导航"股债估值"出现；灯号 53.3 / 黄灯·中性；R=1.7932；近10年 46.7%、全样本 59.6%、近5年 52.8%；"口径说明"弹窗开合正常；无控制台报错。
- **对照回归**：同轮抽查 position-light、div-signal、statement-export 三个现有路由均 `200`，新桥未连累其他扩展。
- **回滚**：删除 `data/ext_pages/ratio_light/` 目录后刷新即撤下前端；后端回滚见第九节。

## 文件

- `stock_bond_ratio.py` — 主脚本（增量取数 + 分位 + 灯号 + 报告）
- `update.ps1` — 定时增量包装（带日志）
- `ratio_light.json` — 看板只读灯号接口（schema v1）
- `ratio_report.json` / `ratio_report.md` — 完整结果
- `ratio_series.json` — 比值历史序列
- `raw/` — 指数日线 CSV 缓存 + 更新日志
- `probe_*.py` — 数据源探测脚本（中间产物，可留可删）
- `_backup_custom_20270101/` — 后端模块备份件 + 接入前目录清单（回滚用）
- TSP 后端桥：`D:\TSP053\_internal\app\custom\ratio_light.py`（见第九节）
