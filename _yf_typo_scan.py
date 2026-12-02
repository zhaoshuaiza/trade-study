# -*- coding: utf-8 -*-
"""错别字/排版缺陷扫描：按可高置信的模式统计，并给出上下文样本。"""
import io, re, json, collections

P = r"E:\doubao\小智知识库\股市投机战法.txt"
T = io.open(P, encoding="utf-8").read()

PATTERNS = {
    "盘司(应盎司)": r"盘司",
    "干万(应千万)": r"干万",
    "干是(应于是)": r"干是",
    "害已/自已(应己)": r"害已|自已|利已|知已",
    "己经(应已经)": r"己经",
    "末来(应未来)": r"末来",
    "在次(应再次)": r"在次",
    "在见(应再见)": r"在见",
    "以经(应已经)": r"以经",
    "帐(应账)": r"帐[单户号]",
    "象/像混用": r"好象|图象|想象",
    "叠字": r"([\u4e00-\u9fa5])\1(?=[，。、！？])",
    "重复标点": r"。。|，，|、、|；；|：：",
    "空引号": r"“”|「」",
    "数字粘正文": r"^\d+[\u4e00-\u9fa5]",
    "句首孤立标点": r"^[，。、！？；：]",
    "英文单词": r"[A-Za-z]{3,}",
    "圈零混用": r"〇|Ｏ|Ｏ",
    "它他混用(它人)": r"它人|他它",
    "分份混用": r"份量|部份",
    "布部混用": r"布份|内布",
}

report = {}
for name, pat in PATTERNS.items():
    rx = re.compile(pat, re.M)
    hits = list(rx.finditer(T))
    samples = []
    for m in hits[:6]:
        a, b = max(0, m.start() - 12), min(len(T), m.end() + 12)
        samples.append(T[a:b].replace("\n", " "))
    report[name] = {"次数": len(hits), "样例": samples}

print(json.dumps(report, ensure_ascii=False, indent=1))
