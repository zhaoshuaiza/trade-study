# -*- coding: utf-8 -*-
"""月风《股市投机战法》上下册：页墨迹密度 vs OCR字符数 交叉检测。

用途：找出「扫描页上有明显正文墨迹，但 OCR 结果字符极少」的疑似漏识页。
只读 PDF 与既有 OCR 全文，不修改任何既有产物。

输出：raw/distilled/_yf_density.json
"""
import io, json, re, sys, time
import numpy as np
import pymupdf

BASE = r"E:\Work Buddy\交易学习\raw\distilled"
CONF = {
    "上": dict(PDF=r"E:\电子书\月风先生\股市投机战法上.pdf",
               FULL=rf"{BASE}\股市投机战法上-OCR-简体.txt"),
    "下": dict(PDF=r"E:\电子书\月风先生\股市投机战法下.pdf",
               FULL=rf"{BASE}\股市投机战法下-OCR-简体.txt"),
}
DPI = 72


def page_chars(full_path):
    t = io.open(full_path, encoding="utf-8").read()
    parts = re.split(r"^===== 第(\d+)页 =====$", t, flags=re.M)
    d = {}
    for i in range(1, len(parts), 2):
        body = parts[i + 1].strip()
        d[int(parts[i])] = len(body)
    return d


result = {}
for k, c in CONF.items():
    chars = page_chars(c["FULL"])
    doc = pymupdf.open(c["PDF"])
    rows = []
    t0 = time.time()
    for i in range(doc.page_count):
        pix = doc[i].get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY)
        a = np.frombuffer(pix.samples, dtype=np.uint8)
        ink = float((a < 110).sum()) / a.size * 100  # 百分比
        rows.append({"p": i + 1, "chars": chars.get(i + 1, 0), "ink": round(ink, 2)})
        if (i + 1) % 100 == 0:
            print(f"  [{k}] {i+1}/{doc.page_count}  {time.time()-t0:.0f}s", flush=True)
    doc.close()
    result[k] = rows
    print(f"{k} 完成 {len(rows)} 页 {time.time()-t0:.0f}s", flush=True)

json.dump(result, io.open(rf"{BASE}\_yf_density.json", "w", encoding="utf-8"),
          ensure_ascii=False)
print("写出 _yf_density.json")

# 可疑页判据：墨迹 >= 2.0%（有明显印刷痕迹）且字符密度偏低
for k, rows in result.items():
    sus = [r for r in rows if r["ink"] >= 2.0 and r["chars"] < 200]
    sus.sort(key=lambda r: (-r["ink"], r["chars"]))
    print("=" * 60)
    print(f"{k}册 疑似漏识页 {len(sus)} 个：p / 墨迹% / 字符数")
    for r in sus:
        print(f"  p{r['p']:>4}  ink {r['ink']:>5.2f}%  chars {r['chars']}")
