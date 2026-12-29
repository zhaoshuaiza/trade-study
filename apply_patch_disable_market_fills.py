# -*- coding: utf-8 -*-
"""关闭「盘中 market 单按当日开盘价成交」通道。

问题：保护性风控（止损/移动止损/止盈）在盘中被触发时，两处代码提交 order_type="market"，
参考价 ref_price 是下单那一刻的真实盘中价；但 TSP.exe 内部核心撮合把 market 单按
「当日开盘价」成交，于是：
  - 688561.SH 盘中 31.35 触发移动止损，实际记账成交价 37.60（= 当日开盘 37.62×0.9995）
  - 002439.SZ 盘中 17.60 触发止损，实际记账 19.35
即：止损单总是卖在当天开盘价，7 笔里 6 笔虚高，合计虚增 54,076 元。

修法：把这两处强制为 next_open —— 盘中触发、次日开盘成交（和日线回测同口径，
不使用任何「下单时已经过去」的价格）。

用法：
    python apply_patch_disable_market_fills.py --dry-run
    python apply_patch_disable_market_fills.py --apply
执行前自动把原文件备份成 *.bak_YYYYmmdd_HHMMSS，改完重启 TSP 生效。
"""
from __future__ import annotations

import argparse
import shutil
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(r"D:\TSP053\_internal\app\custom")

PATCHES = [
    # 1) 保护性风控：盘中触发不再用 market
    {
        "file": ROOT / "paper_risk_guard.py",
        "old": '''                    order_type = "market" if (in_session and fresh and not str(reason).startswith((
                        "max_hold", "exit_signal",
                    ))) else "next_open"''',
        "new": '''                    # 盘中不再用 market：核心撮合会把 market 单按当日开盘价记账，
                    # 而开盘价在下单时已成过去，等于用不可得的价成交。统一顺延到次日开盘。
                    order_type = "next_open"''',
        "note": "保护性风控 market → next_open",
    },
    # 2) 策略执行扩展的实时风控：同上
    {
        "file": ROOT / "paper_execution" / "service.py",
        "old": '''                    order_type="market"
                    if market and intent["reason"] not in {"signal", "max_hold"}
                    else "next_open",''',
        "new": '''                    # 同上：盘中 market 单会被核心撮合按当日开盘价记账，一律走 next_open。
                    order_type="next_open",''',
        "note": "策略执行实时风控 market → next_open",
    },
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="真正写入（默认只检查）")
    ap.add_argument("--dry-run", action="store_true", help="只检查，不写入")
    args = ap.parse_args()
    apply = args.apply and not args.dry_run

    ok = True
    for p in PATCHES:
        f: Path = p["file"]
        if not f.exists():
            print(f"[缺失] {f}")
            ok = False
            continue
        text = f.read_text(encoding="utf-8")
        n_old = text.count(p["old"])
        if n_old == 0:
            print(f"[未匹配] {p['note']}  ({f.name}) —— 可能已改过或版本不同，跳过")
            continue
        if n_old > 1:
            print(f"[拒绝] {p['note']} 在 {f.name} 里出现 {n_old} 次，需人工确认")
            ok = False
            continue
        print(f"[匹配] {p['note']}  ({f.name})")
        if apply:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            bak = f.with_suffix(f.suffix + f".bak_{stamp}")
            shutil.copy2(f, bak)
            f.write_text(text.replace(p["old"], p["new"]), encoding="utf-8")
            print(f"    已写入，备份 {bak.name}")

    if apply:
        print("\n改完请重启 TSP 使 .py 补丁生效（bundle/模块在内存里）。")
        print("重启后跑一遍成交审计：market 单应为 0。")
    else:
        print("\n这是检查模式，未改动任何文件。确认后用 --apply 执行。")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
