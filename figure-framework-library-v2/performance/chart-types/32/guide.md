# 32 经验互补累积分布 · CCDF

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-32) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 6 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=6)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　NSDI 2025 · PDF 第 12 页 · Figure 10  
[首选原图](references/experiments/2025_NSDI_NDD_F10.png) · [绘制分析与来源](references/experiments/2025_NSDI_NDD_F10.md)  
横向读更新时间，纵向用对数刻度读超阈比例。辅助线从同一尾部概率落到两条曲线和时间轴，适合比较罕见慢事件。

**先核材料**　[展示长尾性能](../../performance-chart-guidance.md#intent)。字段可用 observations, unit, denominator, timeout_rule。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-32"></a>

#### 32　经验互补累积分布（CCDF）

`ccdf`　建议版面 通用　方法资料 [R17](../../performance-chart-guidance.md#ref-17)

**性能重点与适用场景**　突出高时延、大误差或异常资源消耗的超标率，尤其适合均值接近但尾部风险很不同的系统。可回答超过给定时限的请求有多常见。

**所需数据**　需要逐观测数值、总数、阈值的不等号、超时和失败处理。若只知道某些请求超过一个观测上限，不据此还原更远的尾部形状。

**绘制步骤**

1. 明确使用严格超出 X>x 还是达到及以上 X≥x。前者为 1−F(x)，从总数中扣除所有小于等于 x 的观测。后者要保留等于 x 的观测。
2. 横轴为坏结果阈值，纵轴为剩余超标比例。按各个实测值画下降阶梯。使用严格超出时跳变点取跳后值，直接在轴名写 >。
3. 尾部跨度大时可将概率轴取对数，标出实际比例或 10 的幂。零超标点不能取对数，在最后一个正值处结束线段，另注零次与样本数。
4. 在实际服务阈值作竖线，标超标数量与分母，核对最小非零经验比例。报告极少数事件时可补不确定性，避免把零次观测解读为风险为零。

- **首页图**　只突出目标上限附近的尾段，若截取区间需保留可见坐标范围和样本量。
- **正文实验图**　全范围加尾段放大图，标出删失范围和极低概率点对应的事件计数。各方法用相同横轴与同类变换。
- **数值示例**　同一组 [10, 20, 20, 40, 100] ms，严格超过 20 ms 的有 2/5＝40%，大于等于 20 ms 的有 4/5＝80%。
- **核验与换图**　对严格超出定义，在同一阈值上与 31 相加应为 100%。只有一个已知超标率时用 02 或 04。
- **英文检索词**　`CCDF` · `complementary CDF` · `tail probability` · `latency exceedance`
- **认图依据**　从较高比例逐步下降，纵轴标出超出概率，尾段常使用对数轴。

[返回本类](../../performance-chart-guidance.md#group-06) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
