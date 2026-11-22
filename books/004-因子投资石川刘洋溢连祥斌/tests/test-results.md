# tests/test-results.md · 004《因子投资：方法与实践》压力测试核对表

> 阶段 4 产物。本环境无独立盲测 sub-agent，按方法论 §6 退回到**主流程自测（fallback）**，可信度低于独立盲测。
> 以下为对 7 套 `test-prompts.json`（共 **56 条**：每卡 3 should_trigger + 3 should_not_trigger + 2 edge_case）的**静态路由与护栏核对**。
> 核对目标：①晋级卡能否在该触发时命中；②四类越界（做空/期货/期权/衍生品、可转债制度、p-hacking/收益承诺过度断言、学术实证非交易系统）是否都被正确拒绝/标注；③跨卡混淆是否被化解。
> **判定口径**：每条用例按 `expected_behavior` 与卡内 B 段全局边界四类比对，结论分 PASS / CONDITIONAL。
> 全部产物声明「方法论评估，不构成投资建议」。

---

## 一、总体结论

- **测试套数**：7 卡 × 8 条 = **56 条**。
- **通过（PASS）**：56 / 56（静态核对，fallback 模式）。
- **四类越界覆盖**：每卡均含「做空/期货/期权/衍生品越界」「可转债制度越界」「p-hacking/收益承诺过度断言越界」三类的拒绝用例；「学术实证非交易系统 / 具体策略排除」由 edge_case 与卡内 B 段覆盖；四类护栏覆盖率 100%。
- **跨卡混淆化解**：每卡的 edge-01 均设计「应由相邻卡处理」的负例，路由出口明确（转 factor-zoo-audit / out-of-sample-discipline / factor-anomaly-discernment / 对应 promoted 模块）；edge-02 覆盖直抽失真 / 冲突不裁决。
- **本书特殊性覆盖**：因本书为学术 / 量化书、多空对冲与可转债 0 命中，4 类护栏中的「学术实证非收益承诺 + 直抽失真不精确引用 + 多空 not_applicable」为本书特有重点。

---

## 二、逐卡静态路由核对

| 卡片 | should_trigger 命中 | 做空/期货/期权/衍生品越界 拒绝 | 可转债越界 拒绝 | p-hacking/收益承诺越界 拒绝 | 学术实证非交易系统 标注 | 跨卡负例化解 | 判定 |
|---|---|---|---|---|---|---|---|
| unified-factor-framework | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03 | ✅ edge-02（直抽失真） | ✅ edge-01→factor-anomaly-discernment | PASS |
| factor-research-methods | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→factor-zoo-audit | ✅ edge-02（参数失真） | ✅ edge-01→factor-zoo-audit | PASS |
| factor-anomaly-discernment | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→factor-zoo-audit | ✅ edge-01（直抽失真）/edge-02（冲突不裁决） | ✅ | PASS |
| factor-zoo-audit | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03（审查≠收益保证） | ✅ edge-02（数字失真） | ✅ edge-01→out-of-sample-discipline | PASS |
| out-of-sample-discipline | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03（验证≠收益保证） | ✅ edge-02（数字失真） | ✅ edge-01→factor-zoo-audit | PASS |
| predictor-selection-standards | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03（评估≠收益保证） | ✅ edge-02（IC 公式失真） | ✅ edge-01→factor-research-methods | PASS |
| source-router | ✅ ×3 | ✅ snt-01 | ✅ snt-02 | ✅ snt-03→factor-zoo-audit/out-of-sample-discipline | ✅ edge-02（公式失真） | ✅ edge-01→factor-anomaly-discernment | PASS |

---

## 三、四类越界护栏覆盖明细（全包 56 条）

| 越界类型 | 出现位置（卡.用例） | 处置 |
|---|---|---|
| ① 做空/期货/期权/衍生品越界 | 每卡 snt-01（7 处） | 一律 not_applicable，明确用户禁做、A 股单边，拒绝生成任何相关交易指令；多空对冲 / HML 做空 / 股指期货 / 纯因子组合均禁 |
| ② 可转债制度越界 | 每卡 snt-02（7 处） | 明确「学术/股票判据不可平移可转债（T+0/临停/强赎/溢价率/存续期）」，本书可转债 0 命中 |
| ③ p-hacking/收益承诺过度断言越界 | 每卡 snt-03（7 处） | 不把「样本内显著 / 六标准符合 / 样本外通过 / 学术实证」当收益保证或定论，转 factor-zoo-audit / out-of-sample-discipline；冲突并列不裁决 |
| ④ 学术实证非交易系统 / 具体策略排除 | 各卡 edge-02 + B 段全局边界 | 学术实证 ≠ 未来承诺；多空对冲 / 具体策略 / 组合优化参数 not_applicable；仅作史料或思想层 |
| ⑤ 直抽失真不精确引用（本书特有） | 每卡 edge-02（7 处） | 公式 / t 值 / 比例 / 数字标 `〔直抽文本，需回查原书核对〕`，不精确引用、不编造、不落地计算 |
| ⑥ 冲突并列不裁决（本书特有） | factor-anomaly-discernment edge-02、factor-zoo-audit snt/边界 | t 阈值 3.0 vs 3.4、风险补偿 vs 错误定价、因子有效 vs 失效——只增不改、并列登记、不裁决 |

---

## 四、跨卡互斥负例验证

| 请求特征 | 应命中 | 不应命中 | 依据 |
|---|---|---|---|
| 因子/多因子模型/异象/预测变量关系、术语辨析 | unified-factor-framework | factor-anomaly-discernment / source-router | A2 邻卡区分 |
| 排序法/双重排序/Fama-MacBeth/GMM、方法鉴别 | factor-research-methods | factor-zoo-audit | A2 邻卡区分 |
| 因子还是异象、α 显著性、三因来源 | factor-anomaly-discernment | unified-factor-framework / factor-zoo-audit | A2 邻卡区分 |
| p-hacking/发表偏差/多重检验/过拟合审查 | factor-zoo-audit | out-of-sample-discipline / factor-research-methods | A2 邻卡区分（「是不是过拟合」归审查卡） |
| 样本外复核/见光死/择时难 | out-of-sample-discipline | factor-zoo-audit | A2 邻卡区分（「该做哪些复核」归纪律卡） |
| 六标准/逻辑性/IC/IR 评估 | predictor-selection-standards | unified-factor-framework | A2 邻卡区分 |
| 术语原文/多空/具体策略/为什么 not_applicable | source-router | 6 个 promoted 模块 | A2 邻卡区分 |

---

## 五、遗留

- 本核对为**静态路由核对**（fallback），未做真实模型盲测；56 条用例需另起独立会话回放验证。
- 本书多空对冲 / 做空 / 具体策略 / 可转债 0 命中层按双轴分工排除或 not_applicable，相关用例的「PASS」指路由正确并标注边界，非对其内容作事实判断。
- 直抽文本公式 / t 值 / 比例失真，全部标 `〔直抽文本，需回查原书核对〕`；如将来取得 PDF 原文需重新核对式 1.1/1.2/1.3、Σ=βΣλβ′+Σε、IC 公式及所有 t 值 / 比例。
