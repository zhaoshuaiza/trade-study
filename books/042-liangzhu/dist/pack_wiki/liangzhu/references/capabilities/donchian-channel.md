---
name: donchian-channel
description: |
  突破通道：海龟20日＋55日双通道双系统，只捕捉趋势启动瞬间的机械触发信号。
  跨体系；做空/期货/保证金/期权 → not_applicable（明确）；未平移可转债。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0 (wiki-pack variant)
  cangjie.capability-id: cap.042.donchian-channel
  cangjie.source-title: 量柱擒涨停 / 唐奇安通道
  cangjie.source-category: 跨体系
  cangjie.source-status: verified
  cangjie.bundle-id: bundle.042-liangzhu-wiki
---
<!-- capability_id: cap.042.donchian-channel | source: wiki/concepts/唐奇安通道.md | status: verified -->

# 唐奇安通道

> 来源概念页：`wiki/concepts/唐奇安通道.md`（status: verified）
> 编译自：海龟交易法则（hedge库012）　｜　书页 原书附录已核对

## 触发路由（何时用）
突破通道：海龟20日＋55日双通道双系统，只捕捉趋势启动瞬间的机械触发信号。

**语言信号**：唐奇安通道怎么用；海龟突破系统；20日55日双通道；donchian channel

## A2 边界（何时失效）
含做空指令（收盘跌破下轨→次日开盘做空）→用户不做空，该部分 not_applicable；原版是两个系统非单通道；每注2N止损与四周限仓护栏；「6连亏熔断」不存在（已纠正）；费思测试中简化版表现不如其他系统；胜率约40%是下限非精确值。

## 压力测试（极端行情）
A股单边无做空→只保留做多突破；T+1与海龟「次日开盘执行」有差异；转债±20%无板且T+0→不可照搬。

## 适用边界与数据性质
- 跨体系；做空/期货/保证金/期权 → not_applicable（明确）；未平移可转债。
- 数据性质：案例/胜率/涨幅均为**作者自述**，无样本量、无第三方复核 → `unverifiable`；首版 2009，时效性按 CLAUDE.md 4.6 标注 `待复核`。
- 方法论评估，不构成投资建议。

## 依据
- 概念页：`wiki/concepts/唐奇安通道.md`
- 来源页：`wiki/sources/量柱擒涨停.md`
- 实体：`wiki/entities/黑马王子.md`
