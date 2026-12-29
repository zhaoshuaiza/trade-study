# -*- coding: utf-8 -*-
"""模拟盘成交审计：费用口径 / 滑点方向 / 成交数量 / 时序
读 D:\\TSP053\\data\\paper\\accounts\\*\\fills.jsonl + account.json
不修改任何文件，只读+报告。
"""
import json, os, re, glob, datetime, collections

ACC = r"D:\TSP053\data\paper\accounts"

def f2(x):  # 四舍五入到分（与券商/引擎一致：银行家舍入差异会影响 1 分，容忍 0.011）
    return round(x + 1e-9, 2)

rows = []
for accdir in sorted(glob.glob(os.path.join(ACC, "*"))):
    if not os.path.isdir(accdir):
        continue
    cfg_p = os.path.join(accdir, "account.json")
    fills_p = os.path.join(accdir, "fills.jsonl")
    if not (os.path.exists(cfg_p) and os.path.exists(fills_p)):
        continue
    cfg = json.load(open(cfg_p, encoding="utf-8"))
    comm = cfg.get("commission_pct", 0.00025)
    stamp = cfg.get("stamp_tax_pct", 0.001)
    bps = cfg.get("slippage_bps", 0.0)
    for line in open(fills_p, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        r = json.loads(line)
        r["_acc"] = cfg["id"]; r["name"] = cfg.get("name", "")
        r["_comm"] = comm; r["_stamp"] = stamp; r["_bps"] = bps
        rows.append(r)

print("账户数", len({r['_acc'] for r in rows}), "成交笔数", len(rows))

fee_bad, qty_bad, slip_bad, gap_cnt = [], [], [], collections.Counter()
for r in rows:
    amt = r["qty"] * r["price"]
    rate = r["_comm"] + (r["_stamp"] if r["side"] == "sell" else 0.0)
    exp = f2(amt * rate)
    if abs(exp - r["fee"]) > 0.011:
        fee_bad.append((r["_acc"], r["symbol"], r["date"], r["side"], r["qty"], r["price"], r["fee"], exp))
    if r["qty"] % 100 != 0:
        qty_bad.append((r["_acc"], r["symbol"], r["date"], r["qty"]))
    b = r["_bps"] / 1e4
    k = (1 + b) if r["side"] == "buy" else (1 - b)
    open_est = r["price"] / k
    if abs(open_est - round(open_est, 2)) > 0.006:
        slip_bad.append((r["_acc"], r["symbol"], r["date"], r["side"], r["price"], round(open_est, 4)))
    m = re.match(r"order_(\d{8})\d{6}_", r.get("order_id", ""))
    if m:
        od = datetime.date(int(m.group(1)[:4]), int(m.group(1)[4:6]), int(m.group(1)[6:]))
        fd = datetime.date.fromisoformat(r["date"])
        gap_cnt[(fd - od).days] += 1

print("\n[1] 费用口径  不符 %d 笔" % len(fee_bad))
for x in fee_bad[:10]:
    print("   ", x)

print("\n[2] 整手数量  不符 %d 笔" % len(qty_bad))
for x in qty_bad[:10]:
    print("   ", x)

print("\n[3] 滑点口径（买卖各按 %s bp 反推开盘价，应落在两位小数）  不符 %d 笔" % (sorted({r['_bps'] for r in rows}), len(slip_bad)))
for x in slip_bad[:10]:
    print("   ", x)

print("\n[4] 委托日→成交日 间隔分布（天）:", dict(sorted(gap_cnt.items())))

side_cnt = collections.Counter(r["side"] for r in rows)
print("\n[5] 买卖笔数", dict(side_cnt))
print("    卖出是否含印花税：样本卖出笔中 费用≈金额×(佣金+印花税) 的占比 %s" % (
    "见[1]，不符为0即含" if not fee_bad else "见[1]"))

# 账户现金一致性抽查
print("\n[6] 账户现金 vs fills 累加（简化：仅买/卖金额与费用，不含分红与税差）")
for accdir in sorted(glob.glob(os.path.join(ACC, "*"))):
    cfg_p = os.path.join(accdir, "account.json")
    fills_p = os.path.join(accdir, "fills.jsonl")
    if not (os.path.exists(cfg_p) and os.path.exists(fills_p)):
        continue
    cfg = json.load(open(cfg_p, encoding="utf-8"))
    cash = cfg["initial_cash"]
    for line in open(fills_p, encoding="utf-8"):
        if not line.strip():
            continue
        r = json.loads(line)
        amt = r["qty"] * r["price"]
        cash += (-amt - r["fee"]) if r["side"] == "buy" else (amt - r["fee"])
    diff = cash - cfg["cash"]
    print("   %-18s 推算 %14.2f  记录 %14.2f  差 %10.2f  %s" % (
        cfg["id"], cash, cfg["cash"], diff, "OK" if abs(diff) < 1.0 else "★需查"))
