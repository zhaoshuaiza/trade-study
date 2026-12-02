# -*- coding: utf-8 -*-
"""按校勘结论修正已确认的错别字，逐项计数，不删正文。"""
import io, re, json

P = r"E:\doubao\小智知识库\股市投机战法.txt"
T = io.open(P, encoding="utf-8").read()
log = []


def rep(old, new, label):
    global T
    if isinstance(old, str):
        n = T.count(old)
        T = T.replace(old, new)
    else:
        T, n = old.subn(new, T)
    log.append({"项": label, "次数": n, "前": old if isinstance(old, str) else old.pattern, "后": new})
    return n


# —— 图注模板句错体（依标准句「突破时必须有/不需要成交量同步放大的配合」反推）——
rep("交量同步敬大的配合", "成交量同步放大的配合", "敬大→放大")
rep("交量同步敢大的配合", "成交量同步放大的配合", "敢大→放大")
rep("成交量敢大的配合", "成交量放大的配合", "敢大→放大")
rep("成交量教大的配会", "成交量放大的配合", "教大→放大、配会→配合")
rep("宾融时必强有藏", "突破时必须有", "宾融→突破、必强有藏→必须有")
rep("成交(量)?交量同步", "成交量同步", "交量同步→成交量同步(含去重)")
rep("交量同步", "成交量同步", "交量同步→成交量同步(余量)")
rep("宽政点", "突破点", "宽政点→突破点")
rep("突硫点", "突破点", "突硫点→突破点")
rep("后轴", "后抽", "后轴→后抽")
rep("突碾", "突破", "突碾→突破")
rep("关诚点", "突破点", "关诚点→突破点")
rep("成交里", "成交量", "成交里→成交量")
rep("不需要育", "不需要有", "不需要育→不需要有")

# —— 已/己、干/千 等高频错字 ——
rep("自已", "自己", "自已→自己")
rep("害已", "害己", "害已→害己")
rep("知已知彼", "知己知彼", "知已→知己")
rep("己经", "已经", "己经→已经")
rep("干万", "千万", "干万→千万")
rep("盘司", "盎司", "盘司→盎司")
rep("部份", "部分", "部份→部分(用字规范)")

# —— 页脚、空引号、页码残留 ——
rep(re.compile(r"\s*顺势而为\s*知行合[一~]?"), "", "删页脚「顺势而为知行合一」")
rep("“”", "", "删空引号")
rep("27入市出市皆错", "入市出市皆错", "删页码 27")

io.open(P, "w", encoding="utf-8").write(T)
log2 = [x for x in log if x["次数"]]
print(json.dumps({"合计修正": sum(x["次数"] for x in log2), "明细": log2}, ensure_ascii=False, indent=1))
io.open(r"E:\Work Buddy\交易学习\_yf_typo_fix.json", "w", encoding="utf-8").write(
    json.dumps(log, ensure_ascii=False, indent=1)
)
