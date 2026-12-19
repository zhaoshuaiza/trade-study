# -*- coding: utf-8 -*-
"""把知识总集(md)与月风战法(txt)合并为一份纯文本知识库文件。"""
import io, re, os

SRC = r"E:\doubao\小智知识库"
P_MD = os.path.join(SRC, "股市交易知识总集.md")
P_TXT = os.path.join(SRC, "股市投机战法.txt")
OUT = os.path.join(SRC, "股市交易知识库.txt")


def md2plain(t):
    # 一级标题 -> 【】
    def h12(m):
        level = len(m.group(1))
        text = m.group(2).strip("　 ")
        if level == 1:
            return "\n【" + text + "】\n"
        text = re.sub(r"^\d+\.\s*", "", text)
        if "《" in text:
            return "\n" + text + "\n"
        return "\n【" + text + "】\n"

    t = re.sub(r"(?m)^(#{1,2}) (.+)$", h12, t)
    t = re.sub(r"(?m)^#{3,6} (.+)$", lambda m: "\n" + m.group(1).strip() + "\n", t)
    t = re.sub(r"(?m)^\|[-: |]+\|$", "", t)      # 去掉表格分隔行
    t = re.sub(r"(?m)^-\s+", "", t)          # 去掉列表符号
    t = t.replace("**", "").replace("`", "")                    # 去掉加粗
    t = re.sub(r"(?m)^>\s*", "", t)            # 去掉引用符号
    t = re.sub(r"\n{3,}", "\n\n", t)           # 压缩空行
    return t


md = io.open(P_MD, encoding="utf-8").read()
book = io.open(P_TXT, encoding="utf-8").read()

body1 = md2plain(md).strip()
# 去掉原文件开头重复的总集标题（已由外层标题承担）
body1 = re.sub(r"^【?股市交易知识总集】?\s*", "", body1).strip()
body2 = book.strip()

parts = []
parts.append("股市交易知识库")
parts.append("本库两部分：其一为 85 篇读书蒸馏笔记（按 9 个主题分部），其二为月风《股市投机战法》全书正文。")
parts.append("")
parts.append("【第一部分　股市交易知识总集·85 篇读书笔记】")
parts.append("")
parts.append(body1)
parts.append("")
parts.append("【第二部分　月风《股市投机战法》全书】")
parts.append("")
parts.append(body2)
text = "\n".join(parts).strip() + "\n"
text = re.sub(r"\n{3,}", "\n\n", text)

io.open(OUT, "w", encoding="utf-8").write(text)

plain = re.sub(r"\s+", "", text)
print("输出:", OUT)
print("字符:", len(text), "| 非空字符:", len(plain))
print("字节:", os.path.getsize(OUT))
print("行:", text.count("\n"))
print("残留 # 号:", len(re.findall(r"(?m)^#", text)))
print("残留 ** :", text.count("**"))
print("开头 40 字:", text[:40].replace("\n", " ⏎ "))
print("结尾 60 字:", text[-60:].replace("\n", " ⏎ "))

