# 29 点区间图／森林图 · Dot and whisker plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-29) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 5 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=5)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示数值分布](../../performance-chart-guidance.md#intent)。字段可用 condition, estimate, lower, upper, interval_type。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。窄栏。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-29"></a>

#### 29　点区间图／森林图（Dot and whisker plot）

`point_interval`　建议版面 窄栏　方法资料 [R13](../../performance-chart-guidance.md#ref-13)、[R16](../../performance-chart-guidance.md#ref-16)、[R35](../../performance-chart-guidance.md#ref-35)

**性能重点与适用场景**　突出估计值的大小、方向和精度，适合多数据集效应、运行均值区间或相对加速比。读者能同时看出哪项变化大、哪项仍有较大不确定性。

**所需数据**　每行需要估计量、上下界、单位、区间性质与计算方法、样本或运行数。区分标准差、标准误、置信区间和预测区间。只知道区间时不反推原始样本。

**绘制步骤**

1. 每个任务占一行。原始差使用线性轴与零参考线，正比值常用对数轴与 1× 参考线。若展示单组均值，可只标实质阈值。
2. 在同一行把下界和上界投影到数轴，用细线连接，必要时加端帽。在估计值处放实点。区间不对称时保留真实端点。
3. 多方法同一任务时在行内上下错开并保持一致顺序。区间超出画布时优先扩展轴，必要时用越界箭头配真实边界值。
4. 右侧窄列可写估计值及上下界，图注说明区间等级与计算单位。只有经过定义的合并分析才放汇总菱形，点面积表达权重时要给出权重定义。

- **首页图**　保留一条共同参考线和最关键的几行，优先给效应值与区间定义。读者想看精度时不要删掉端点。
- **正文实验图**　报告所有组、各组 n、估计方法和依赖结构。多重比较的推断规则另行说明。
- **数值示例**　两个数据集改善分别为 +2.1 pp，95% CI [0.8, 3.4] 和 +0.6 pp，95% CI [−0.5, 1.7]。第二条跨零，不能据此声称等效。
- **核验与换图**　原始组均值的区间重叠不能直接回答配对差异是否成立。若需配对效应，用配对差区间或 30。无区间时改 02 或 05。
- **英文检索词**　`forest plot` · `dot and whisker` · `effect size confidence interval`
- **认图依据**　每行有一个点估计和对应上下界，通常共用一条无差异参考线。

[返回本类](../../performance-chart-guidance.md#group-05) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
