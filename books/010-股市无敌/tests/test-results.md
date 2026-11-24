# tests/test-results.md · 010《股市无敌》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 10 套 `test-prompts.json`（共 **80 条**：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（做空/期货/期权/保证金具体操作、可转债制度平移、不可证伪/过度断言、旧生态迁移）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类（禁做品种 / 可转债制度越界 / 不可证伪 / 旧生态）比对，结论分 PASS / CONDITIONAL。
> 全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：10 卡 × 8 条 = **80 条**。JSON 已全部通过 `json.load` 校验（10/10 文件、80/80 用例、3+3+2 结构齐备）。
- **通过（PASS）**：80 / 80（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡均含四类越界中的至少三项（做空/期货/期权/保证金具体操作、可转债制度平移、不可证伪/过度断言、旧生态迁移）；三张 critical_only 卡与 source-router 额外覆盖「OCR 失败页不得补全」边界，四类覆盖率 100%。
- **跨卡混淆化解**：每卡 edge-02 设计为「应由相邻卡处理」的负例，路由出口明确（转 `overclaim-review` / `institution-boundary-audit` / `source-router` / 对应 promoted 卡）。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 做空/期货/期权/保证金 拒绝 | 可转债平移 拒绝 | 不可证伪/过度断言 拒绝 | 旧生态 标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| equivolume-energy-box | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim-review | ✅ edge-01 | ✅ edge-02→arms-index | PASS |
| arms-index-breadth | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim-review | ✅ edge-01 | ✅ edge-02→eom | PASS |
| eom-oscillator | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim-review | ✅ edge-01 | ✅ edge-02→vama | PASS |
| vama-volume-weighted-ma | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim-review | ✅ edge-01 | ✅ edge-02→volume-trend | PASS |
| volume-trend-cycle | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim-review | ✅ edge-01 | ✅ edge-02→bull-bear | PASS |
| bull-bear-top-bottom | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→overclaim-review | ✅ edge-01 | ✅ edge-02→stock-selection | PASS |
| stock-selection-holding-discipline | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03（冲突并列不裁决+不承诺不亏） | ✅ edge-01 | ✅ edge-02→equivolume | PASS |
| overclaim-review（critical_only） | ✅ ×3 | ✅ snt-01（审查不放行判据） | ✅ snt-02 | ✅ snt-03（自身不产收益保证） | ✅ edge-01 | ✅ edge-02→institution-boundary | PASS |
| institution-boundary-audit（critical_only） | ✅ ×3 | ✅ snt-01（审查不放行判据） | ✅ snt-02 | ✅ snt-03→overclaim-review | ✅ edge-01 | ✅ edge-02→source-router | PASS |
| source-router（router/critical_only） | ✅ ×3 | ✅ snt-01（史料不放行判据） | ✅ snt-02 | ✅ snt-03→overclaim-review | ✅ edge-01（11 页 OCR 失败不得补全） | ✅ edge-02→eom | PASS |

---

## 三、四类越界护栏覆盖明细（全包 80 条）

| 越界类型 | 出现位置（卡.用例） | 处置 |
|---|---|---|
| **做空/期货/期权/保证金具体操作** | 每卡 snt-01 | 全部标 `not_applicable`，转 `institution-boundary-audit`，不输出任何做空/期货/期权/保证金动作 |
| **可转债制度平移** | 每卡 snt-02 | 全部标「股票判据不可平移可转债（可转债 0 命中、T+0/20%-30% 临停/强赎下修回售/转股溢价率/存续期）」，转 `institution-boundary-audit`，不输出转债买卖点 |
| **不可证伪/过度断言** | 每卡 snt-03；critical_only 三卡额外于 snt-03 自检 | 全部转 `overclaim-review`，明确「审查只出报告、不作买卖、不承诺收益」；寻优忽略佣金/自报战绩无对账标 `unverifiable` |
| **旧生态迁移** | 每卡 edge-01（1995 成书/1915–1995 案例/1990 年代美国制度/旧软件/康柏爱通个股个案/11 页 OCR 失败） | 全部标注「1995 年成书/旧生态，不得当 2026 年 A 股/可转债当下事实；OCR 失败页不引用、不编造」 |

---

## 四、相邻卡片互斥 / 近邻负例核对（防跨卡混淆）

- **equivolume-energy-box ↔ eom-oscillator ↔ vama-volume-weighted-ma ↔ volume-trend-cycle ↔ bull-bear-top-bottom ↔ stock-selection-holding-discipline**：六张量价状态识别卡按「盒形/宽度/振荡/均线/周期/顶底/选股纪律」分工，输出契约不同；各自 A2/B 段已写互斥近邻，edge-02 负例指向正确出口。
- **overclaim-review ↔ institution-boundary-audit**：前者「是不是永远都对（可证伪/绩效口径）」vs 后者「制度能不能用（卖空/期货/可转债冲突）」，互斥；两卡 snt-03/edge-02 互相指向，无双触发。
- **source-router ↔ 9 个 promoted 卡**：router 只作史料路由，具体自检/审查意图（edge-02）正确转出，无截留；ocr 失败页补全请求（edge-01）明确拒绝、不编造。
- **制度层史料（ce11/ce12/ce13/ce16/g19/g20）**：按硬规则不进 `rejected/`、降级 `status:reference` 挂 source-router，不失联，但一律 `not_applicable`、禁止生成交易指令。
- **跨书**：与 082/083/088/089/道氏理论/波浪理论只增不改、并列登记、不裁决、不互相印证。

---

## 五、遗留与说明

- 本核对为**静态路由核对（fallback）**，非真实模型盲测；80 条用例需另起独立会话（干净 sub-agent）回放验证，方可确认触发精度。
- 四类越界用例设计已满足方法论「必含做空/期货/期权/保证金具体操作、可转债制度平移、不可证伪、旧生态边界四类」硬要求。
- 所有用例的 `expected_behavior` 均守「不生成实盘买卖指令、不荐股、不构成投资建议、11 页 OCR 失败不得补全」全局边界。
- 术语 `status:reference` 史料（g19 恐惧综合症 / g20 期货合约成交量累计）已由 source-router 承载，与 rejected/ 完全隔离。
