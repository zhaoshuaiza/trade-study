# -*- coding: utf-8 -*-
"""月风《股市投机战法》：图注模板确定性校勘，产出校勘版副本。

原则：只增不改。原 股市投机战法{上,下}-OCR-简体.txt / -OCR-原文.txt 一律保持原样，
本脚本另写出 *-OCR-校勘版.txt，仅替换已目视确认的图内模板标注错体。

确认依据：上册 p79 等页 330 DPI 局部放大目视，图中标签印刷为
「价格 / 突破点 / 后抽 / 成交量 / 颈线 / 时间」，
模板句为「突破时必须有成交量同步放大的配合！」「突破时不需要成交量同步放大的配合！」

处理方式：逐行流式，除被替换的行外不增删任何行（不重排、不去重普通行）。
"""
import io, re, json, collections

BASE = r"E:\Work Buddy\交易学习\raw\distilled"

EXACT = {
    "偷格": "价格", "俭格": "价格", "价恪": "价格",
    "突碱点": "突破点", "突玻点": "突破点", "宽破点": "突破点",
    "后轴": "后抽", "后柚": "后抽", "后构": "后抽", "后柏": "后抽",
    "威交量": "成交量", "成交重": "成交量", "威交重": "成交量",
    "成交业": "成交量", "成交章": "成交量", "成交堂": "成交量",
    "成交里": "成交量", "成交军": "成交量", "成义量": "成交量",
    "颈践": "颈线", "颖线": "颈线", "颈娥": "颈线",
    "支撵线": "支撑线", "支掸线": "支撑线",
    "阻九线": "阻力线", "阻力载": "阻力线",
    "时问": "时间", "时闯": "时间",
    "突点后抽": "突破点\n后抽",
}
MUST_YES = "突破时必须有成交量同步放大的配合！"
MUST_NO = "突破时不需要成交量同步放大的配合！"
PREFIX_HEAD = ("突破时", "突础时", "交破时", "突破肘", "实破时", "宾破时", "突碱时")


def fix_line(L):
    s = L.strip()
    k = s.replace(" ", "")
    if k in EXACT:
        return EXACT[k], "标签"
    if len(k) <= 26 and "配合" in k and ("同步" in k or "放大" in k):
        return (MUST_NO if ("不需要" in k or "不需" in k) else MUST_YES), "模板句"
    return None, None


def is_prefix_frag(k):
    return k.startswith(PREFIX_HEAD) and len(k) <= 12 and "配合" not in k


stat, detail = {}, collections.defaultdict(list)
PAGE_RE = re.compile(r"^===== 第(\d+)页 =====$")

for key in ("上", "下"):
    src = rf"{BASE}\股市投机战法{key}-OCR-简体.txt"
    dst = rf"{BASE}\股市投机战法{key}-OCR-校勘版.txt"
    lines = io.open(src, encoding="utf-8").read().split("\n")
    out, cnt, pno = [], collections.Counter(), 0

    for i, line in enumerate(lines):
        m = PAGE_RE.match(line)
        if m:
            pno = int(m.group(1))
            out.append(line)
            continue
        fix, kind = fix_line(line)
        if fix:
            if fix in (MUST_YES, MUST_NO) and out and out[-1].strip() == fix:
                cnt["相邻同句去重"] += 1
                continue
            out.extend(fix.split("\n"))
            cnt[kind] += 1
            if line.strip() != fix:
                detail[key].append((pno, line.strip(), fix))
            continue
        k = line.strip().replace(" ", "")
        if is_prefix_frag(k):
            nxt = next((x.strip() for x in lines[i + 1:i + 3] if x.strip()), "")
            if nxt in (MUST_YES, MUST_NO):
                cnt["残缺前缀合并"] += 1
                detail[key].append((pno, line.strip(), "(并入下一行完整模板句)"))
                continue
            out.append(line)
            cnt["前缀待目视"] += 1
            detail[key].append((pno, line.strip(), "(保留原样·待目视判定必须有/不需要)"))
            continue
        out.append(line)

    head = ("# 月风《股市投机战法》" + key + "册 · OCR 校勘版（仅替换已目视确认的图注模板错体）\n"
            "# 依据：月风-图注模板校勘记录.md；原 OCR-简体.txt 与 -OCR-原文.txt 未改动\n"
            "# 未处理：正文错字、手写批注、图内非模板小字\n")
    io.open(dst, "w", encoding="utf-8").write(head + "\n".join(out))
    stat[key] = dict(cnt)
    print(key, dict(cnt), "->", dst)

json.dump(stat, io.open(rf"{BASE}\_yf_fix_stat.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump(detail, io.open(rf"{BASE}\_yf_fix_detail.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("涉及页数：", {k: len(set(d[0] for d in v)) for k, v in detail.items()})
