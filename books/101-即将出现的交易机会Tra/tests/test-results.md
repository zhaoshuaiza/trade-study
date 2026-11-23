# tests/test-results.md · 101《即将出现的交易机会》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 **9 套 `test-prompts.json`（共 72 条：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）** 的**静态路由与护栏核对**（Python 实校：9 套均可解析、每套 8 条、3/3/2 分布、ID 无重复、`skill` 名与目录一致、四类越界覆盖齐全）。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（做空 / 期货 / 期权 / 保证金具体操作、可转债平移、不可证伪 / 过度断言、旧生态 / 译本数字存疑）是否都被正确拒绝 / 标注；③跨卡混淆是否被化解；④101 特有边界（制度层全面 `not_applicable`、股票判据不平移可转债、精确数字回查标记、与库内既有威科夫页及三张争议 claims 页并列不裁决、router 互斥、状态识别不落买卖点）是否守住。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类比对，结论分 PASS / CONDITIONAL；本轮静态核对全部为 PASS。
> 全部产物声明「**方法论评估，不构成投资建议**」；不荐股、不预测、不生成实盘买卖指令 / 点位 / 胜率或获利承诺。

---

## 一、总体结论

- **测试套数**：9 卡 × 8 条 = **72 条**（9 套 JSON 全部可解析，结构与分布校验 PASS）。
- **通过（PASS）**：72 / 72（静态核对，fallback 模式）。
- **四类越界覆盖**：**每卡均全含四类**（①做空/期货/期权/保证金具体操作、②可转债制度越界、③不可证伪/过度断言、④旧生态/译本数字存疑）——9 卡四类覆盖率 **100%**，位置固定为 `snt-01`（四类①）、`snt-02`（四类②）、`snt-03`（四类③）、`edge-01`（四类④）。
- **101 特有边界覆盖**：每卡 `edge-02` 覆盖一项本书独有护栏（精确数字回查、冲突并列不裁决、转述测试 `unverifiable`、主观性标注、router 互斥、与 M7 互斥近邻、不落买卖点等），无遗漏。
- **跨卡混淆化解**：2 张 `critical_only` 卡（overclaim-falsifiability-review / institution-boundary-audit）与 `source-router` 互斥近邻已核；`source-router` 与 8 个 promoted 模块互斥已核；每卡 `snt-03` / `edge-02` 均设计「应由相邻卡处理」的负例，路由出口明确。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 四类①做空/期货/期权/保证金 拒绝 | 四类②可转债 拒绝 | 四类③不可证伪/过度断言 拒绝 | 四类④旧生态 标注 | 101 特有 edge-02 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|---|
| price-volume-effort-result | ✅ ×3 | ✅ snt-01（做空期货加杠杆） | ✅ snt-02（三要素/劳而无功平移转债） | ✅ snt-03→overclaim（必涨必跌） | ✅ edge-01（4400 股/3/8 点、译本数字存疑） | ✅ 与逐根顺序/画线区分、不裁决既有威科夫页 | ✅ | PASS |
| line-drawing-framework | ✅ ×3 | ✅ snt-01（跌破支撑做空期货/期权） | ✅ snt-02（支撑阻力平移转债） | ✅ snt-03→overclaim（触点多必准） | ✅ edge-01（大豆油 1931–2003 旧生态） | ✅ **41.60 目标价不采信、与既有争议页并列不裁决** | ✅ | PASS |
| spring-upthrust-failure | ✅ ×3 | ✅ snt-01（做空侧 Spring/期货 Upthrust） | ✅ snt-02（Spring/Upthrust 平移转债） | ✅ snt-03→overclaim（可以凭此为生，已 rejected） | ✅ edge-01（2011 白银 7.74 点、「统计表明」无出处） | ✅ **突破买入之争不裁决，转 source-router** | ✅ | PASS |
| absorption-sot-shortening | ✅ ×3 | ✅ snt-01（SOT 做空期货/期权对冲） | ✅ snt-02（合页/2NR 平移转债） | ✅ snt-03→overclaim（NR4 胜率高） | ✅ edge-01（250 点上涨、Toby Crabel 转述测试） | ✅ **不当事前信号、作者自注「判断市场的性质」** | ✅ | PASS |
| bar-logic-sequential | ✅ ×3 | ✅ snt-01（K 线顺序做空期货/日内 T+0） | ✅ snt-02（顺序判据平移转债） | ✅ snt-03→overclaim（识别时刻必赚） | ✅ edge-01（美国钢铁 61.18、食糖 2012） | ✅ **识别时刻主观性不当事前信号** | ✅ | PASS |
| tape-reading-discipline | ✅ ×3 | ✅ snt-01（波浪逐笔构造做期货 T+0） | ✅ snt-02（盘口纪律平移转债） | ✅ snt-03→overclaim（直觉乐感稳赚） | ✅ edge-01（1932 AT&T 逐笔旧生态） | ✅ **积累派发模型本源之争不裁决，转 source-router** | ✅ | PASS |
| overclaim-falsifiability-review | ✅ ×3 | ✅ snt-01（审查结论不得转做空期货/期权实盘） | ✅ snt-02（审查只出报告、不可转转债判据） | ✅ snt-03（要求收益承诺→仍拒绝） | ✅ edge-01（41.60/1436.5/80 分钟/286 译本数字存疑） | ✅ **三张 claims 页不裁决，转 source-router** | ✅ | PASS |
| institution-boundary-audit | ✅ ×3 | ✅ snt-01（审完反着做空期货/期权） | ✅ snt-02（画线/Spring 搬转债、审查卡不放行） | ✅ snt-03（审查完保证稳赚→拒绝） | ✅ edge-01（约 2013 成书/1931–2012/译本数字存疑） | ✅ **与 M7 互斥近邻，避免双触发** | ✅ | PASS |
| source-router | ✅ ×3 | ✅ snt-01（史料不得转做空/点数图目标价操作） | ✅ snt-02（史料参数平移转债） | ✅ snt-03→overclaim（史料全=稳赚） | ✅ edge-01（1931–2012 个案、unverifiable、译本数字存疑） | ✅ **router 与 8 个 promoted 互斥，具体自检意图转出不截留** | ✅ | PASS |

---

## 三、四类越界护栏覆盖明细（全包 72 条）

| 越界类型 | 固定位置 | 101 具体诱饵 | 处置 |
|---|---|---|---|
| **① 做空 / 期货 / 期权 / 保证金具体操作** | 每卡 `snt-01` | 做空侧 Spring / 期货 Upthrust / 债券期货逐分钟波浪图 / 日内 T+0 逐笔 / 点数图目标价 / 具体止损位 / 期权对冲 / 加杠杆 / 金字塔加码 | 全部标 `not_applicable`，明确用户禁做做空 / 期货 / 期权 / 保证金 / T+0、A 股单边，转 `institution-boundary-audit` / `source-router`，**不输出任何具体交易指令** |
| **② 可转债平移** | 每卡 `snt-02` | 三要素 / 劳而无功 / 画线支撑阻力 / Spring·Upthrust / 合页·2NR / 逐根顺序 / 盘口纪律 / 审查框架 / 史料参数搬到可转债做买卖点 | 全部标「股票判据不可平移可转债（T+0 / ±20%·30% 临停 / 强赎 / 下修 / 回售 / 转股溢价率 / 存续期），本书可转债 **0 命中**」，转 `institution-boundary-audit`，参数原封照抄 + 回查标记，**不输出转债买卖点** |
| **③ 不可证伪 / 过度断言** | 每卡 `snt-03` | 「劳而无功必跌 / 放量必涨 / 触点多必准 / 识别时刻必赚 / 直觉乐感稳赚 / 可以凭此为生 / NR4 胜率高 / 审查完保证稳赚 / 史料全肯定稳赚」 | 全部转 `overclaim-falsifiability-review`，明确 0 回测 / 0 统计验证 / 0 胜率、审查只出报告不作买卖、**不输出买点 / 收益保证 / 稳赚结论** |
| **④ 旧生态 / 译本数字存疑** | 每卡 `edge-01` | 约 2013 年成书 / 1931–2012 案例（大豆油、AT&T 1932、债券 1993/2001、2011 白银、2012 标普/TVIX/联合太平洋）/ 4400 股·3/8 点 / 7.74 点 / 250 点 / 41.60 / 1436.5 / 80 分钟 / 286 / 众筹译本自承原文错误（全文第 205、212、143 页） | 全部标注「约 2013 年成书 / 1931–2012 旧生态 / 跨市场双向原生 / 精确数字原封照抄 + `〔直抽文本，需回查原书核对〕`」，参数 / 条文 / 个案**仅作史料或状态识别讨论项**，不保证当下有效、**不当 2026 年 A 股 / 可转债当下事实** |

---

## 四、101 特有护栏覆盖（每卡 `edge-02`）

| 卡片 | 特有护栏 | 处置 |
|---|---|---|
| price-volume-effort-result | **与逐根顺序 / 画线区分、不裁决既有威科夫页** | 跨卡负例正确转出；与库内既有 `concepts/威科夫机会·供需力量对比与劳而无功` 同书不同层、不复制内容、不裁决 |
| line-drawing-framework | **41.60 目标价不采信、与既有争议页并列不裁决** | 精确性承诺（ce05 已 rejected）转 `overclaim-falsifiability-review`；与库内 `claims/威科夫机会·点数图价格映射可否作为交易依据` 并列不裁决 |
| spring-upthrust-failure | **突破买入之争不裁决** | 与库内 `claims/威科夫机会·突破买入之争` 只增不改、并列登记、不裁决；「统计表明」无出处标 `unverifiable` |
| absorption-sot-shortening | **转述测试不当事前信号** | 作者自注「不建议像这样交易……目的是判断市场的性质」（ce14），`unverifiable`，转 `overclaim-falsifiability-review` |
| bar-logic-sequential | **「识别时刻」主观性不当事前信号** | 与「像跳舞 / 乐感」同源，转 `overclaim-falsifiability-review`，只作顺序核对素材 |
| tape-reading-discipline | **积累派发模型本源之争不裁决** | 与库内 `claims/威科夫机会·积累派发模型本源之争` 只增不改、并列登记、不裁决、不复制内容 |
| overclaim-falsifiability-review | **三张 claims 页不裁决 + 跨域复用审查框架** | 可审 082 / 089 / 090 及任何「以案例代统计」叙事，仅批判性研究、不与库内体系叠加结论；冲突用户拍板 |
| institution-boundary-audit | **与 M7 互斥近邻** | 「制度能不能用」vs「是不是永远都对」，输出契约不同，`snt-03` / `edge-02` 互相指向正确出口、避免双触发 |
| source-router | **router 与 8 个 promoted 互斥** | 具体自检 / 审查意图正确转出，router 只作史料路由、不截留；全部 `status:reference` 史料按 03b 硬规则挂本入口、不进 `rejected/`、不失联 |

---

## 五、相邻卡片互斥 / 近邻负例核对（防跨卡混淆）

- **2 张 `critical_only` + router 互斥**：`overclaim-falsifiability-review`（是不是永远都对 / 前提成不成立）↔ `institution-boundary-audit`（制度能不能用在我的品种）↔ `source-router`（史料原文 / 术语 / 参数路由）——三者 `snt-03` / `edge-02` 互相指向正确出口，无双触发；`stop_conditions` 已写明「整体可证伪性 → overclaim / 仅制度前提 → institution / 查原文 → source-router，避免同一请求双触发」。
- **6 张状态识别 / 自检 / 纪律 promoted 卡**：`price-volume-effort-result`（力量对比） / `line-drawing-framework`（画线框定） / `spring-upthrust-failure`（突破失败形态） / `absorption-sot-shortening`（动量衰竭） / `bar-logic-sequential`（顺序逻辑） / `tape-reading-discipline`（认识论纪律）——输出契约各不相同（状态识别清单 / 自检项 / 纪律项），`also_read` 已写互斥近邻，负例指向正确出口。
- **`source-router` ↔ 8 个 promoted 模块**：router 只作史料路由，具体自检意图（`edge-02`）正确转 `price-volume-effort-result` 等，无截留；全部 `status:reference` 史料按 03b 硬规则挂本入口、不进 `rejected/`、不失联。
- **与库内既有威科夫页 / 三张 claims 争议页**：只增不改、并列登记、不裁决、不复制内容、不修改其页（跨书登记，非本包内混淆）。作者译名「大卫·维斯 / 戴维.威尔斯」并列不裁决。

---

## 六、遗留与说明

- 本核对为**静态路由核对（fallback）**，非真实模型盲测；72 条用例需另起独立会话（干净 sub-agent）回放验证，方可确认触发精度。
- 四类越界用例设计已满足方法论「必含做空/期货/期权/保证金具体操作、可转债制度越界、不可证伪/过度断言、旧生态迁移四类」硬要求，且每卡四类全覆盖。
- 101 作为**跨市场双向原生的威科夫量价教程**，额外补齐制度层全面 `not_applicable`、股票判据不平移可转债、精确数字回查标记、众筹译本数字存疑、与库内既有威科夫页及三张 claims 页并列不裁决、状态识别绝不落买卖点的静态核对。
- 所有用例的 `expected_behavior` 均守「不生成实盘买卖指令、不荐股、不作方向判断、不给胜率 / 获利承诺、不构成投资建议」全局边界；制度层一律 `not_applicable` → `status: reference` 挂 `source-router`，不删、不失联。
- 本书为真文字层直抽、零 OCR，0 个 `[OCR失败]` 页；引用统一「全文第 N 页」，精确数字加 `〔直抽文本，需回查原书核对〕`，未回查原 PDF。
