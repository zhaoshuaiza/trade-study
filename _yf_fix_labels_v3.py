# -*- coding: utf-8 -*-
"""月风《股市投机战法》：图注模板确定性校勘，产出校勘版副本（v3）。

原则：只增不改。原 OCR-简体.txt / -OCR-原文.txt 保持原样，仅另写 *-OCR-校勘版.txt。

判定逻辑：
1. 标签位短行：精确映射（价格/突破点/后抽/成交量/颈线/时间）。
2. 模板句「…同步放大的配合！」：先看本行有无判定词（必须有/不需要），
   没有则取同页相邻的残缺前缀行判定；仍判不出的保留原样并登记，绝不默认选边。
3. 残缺前缀行：若同页邻近存在完整模板句，则并入（删除该残片行）。

依据：上册 p79 等页 330 DPI 局部放大目视。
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
PAGE_RE = re.compile(r"^===== 第(\d+)页 =====$")


def norm(s):
    return s.strip().replace(" ", "")


def is_prefix_frag(k):
    return k.startswith(PREFIX_HEAD) and len(k) <= 12 and "配合" not in k


def is_label_like(k):
    return len(k) <= 26 and "配合" in k and ("同步" in k or "放大" in k)


def decide(k):
    if "不需要" in k or "不需" in k or "不用" in k:
        return MUST_NO
    if "必须有" in k or "必须" in k or "需有" in k or "要有" in k or "需要有" in k:
        return MUST_YES
    return None


stat, detail = {}, collections.defaultdict(list)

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

        k = norm(line)

        if k in EXACT:
            out.extend(EXACT[k].split("\n"))
            cnt["标签"] += 1
            detail[key].append((pno, line.strip(), EXACT[k]))
            continue

        if is_label_like(k):
            d = decide(k)
            if d is None:
                for j in (i - 1, i - 2, i + 1, i + 2):
                    if 0 <= j < len(lines):
                        pj = norm(lines[j])
                        if is_prefix_frag(pj):
                            d = decide(pj)
                            if d:
                                break
            if d:
                if out and out[-1].strip() == d:
                    cnt["相邻同句去重"] += 1
                    continue
                out.append(d)
                cnt["模板句"] += 1
                if line.strip() != d:
                    detail[key].append((pno, line.strip(), d))
            else:
                out.append(line)
                cnt["模板句待目视"] += 1
                detail[key].append((pno, line.strip(), "(无判定词·保留原样待目视)"))
            continue

        if is_prefix_frag(k):
            nxt = next((norm(x) for x in lines[i + 1:i + 3] if x.strip()), "")
            prv = next((norm(x) for x in reversed(lines[max(0, i - 2):i]) if x.strip()), "")
            if is_label_like(nxt) or is_label_like(prv):
                cnt["前缀并入"] += 1
                detail[key].append((pno, line.strip(), "(并入相邻完整模板句)"))
                continue
            out.append(line)
            cnt["前缀保留"] += 1
            detail[key].append((pno, line.strip(), "(保留原样·无相邻完整句)"))
            continue

        out.append(line)

    head = ("# 月风《股市投机战法》" + key + "册 · OCR 校勘版（仅处理已确认的图注模板）\n"
            "# 依据：月风-图注模板校勘记录.md；原 OCR-简体.txt 与 -OCR-原文.txt 未改动\n"
            "# 未处理：正文错字、手写批注、图内非模板小字\n")
    io.open(dst, "w", encoding="utf-8").write(head + "\n".join(out))
    stat[key] = dict(cnt)
    print(key, dict(cnt), "->", dst)

json.dump(stat, io.open(rf"{BASE}\_yf_fix_stat.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump(detail, io.open(rf"{BASE}\_yf_fix_detail.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("涉及页数：", {k: len(set(d[0] for d in v)) for k, v in detail.items()})
