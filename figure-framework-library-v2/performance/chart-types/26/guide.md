# 26 箱线图 · Box plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-26) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 5 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=5)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　PVLDB 18(11) 2025 · PDF 第 12 页 · Figure 6(b)  
[首选原图](references/experiments/26_2025_Otaki_F6b_full.png) · [同图局部](references/experiments/26_2025_Otaki_F6b.png) · [绘制分析与来源](references/experiments/26_2025_Otaki_F6b.md)  
看完整图顶端图例和中间的 (b)。五档操作配比各放三种配置，箱体和中线分别给出四分位范围和中位数。原图须端取第 2 和第 98 百分位，新图需写清自己的定义。

**先核材料**　[展示数值分布](../../performance-chart-guidance.md#intent)。字段可用 group, q1, median, q3, whiskers, whisker_rule。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-26"></a>

#### 26　箱线图（Box plot）

`box`　建议版面 通用　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R14](../../performance-chart-guidance.md#ref-14)、[R34](../../performance-chart-guidance.md#ref-34)、[R36](../../performance-chart-guidance.md#ref-36)

**性能重点与适用场景**　突出典型值、中央一半的波动和潜在离群观测。适合比较多个方法的重复时延、逐样本误差或多次训练结果，也便于查看分布不对称。

**所需数据**　需要原始观测，或可核验的中位数、上下四分位数、须端和离群点信息。预先指定分位数算法、须的定义、样本数与缺失处理方法。

**绘制步骤**

1. 按组计算 Q1、Q2、Q3 和 IQR＝Q3−Q1。常用规则的两侧界限为 Q1−1.5×IQR、Q3+1.5×IQR。找出界限内最小和最大的实际观测。
2. 每组在相同数轴上从 Q1 画到 Q3 形成箱体，在 Q2 处画对比清楚的中位线。默认各箱同宽，若用宽度表达样本数需单列图例。
3. 从两端箱边分别连到上一步找到的实际观测，加短端帽。超过须端的观测单独画点。若采用 P5–P95 等其他须规则，直接标注。
4. 按有意义的条件顺序或中位数排列，给出单位和各组 n。小样本可叠加稀疏原点。IQR 为零时保留重合的线和实际点，不人为撑开箱体。

- **首页图**　横向并列少数方法，仅强调中位数和关键离群点。保留说明须规则的短注。
- **正文实验图**　增加分面、原始点和各组样本量，说明离群观测是否进入其他统计量。若关注 P99，再画 33。
- **数值示例**　对 1、2、3、4、5、6、7、8、20 使用线性分位数，箱体为 3–7，中位数 5。上界 13，上须止于 8，20 单独画点。
- **核验与换图**　须端必须符合图注所述规则。四分位距不能当成均值置信区间。每组只有几次运行时优先 25。
- **英文检索词**　`box-and-whisker plot` · `boxplot` · `latency distribution`
- **认图依据**　箱体编码四分位距，箱内横线编码中位数，箱外有须和可能的离群点。

[返回本类](../../performance-chart-guidance.md#group-05) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
