# -*- coding: utf-8 -*-
"""把月风《股市投机战法》校勘版整理为小智知识库文本。

输入：raw/distilled/股市投机战法{上,下}-OCR-校勘版.txt（只读）
输出：E:\doubao\小智知识库\股市投机战法{上,下}.txt

整理准则（保守，只删确定非正文的内容）：
- 去掉校勘版头部 3 行说明
- 去掉页标记行，改为空行分段（便于知识库按段落切块）
- 去掉页脚「顺势而为知行合一」
- 去掉纯数字/坐标/日期行（K 线图刻度、印刷页码）
- 正文、章节标题、形态图注模板句一律保留
"""
import io, re

BASE = r"E:\Work Buddy\交易学习\raw\distilled"
OUT = r"E:\doubao\小智知识库"

PAGE_RE = re.compile(r"^===== 第(\d+)页 =====$")
# 纯数字/坐标/日期行：只由这些字符组成，且很短
NUM_CHARS = set("0123456789.,:;-%/ ")
DATE_RE = re.compile(r"^[\d.,:;\-/—% ]+$")


def is_ui_label(s):
    """行情软件界面标签（非书稿内容），独立成行才删。"""
    if s in ("日线", "hedge", "日线图"):
        return True
    if "日周月" in s and len(s) <= 8:
        return True
    if "坐标" in s and len(s) <= 12:
        return True
    return False


def is_numeric_noise(s):
    if not s or len(s) > 14:
        return False
    if not DATE_RE.match(s):
        return False
    # 含汉字/英文字母的就不是
    return not any(ch.isalpha() or '\u4e00' <= ch <= '\u9fff' for ch in s)


for key in ("上", "下"):
    src = rf"{BASE}\股市投机战法{key}-OCR-校勘版.txt"
    dst = rf"{OUT}\股市投机战法{key}.txt"
    lines = io.open(src, encoding="utf-8").read().split("\n")[3:]  # 去掉 3 行说明
    out = []
    dropped = 0
    for line in lines:
        s = line.strip()
        if PAGE_RE.match(s):
            if out and out[-1] != "":
                out.append("")
            continue
        if not s:
            if out and out[-1] != "":
                out.append("")
            continue
        if "[OCR失败]" in s:
            dropped += 1
            continue
        if s.startswith("顺势而为知行合"):
            dropped += 1
            continue
        if is_ui_label(s):
            dropped += 1
            continue
        if is_numeric_noise(s):
            dropped += 1
            continue
        out.append(line.rstrip())

    # 收尾：压掉连续空行
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    io.open(dst, "w", encoding="utf-8").write(text)
    print(f"{key}: 原文 {len('\n'.join(lines))} 字符 -> {len(text)} 字符；删噪行 {dropped}；写出 {dst}")
