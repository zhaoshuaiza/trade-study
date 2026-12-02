# -*- coding: utf-8 -*-
"""把上下册知识库文本合并为一个文件，并把 OCR 硬换行重排为段落。"""
import io, re, os, json

SRC = r"E:\doubao\小智知识库"
OUT = os.path.join(SRC, "股市投机战法.txt")

END_PUNCT = ("。", "！", "？", "…", "」", "”", "）")
MAX_PARA = 500  # 单段上限，防止句号缺失导致吞并整页


def load(name):
    return io.open(os.path.join(SRC, name), encoding="utf-8").read().split("\n")


def find_body_start(lines):
    """目录是密集短行，正文是连续长行。返回正文首行下标。"""
    run = 0
    for i, l in enumerate(lines):
        if len(l.strip()) >= 25:
            run += 1
            if run >= 8:
                return i - 7
        else:
            run = 0
    return 0


TITLE_SEP = re.compile(r"^第[一二三四五六七八九十百]+[章节]")


def reflow(lines):
    out, buf = [], ""

    def flush():
        nonlocal buf
        if buf:
            out.append(buf)
            buf = ""

    for raw in lines:
        s = raw.strip()
        if not s:
            flush()
            if out and out[-1] == "":
                continue
            out.append("")
            continue
        # 章节标题独立成段
        if TITLE_SEP.match(s):
            flush()
            out.append(s)
            continue
        # 短行：仅在段首（前面没有未完的句子）时视为小标题独立成段
        if not buf and len(s) <= 14 and not s.endswith(("，", "、", "：", ",", "（")):
            out.append(s)
            continue
        buf = (buf + s) if buf else s
        if buf.endswith(END_PUNCT) or len(buf) >= MAX_PARA:
            flush()
    flush()
    # 压缩连续空行
    res = []
    for l in out:
        if l == "" and res and res[-1] == "":
            continue
        res.append(l)
    while res and res[0] == "":
        res.pop(0)
    while res and res[-1] == "":
        res.pop()
    return res


def build(name, book_title):
    lines = load(name)
    start = find_body_start(lines)
    # 头部只留「目录」之前的书名行，目录本身丢弃
    head = lines[:start]
    cut = len(head)
    for i, l in enumerate(head):
        if l.strip() == "目录":
            cut = i
            break
    keep = [l.strip() for l in head[:cut] if l.strip()]
    dropped = "".join(lines[cut:start])
    body = reflow(lines[start:])
    if keep:
        body = keep + [""] + body
    return body, dropped


def nonspace(t):
    return re.sub(r"\s+", "", t)


up, up_drop = build("股市投机战法上.txt", "上")
down, down_drop = build("股市投机战法下.txt", "下")

merged = []
merged.append("股市投机讲义之《综合篇》上册")
merged.append("")
merged.extend(up)
merged.append("")
merged.append("股市投机讲义之《综合篇》下册")
merged.append("")
merged.extend(down)

# 压缩空行
final = []
for l in merged:
    if l == "" and final and final[-1] == "":
        continue
    final.append(l)

text = "\n".join(final) + "\n"
io.open(OUT, "w", encoding="utf-8").write(text)

paras = [l for l in final if l.strip()]
expect = (
    len(nonspace(io.open(os.path.join(SRC, "股市投机战法上.txt"), encoding="utf-8").read()))
    + len(nonspace(io.open(os.path.join(SRC, "股市投机战法下.txt"), encoding="utf-8").read()))
    - len(nonspace(up_drop))
    - len(nonspace(down_drop))
    + 28  # 手工添加的两行书名标题
)
stat = {
    "输出": OUT,
    "字符": len(text),
    "非空字符": len(nonspace(text)),
    "守恒校验": ("通过" if expect == len(nonspace(text)) else f"不符 预期{expect}"),
    "行": text.count("\n"),
    "非空段": len(paras),
    "平均段长": round(sum(len(p) for p in paras) / len(paras), 1),
    "最长段": max(len(p) for p in paras),
    "短段": sum(1 for p in paras if len(p) < 6),
    "删目录字符": len(nonspace(up_drop)) + len(nonspace(down_drop)),
}
print(json.dumps(stat, ensure_ascii=False, indent=2))
