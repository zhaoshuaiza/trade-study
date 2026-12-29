# -*- coding: utf-8 -*-
r"""验证「关闭 market 成交通道」补丁是否生效。

四条检查，全部真执行，不打嘴仗：
  T1 源码层：两个文件里 order_type 不再可能取到 "market"
  T2 行为层：把「改前/改后」两份源码里那段 order_type 决策表达式抽出来，
            在 in_session / fresh / reason 的真值组合下各跑一遍，对比输出
  T3 运行时：TSP 已重启，paper-risk-guard 扩展 /state 与 /preview 正常、worker 存活、无报错
  T4 账本层：成交台账里 market 单只剩修复前遗留，修复后新增为 0

用法：& 'D:\python\python.exe' test_market_fix.py
"""
from __future__ import annotations

import ast
import copy
import json
import sys
import urllib.request
from pathlib import Path

TSP = Path(r"D:\TSP053")
RISK = TSP / "_internal/app/custom/paper_risk_guard.py"
SVC = TSP / "_internal/app/custom/paper_execution/service.py"
OLD_RISK = Path(r"E:\Work Buddy\交易学习\备份_paper_risk_guard.py.bak")
OLD_SVC = Path(r"E:\Work Buddy\交易学习\备份_service.py.bak")
FIX_DATE = "2026-12-29"  # 补丁生效日：这一天之后的成交不应再出现 market 单
ACC_ROOT = TSP / "data/paper/accounts"
API = "http://127.0.0.1:3018"

results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, ok, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  —— {detail}" if detail else ""))


# ---------------- T1 ----------------
def t1_no_market_literal() -> None:
    bad = []
    for f in (RISK, SVC):
        tree = ast.parse(f.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and node.value == "market":
                bad.append(f"{f.name}:{node.lineno}")
    check("T1 源码里不再有 'market' 字面量", not bad, "、".join(bad) or "0 处")


# ---------------- T2 ----------------
def _risk_expr(path: Path):
    """抽出 order_type = <expr> 的表达式节点。"""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            if any(isinstance(t, ast.Name) and t.id == "order_type" for t in node.targets):
                return node.value
    return None


def _svc_expr(path: Path):
    """抽出 create_order(..., order_type=<expr>, ...) 的关键字表达式节点。"""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            for kw in node.keywords:
                if kw.arg == "order_type" and not isinstance(kw.value, ast.Name):
                    return kw.value
    return None


def _eval(expr, **env):
    mod = ast.Expression(body=copy.deepcopy(expr))
    ast.fix_missing_locations(mod)
    # 只放开表达式真正用到的内建（str/float 等），不给完整内建空间
    safe = {"__builtins__": {"str": str, "float": float, "int": int, "abs": abs, "len": len}}
    return eval(compile(mod, "<expr>", "eval"), safe, env)


def t2_behavior_diff() -> None:
    cases = [
        ("盘中+新鲜+止损", True, True, "stop_loss"),
        ("盘中+新鲜+移动止损", True, True, "trailing_stop"),
        ("盘中+新鲜+止盈", True, True, "take_profit"),
        ("盘中+新鲜+max_hold", True, True, "max_hold"),
        ("盘中+行情过期", True, False, "stop_loss"),
        ("非盘中", False, False, "stop_loss"),
    ]
    for label, path_old, path_new, getter, env_name in (
        ("paper_risk_guard", OLD_RISK, RISK, _risk_expr, "risk"),
        ("paper_execution/service", OLD_SVC, SVC, _svc_expr, "svc"),
    ):
        e_old, e_new = getter(path_old), getter(path_new)
        if e_old is None or e_new is None:
            check(f"T2 {label} 表达式抽取", False, "没抽到表达式，源码结构可能变了")
            continue
        print(f"  · {label}")
        bad = []
        for name, in_s, fresh, reason in cases:
            kw = (
                {"in_session": in_s, "fresh": fresh, "reason": reason}
                if env_name == "risk"
                else {"market": in_s and fresh, "intent": {"reason": reason}}
            )
            try:
                old = _eval(e_old, **kw)
            except Exception as exc:  # noqa: BLE001
                old = f"<{type(exc).__name__}>"
            try:
                new = _eval(e_new, **kw)
            except Exception as exc:  # noqa: BLE001
                new = f"<{type(exc).__name__}>"
            print(f"      {name:<16} 改前={old:<10} 改后={new}")
            if new != "next_open":
                bad.append(f"{name}:{new}")
        check(f"T2 {label} 改后恒为 next_open", not bad, "、".join(bad) or "6 种组合全部 next_open")


# ---------------- T3 ----------------
def _get(path: str):
    with urllib.request.urlopen(API + path, timeout=120) as r:
        return json.loads(r.read().decode())


def t3_runtime() -> None:
    try:
        st = _get("/api/custom/paper-risk-guard/state")
    except Exception as exc:  # noqa: BLE001
        check("T3 /state 可用", False, f"{type(exc).__name__}: {exc}")
        return
    s = st.get("status", {})
    check(
        "T3 /state 正常",
        bool(st.get("worker_alive")) and s.get("last_ok") is not False,
        f"rounds={s.get('rounds')} last_ok={s.get('last_ok')} err={s.get('last_error') or '无'} worker={st.get('worker_alive')}",
    )
    try:
        pv = _get("/api/custom/paper-risk-guard/preview")
    except Exception as exc:  # noqa: BLE001
        check("T3 /preview 可用", False, f"{type(exc).__name__}: {exc}")
        return
    errs = pv.get("errors") or []
    kinds = {c.get("order_type") for c in (pv.get("candidates") or [])}
    check(
        "T3 /preview 无报错",
        bool(pv.get("ok")) and not errs,
        f"in_session={pv.get('in_session')} candidates={len(pv.get('candidates') or [])} order_type={sorted(kinds) or '无候选'} errors={errs or 0}",
    )


# ---------------- T4 ----------------
def t4_ledger() -> None:
    after, before = [], []
    for f in ACC_ROOT.glob("*/orders/*.json"):
        try:
            o = json.loads(f.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        if o.get("order_type") != "market":
            continue
        day = str(o.get("created_at") or "")[:10]
        (after if day > FIX_DATE else before).append(f"{f.parent.parent.name}/{o.get('symbol')}@{day}")
    check(
        "T4 补丁日之后没有新的 market 单",
        not after,
        f"遗留 {len(before)} 笔（补丁前）、新增 {len(after)} 笔",
    )


def main() -> int:
    print("=" * 72)
    print("market 成交通道补丁 —— 生效验证")
    print("=" * 72)
    t1_no_market_literal()
    print()
    t2_behavior_diff()
    print()
    t3_runtime()
    print()
    t4_ledger()
    print()
    ok = all(r[1] for r in results)
    print("=" * 72)
    print("总体：" + ("全部通过，补丁可用" if ok else "有项目未通过，见上"))
    print("=" * 72)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
