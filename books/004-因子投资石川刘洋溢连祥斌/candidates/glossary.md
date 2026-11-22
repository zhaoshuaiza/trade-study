# 候选池 · 术语（glossary）— 004《因子投资：方法与实践》

> 阶段 1 并行提取 · 术语提取器产出。源：`raw/distilled/004因子投资 (石川, 刘洋溢, 连祥斌)-全文.txt`（直抽，423 页）。
> 口径：每条标 `layer` + `applicability`；作者定义（原文措辞，全文页）+ 处置。引用「全文第 N 页」；数字 / 公式标 `〔直抽文本，需回查原书核对〕`。

---

### g01 因子 factor
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：众多资产共同暴露的某种系统性风险，是收益率背后的驱动力；因子收益率是该风险的风险溢价 / 风险补偿 / 共性收益（全文第 10 页）。
- **处置**：→ `unified-factor-framework`；思想层，不落买卖点。

### g02 多因子模型 multi-factor model
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：因子预期收益率 + 资产在因子上的暴露构成，研究预期收益率的（横）截面差异（全文第 8–9 页）。〔直抽文本，公式需回查原书核对〕
- **处置**：→ `unified-factor-framework` 核心框架。

### g03 因子暴露 / 载荷 β factor exposure/loading
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：资产对因子的敏感程度；CAPM 中 βi=cov(Ri,RM)/var(RM)（全文第 8 页）。〔直抽文本，公式需回查原书核对〕
- **处置**：→ `unified-factor-framework`；参数原封、不迁移可转债。

### g04 因子溢价 λ factor risk premium
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：因子预期收益，也称因子风险溢价 / 风险补偿（全文第 8 页）。
- **处置**：→ `unified-factor-framework`；思想层。

### g05 异象 anomaly
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：实际预期收益率与多因子模型隐含预期收益率之差 αi 显著不为零的资产（全文第 10 页）。
- **处置**：→ `factor-anomaly-discernment` 核心概念。

### g06 定价误差 / α pricing error
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：实际与模型隐含预期收益之差；源于模型设定偏误（遗漏因子）或抽样误差（全文第 9 页）。
- **处置**：→ `factor-anomaly-discernment`；审查卡辨析异象三因。

### g07 CAPM 资本资产定价模型
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：E[Ri]−Rf=βi(E[RM]−Rf)，最简单的线性因子模型，市场组合即市场因子（全文第 8 页）。〔直抽文本，公式需回查原书核对〕
- **处置**：→ `unified-factor-framework`（理论起点）。

### g08 APT 套利定价理论
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：Ross（1976）在 CAPM 基础上构建的线性多因子定价模型（全文第 8 页）。
- **处置**：→ `unified-factor-framework`。

### g09 投资组合排序法 portfolio sort
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：按变量对股票排序构建投资组合以检验因子的方法（全文第 28 页）。
- **处置**：→ `factor-research-methods`；思想层，不生成选股动作。

### g10 Fama–MacBeth 回归
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：截面回归估计因子溢价的方法（全文第 52 页附近）。
- **处置**：→ `factor-research-methods`；思想层。

### g11 Newey-West 调整
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：处理序列相关与异方差的稳健标准误调整（全文第 52 页附近）。
- **处置**：→ `factor-research-methods`；思想层。

### g12 GMM 广义矩估计
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：Hansen（1982）提出，最初检验 CCAPM，广泛用于检验多因子模型（全文第 88 页附近）。
- **处置**：→ `factor-research-methods`；思想层。

### g13 因子动物园 factor zoo
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：Cochrane（2011）讽刺学术界挖出数百因子、多数是过拟合产物（全文第 18–19、225 页）。
- **处置**：→ `factor-zoo-audit`（critical_only）核心；审查工具，不作买卖。

### g14 p-hacking / 数据窥探 data snooping
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：查看数据后才提出假设、为追求低 p 值操纵数据处理直到显著（全文第 18、225–227 页）。
- **处置**：→ `factor-zoo-audit`；审查工具。

### g15 发表偏差 publication bias
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：学者更愿花时间找低 p 值因子、只发「最显著」成果（全文第 227 页）。
- **处置**：→ `factor-zoo-audit`；审查工具。

### g16 多重假设检验 multiple hypothesis testing
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：同时检验大量假设导致假阳性膨胀，需提高 t 值阈值（全文第 18–19 页）。
- **处置**：→ `factor-zoo-audit`；阈值 3.0 vs 3.4 并列不裁决。

### g17 样本外 out-of-sample
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：未用于挖掘 / 发表后的数据；样本内显著因子常样本外「见光死」（全文第 19、224 页）。
- **处置**：→ `out-of-sample-discipline` 核心；纪律自检。

### g18 预测变量 return predictor
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：能预测股票收益率的量价 / 财务变量；本书不用「阿尔法因子」称呼，统称预测变量（全文第 293–294 页）。
- **处置**：→ `predictor-selection-standards` + `unified-factor-framework`（术语辨析）。

### g19 IC / IR 信息系数 / 信息比率
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：IC=corr(zit, Rit+1)，衡量预测变量与未来收益相关性；IR 衡量预测稳定性（全文第 300 页附近）。〔直抽文本，公式需回查原书核对〕
- **处置**：→ `predictor-selection-standards`；思想层，不落具体阈值。

### g20 Smart Beta
- **layer**: idea ｜ **applicability**: transferable
- **作者定义**：透明、低成本复制因子组合，本质利用因子预测股票收益率的能力（全文第 291 页）。
- **处置**：→ `unified-factor-framework` / `predictor-selection-standards`（本质认知）；不推荐具体产品 / ETF。

---

**术语类候选合计**：20 条（g01–g20）。全部 `layer: idea` / `applicability: transferable`（思想层 / 审查 / 纪律 / 评估）。
**归属统计**：→ unified-factor-framework 8 条（g01–g04、g07、g08、g18、g20 中 g18/g20  overlaps）；→ factor-research-methods 4 条（g09–g12）；→ factor-anomaly-discernment 2 条（g05–g06）；→ factor-zoo-audit 4 条（g13–g16）；→ out-of-sample-discipline 1 条（g17）；→ predictor-selection-standards 2 条（g18、g19）。具体归属以 `destinations.json` 为准（每候选恰好一个去向）。
