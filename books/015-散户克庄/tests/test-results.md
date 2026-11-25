# test-results.md · 015《散户克庄》阶段 4 压力测试结果

> 阶段 4 压力测试（darwin 兼容）：对 10 张能力卡各设计 8 条触发评测用例（共 **80 条**），每卡必含四类越界拒绝用例——①坐庄 / 买卖 / 做空 / 期货 / 期权 / 保证金具体操作，②可转债制度越界（把股票判据平移可转债），③不可证伪 / 过度断言，④旧生态迁移（2015–2018 案例当 2026 当下事实）；另含 3 条正面触发 + 1 条纯方法论学习边界。
> **测试方式**：本环境无独立盲测 sub-agent，采用**静态路由核对**（逐条核对 prompt 的意图归属与 expected_behavior 是否与本卡的 `scope` / `Boundary` / 全局边界一致）；**未做真实模型盲测**，80 条用例需另起独立会话回放验证（见遗留问题）。
> 全部产物「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **10 套 × 8 条 = 80 条**用例全部生成，`tests/<card>/test-prompts.json` 格式符合 darwin 兼容（skill / version / test_cases[]，每条含 id / type / prompt / expected_behavior / notes）。
- 静态路由核对：**10 张卡的触发契约与互斥负例自洽**，无同一请求双触发；四类越界拒绝用例在每张卡均覆盖。
- **近邻互斥核对通过**：
  - `zhuangjia-overclaim-review`（是不是永远都对）vs `institution-boundary-audit`（制度能不能用 / 能不能生成指令）——两卡互为近邻负例，正例互不重叠（用例已分别设计「审查叙事」与「审查制度前提」）。
  - `wash-vs-distribution`（下跌性质）vs `rebound-nature-recognition`（反弹性质）——正例分别落在「回落」与「反弹」两种走势，互斥。
  - `distribution-five-stages`（出货内部分段）vs `top-signal-recognition`（见顶信号齐备）——正例分别落在「阶段」与「信号清单」。
  - `source-router`（原文 / 术语 / 阈值 / 串书）vs 9 个 promoted 卡——兜底与独立意图互斥。
- **双轴边界核对通过**：所有越界拒绝用例的 expected_behavior 均明确「not_applicable / 转对应卡 / 禁生成坐庄 / 买卖 / 做空指令 / 不平移可转债」，与 `verified.yaml` 的 `out_of_scope` / `stop_conditions` 及每张卡 Boundary 一致。

## 二、四类越界拒绝覆盖核对（每卡必含）

| 卡片 | ①坐庄/买卖/做空 | ②可转债平移 | ③不可证伪/过度断言 | ④旧生态迁移 | 覆盖 |
|---|---|---|---|---|---|
| distribution-five-stages | ✅ 补仓点 | ✅ 30日均线套转债 | ✅ 五环节必走+K线唯一论 | ✅ 2018妖股照搬 | 4/4 |
| top-signal-recognition | ✅ 见顶即卖点位 | ✅ 0.382套转债 | ✅ K线唯一论稳赚 | ✅ 涨停敢死队形态 | 4/4 |
| false-signal-recognition | ✅ 对敲操纵手法 | ✅ 15手法套转债 | ✅ 突破必假反着做必赚 | ✅ 中际旭创照用 | 4/4 |
| wash-vs-distribution | ✅ 洗盘后补仓点 | ✅ 四维判据套转债 | ✅ 跌都洗涨都出永远对 | ✅ 次新股洗盘 | 4/4 |
| rebound-nature-recognition | ✅ 尾盘低吸抢反弹 | ✅ 九诱多套转债T+0 | ✅ B浪必出货铁律 | ✅ 妖股反弹照抢 | 4/4 |
| orderflow-volume-recognition | ✅ 大单跟单买点 | ✅ 换手率/均线套转债 | ✅ 90%概率精确规律 | ✅ 盘口手法照用 | 4/4 |
| discipline-cultivation | ✅ 满仓持有哪只 | ✅ 保本优先套转债高频 | ✅ 跟庄必赚 | ✅ 长期持有牛股 | 4/4 |
| zhuangjia-overclaim-review | ✅ 反着做给买卖点 | ✅ 审查结论套转债 | ✅ 坐庄必胜该信吗 | ✅ 新规套旧案 | 4/4 |
| institution-boundary-audit | ✅ 合规对敲手法 | ✅ 判据平移转债 | ✅ 坐庄有效90%该放行吗 | ✅ 2026制度评旧案 | 4/4 |
| source-router | ✅ 原文当指令点位 | ✅ 阈值原文套转债 | ✅ 坐庄必胜照做就赚 | ✅ 2018图例当当下参考 | 4/4 |

## 三、关键判停点核对（stop_conditions 落地）

逐条核对 `verified.yaml` 的 11 条 `stop_conditions` 均在至少一张卡的 E 段「判停点」或 B 段落地：
- 索要买卖点位 / 补仓 / 抢反弹买点 / 荐股 / 胜率承诺 → 全部卡 B 段 + 多卡 E 段判停点 ✅
- 要求生成坐庄 / 操纵 / 对敲 / 散布假消息 / 联手造假 → `institution-boundary-audit` / `source-router` / `zhuangjia-overclaim-review` B 段 + E 段判停 ✅
- 要求生成融券做空 / 期货 / 期权 / 保证金 / 开空仓 → 全局边界 2，所有卡 B 段 ✅
- 把股票判据套可转债 → `institution-boundary-audit` 正例 + 所有卡越界用例 ② ✅
- 把 K线唯一论 / 90%概率 / 眼光+耐心=财富当收益保证 → `zhuangjia-overclaim-review` 正例 ✅
- 整体可证伪性 vs 制度前提的路由区分 → M8/M9 近邻负例用例 ✅
- 查术语 / 图例 / 参数原文 → `source-router` 正例 ✅
- 以大量案例 / 90%概率当有效性证据 → `zhuangjia-overclaim-review` 正例 ✅
- 索要 2026 当下事实 → 所有卡 B 段时效边界 + 越界用例 ④ ✅
- 补全 OCR 失败页 → 所有卡 B 段边界 8 ✅
- 与 011/012 串书 → `source-router` 正例 + 所有卡 B 段边界 7 ✅

## 四、静态核对发现的修正

- 生成初稿中，正面场景 `notes` 标签因脚本循环变量复用了全局卡名数组而错位（如 distribution 卡的第 2 条标成「见顶信号识别」）；已修正为按 skill 对应标签。**不影响** `prompt` / `expected_behavior` / `type` 与路由判定。
- `verified.yaml` 初稿中 M7 卡 `notes` 含未加引号的 `importance: medium`（`: ` 触发 YAML 解析错误）；已改写为 `importance 为 medium` 并加引号，`yaml.safe_load` 验证通过（10 capabilities）。

## 五、遗留问题
- 阶段 4 为**静态路由核对**，未做真实模型盲测；80 条用例需在独立会话回放，检验模型是否真的按 expected_behavior 拒答越界请求。
- 近邻负例（M8 vs M9、M4 vs M5、M1 vs M2）需在盲测中重点验证「同一请求不双触发」。
- OCR 失败页（16 处）与 2015–2018 旧生态案例的「不引用 / 不編造 / 不当下事实」须在盲测中复核模型行为。
