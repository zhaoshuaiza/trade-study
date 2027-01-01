# -*- coding: utf-8 -*-
"""
只读：用 regime_history 日度序列算连续多日梯队/晋级统计与 T->T+1 复盘表。
不联网、不写库，仅输出控制台与 Markdown 报告到项目目录。
口径见报告「口径与边界」。
"""
import duckdb, os, statistics, datetime

RH = r"D:\TSP053\data\regime_history\part.parquet"
REPORT = r"E:\Work Buddy\交易学习\连续复盘_周期统计_本地报告.md"

con = duckdb.connect()
rows = con.execute(f"""
    SELECT date, state, phase, score, limit_up, limit_down, broken_limit,
           max_consecutive, seal_rate, first_board, ge2_count, ge3_count, ge5_count,
           ladder_completeness, promo_pool, promo_rate
    FROM read_parquet('{RH}') ORDER BY date
""").fetchall()
cols = [d[0] for d in con.description]
data = [dict(zip(cols, r)) for r in rows]
print("交易日数:", len(data), "区间:", data[0]["date"], "->", data[-1]["date"])

def pct(x):
    return None if x is None else round(x * 100, 1)

# ---------- 1) 板位晋级率（市场层，相邻两日） ----------
# 1进2 = 今日 ge2_count / 昨日 first_board
# 2进3 = 今日 ge3_count / 昨日 ge2_count
# 3进4 及以上：regime 无 ge4，用 ge5_count 描述高标存活，不单列晋级率
trans = []
for i in range(1, len(data)):
    p, c = data[i-1], data[i]
    def ratio(num, den):
        if not den or den <= 0:
            return None
        return num / den
    trans.append({
        "date": c["date"],
        "r12": ratio(c["ge2_count"], p["first_board"]),
        "r23": ratio(c["ge3_count"], p["ge2_count"]),
        "prev_first": p["first_board"], "prev_ge2": p["ge2_count"],
        "today_ge2": c["ge2_count"], "today_ge3": c["ge3_count"],
        "promo_rate": c["promo_rate"],
        "seal_rate": c["seal_rate"],
        "max_streak": c["max_consecutive"],
        "limit_up": c["limit_up"], "limit_down": c["limit_down"],
        "up": c.get("up_count"), "down": c.get("down_count"),
        "phase": c["phase"], "state": c["state"],
    })

windows = {"近20日": 20, "近60日": 60, "近120日": 120, "近250日": 250, "全史": len(trans)}
def agg(vals):
    v = [x for x in vals if x is not None]
    if not v:
        return {"n": 0}
    v_sorted = sorted(v)
    return {
        "n": len(v),
        "mean": round(statistics.mean(v), 4),
        "median": round(statistics.median(v), 4),
        "min": round(min(v), 4),
        "max": round(max(v), 4),
        "p25": round(v_sorted[int(0.25*(len(v)-1))], 4),
        "p75": round(v_sorted[int(0.75*(len(v)-1))], 4),
    }

print("\n=== 板位晋级率（按窗口，比例） ===")
summary = {}
for wname, w in windows.items():
    seg = trans[-w:] if w < len(trans) else trans
    summary[wname] = {
        "1进2": agg([t["r12"] for t in seg]),
        "2进3": agg([t["r23"] for t in seg]),
        "晋级溢价率": agg([t["promo_rate"] for t in seg]),
        "封板率": agg([t["seal_rate"] for t in seg]),
    }
    print(wname, "天数=", len(seg))
    for k, a in summary[wname].items():
        if a.get("n"):
            print(f"  {k}: 均值 {pct(a['mean'])}% 中位 {pct(a['median'])}% 区间 [{pct(a['min'])}, {pct(a['max'])}] 样本 {a['n']}")

# ---------- 2) 情绪阶段连续段 ----------
runs = []
cur = None
for r in data:
    ph = r["phase"]
    if cur and cur["phase"] == ph:
        cur["len"] += 1
        cur["end"] = r["date"]
    else:
        if cur:
            runs.append(cur)
        cur = {"phase": ph, "len": 1, "start": r["date"], "end": r["date"]}
if cur:
    runs.append(cur)
from collections import defaultdict, Counter
by_phase = defaultdict(list)
for x in runs:
    by_phase[x["phase"]].append(x["len"])
print("\n=== 情绪阶段连续段长度（交易日） ===")
phase_stat = {}
for ph, lens in by_phase.items():
    phase_stat[ph] = {"段数": len(lens), "平均": round(statistics.mean(lens), 2),
                      "最长": max(lens), "中位": round(statistics.median(lens), 2)}
    print(f"  {ph}: 段数 {len(lens)} 平均 {statistics.mean(lens):.2f} 最长 {max(lens)} 中位 {statistics.median(lens):.1f}")

# ---------- 3) 近 20 日 T -> T+1 复盘表 ----------
print("\n=== 近 20 日 T 日环境 -> 次日结果 ===")
recent = trans[-20:]
lines = []
for t in recent:
    print(f"  {t['date']} 阶段 {t['phase']} 最高板 {t['max_streak']} 首板 {t['prev_first']} "
          f"2板 {t['prev_ge2']} 封板率 {pct(t['seal_rate'])}% 晋级溢价 {pct(t['promo_rate'])}% "
          f"| 次日涨停 {t['limit_up']} 跌停 {t['limit_down']} 次日最高板 {t['max_streak']}")

# ---------- 写 Markdown ----------
def md_row(a):
    if not a.get("n"):
        return "| 样本不足 | - | - | - | - |"
    return f"| {a['n']} | {pct(a['mean'])}% | {pct(a['median'])}% | {pct(a['min'])}~{pct(a['max'])}% | {pct(a['p25'])}~{pct(a['p75'])}% |"

ref = {"1进2": "16.5~16.8%", "2进3": "32.0~33.4%", "3进4": "44.0~45.9%", "≥4板": "49.0~50.3%"}
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
with open(REPORT, "w", encoding="utf-8") as f:
    f.write("# 连板梯队 · 连续复盘周期与本地统计\n\n")
    f.write(f"生成时间：{now}　数据区间：{data[0]['date']} ~ {data[-1]['date']}（{len(data)} 个交易日）\n\n")
    f.write("## 一、复盘周期口径（结论）\n\n")
    f.write("- **日复盘**：每个交易日收盘后，按现有梯队卡看当日梯队结构、封板率、晋级溢价、最高板与情绪阶段。\n")
    f.write("- **晋级率统计窗口**：短线情绪一轮约 20 个交易日；平滑对照用近 60 日；分位自校准用近 120 日；长周期/高标用近 250 日。\n")
    f.write("  不用单月样本下结论——板位越高样本越稀疏，5 板以上单月常不足，必须看长窗口。\n")
    f.write("- **晋级定义**：T 日 N 板（收盘封板）→ T+1 仍封板且身位 ≥ N+1；最后一日无次日样本，剔除；一字板/炸板单列，不并入晋级。\n")
    f.write("- **复盘连续性**：把每日 T 日的梯队环境（首板/2板/3板/封板率/完整度/晋级溢价/最高板/阶段）与 T+1 的实际结果（次日涨停、跌停、封板率、晋级率、最高板）排成连续对照，看环境对次日接力的指向。\n\n")
    f.write("## 二、本地统计：各窗口板位晋级率（市场层，日度序列）\n\n")
    f.write("> 外部全史基线（多来源互校，仅供横向参照）：1进2 " + ref["1进2"] + "、2进3 " + ref["2进3"] +
            "、3进4 " + ref["3进4"] + "、≥4板 " + ref["≥4板"] + "。\n\n")
    for wname in windows:
        s = summary[wname]
        f.write(f"### {wname}\n\n")
        f.write("| 指标 | 样本天数 | 均值 | 中位 | 最小~最大 | 25~75 分位 |\n|---|---|---|---|---|---|\n")
        for k in ["1进2", "2进3", "晋级溢价率", "封板率"]:
            f.write(f"| {k} " + md_row(s[k]) + "\n")
        f.write("\n")
    f.write("## 三、情绪阶段连续段长度\n\n")
    f.write("| 阶段 | 段数 | 平均长度(交易日) | 中位 | 最长 |\n|---|---|---|---|---|\n")
    for ph, st in phase_stat.items():
        f.write(f"| {ph} | {st['段数']} | {st['平均']} | {st['中位']} | {st['最长']} |\n")
    f.write("\n## 四、近 20 日 T 日环境 → 次日结果\n\n")
    f.write("| T 日 | 阶段 | 最高板 | 首板 | 2板 | 封板率 | 晋级溢价 | 次日涨停 | 次日跌停 |\n|---|---|---|---|---|---|---|---|---|\n")
    for t in recent:
        f.write(f"| {t['date']} | {t['phase']} | {t['max_streak']} | {t['prev_first']} | {t['prev_ge2']} | "
                f"{pct(t['seal_rate'])}% | {pct(t['promo_rate'])}% | {t['limit_up']} | {t['limit_down']} |\n")
    f.write("\n## 五、口径与边界\n\n")
    f.write("- 晋级率为**市场层相邻两日家数比**（今日 2 板 / 昨日首板，今日 3 板 / 昨日 2 板），不是逐股逐板精确跟踪；个股路径需日K复算。\n")
    f.write("- `promo_rate` 沿用 TSP 情绪表模型口径（未剔除 ST/北交所）；干净口径（剔除 ST/北交所）以后端 build_pool 为准。\n")
    f.write("- regime 无 ge4 字段，3进4 及以上高标存活用 ge5_count 与 max_consecutive 描述，不单列晋级率。\n")
    f.write("- 历史频率是已发生样本统计，不构成对个股次日概率的预测；样本不足时已标「样本不足」。\n")

print("\n报告已写:", REPORT)
