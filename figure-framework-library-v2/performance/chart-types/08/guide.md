# 08 差值热力图 · Diverging heatmap

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-08) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 2 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=2)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示多方法、多数据集结果](../../performance-chart-guidance.md#intent)。字段可用 configuration, dataset, reference, delta, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.25–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-08"></a>

#### 08　差值热力图（Diverging heatmap）

`delta_heatmap`　建议版面 通用　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R04](../../performance-chart-guidance.md#ref-04)

**性能重点与适用场景**　突出比较方法相对参照的收益区域、退化区域和相互抵消的结果。适合看不同压缩率、模型版本或配置跨任务是否稳定获益。

**所需数据**　每个格子有可追踪的参照值或经过定义的差值。记录行列条件、基准版本、单位和方向。基线逐列变化时明确列头，不能隐去参照身份。

**绘制步骤**

1. 在同一任务、设置与预算内算差。原始差和统一朝向的改善量任选一种并写在标题。若指标单位不同，分块使用独立色标。
2. 以配置为行、任务为列。选择覆盖全部绝对差值的范围，令 0 对应中性浅色，同幅度正负值使用对称的明度变化。
3. 每格写出带符号的数值，必要时用 +、−、0 辅助色觉辨认。NA 与持平使用不同标记。色条中间标零，端点标实际范围与单位。
4. 若有极端值压缩其余差异，优先按有意义的条件分面。确需饱和截色时用端点符号、格内实数和图注指出超界值。

- **首页图**　可把单个配置对五项任务的差值压成一条色带，但保留所有正负号和基线身份。
- **正文实验图**　与 07 共用行列顺序并排，让读者能区分高绝对水平与大幅改善。可增加独立的实际效应阈值标记。
- **数值示例**　同一行差值为 +3、+2、−4、−1、+6 pp。使用 −6 至 +6 的对称色域。−4 比 +2 更深，但色相相反。
- **核验与换图**　随机选一个负格用原始分数反算。若使用排名替代数值，须独立标注名次，不能将名次差解释成性能差。
- **英文检索词**　`delta heatmap` · `improvement matrix` · `change over baseline`
- **认图依据**　行列定位实验条件，中性中心表示零差，正负区使用不同色相。

[返回本类](../../performance-chart-guidance.md#group-02) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
