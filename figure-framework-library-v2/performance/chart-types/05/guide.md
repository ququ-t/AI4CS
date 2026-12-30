# 05 零心差值条 · Diverging delta bars

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-05) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 1 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=1)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示消融实验](../../performance-chart-guidance.md#intent)。字段可用 condition, score_ref, score_new, unit, difference_rule。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。窄栏。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-05"></a>

#### 05　零心差值条（Diverging delta bars）

`delta_bar`　建议版面 窄栏　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R02](../../performance-chart-guidance.md#ref-02)

**性能重点与适用场景**　突出相对参照的增益、损失及其大小。适合分数接近、不同任务涨跌不一、消融后发生回退，或读者需要快速找出例外的情形。

**所需数据**　每项保留原始值、基准身份、差值方向与单位。不同单位、不同参照设计要分组。若混用越高与越低越好的指标，先决定画原始差还是统一改善量。

**绘制步骤**

1. 逐行配对并用原始精度计算差值。先手算一项改善、一项退步。若是分数差、百分点差和相对百分比变化，必须分别标识。
2. 横轴以零为参照，优先按最大绝对值向两侧留出等宽范围。若使用非对称范围，两侧每单位像素长度仍须一致。
3. 按符号从零线向左右延伸条形。在条端外侧加正负号和数值。持平项用零线上的短标记和 0，缺测显示 NA。
4. 原值重要时在条形旁对齐两列数字，表头标出方法名。组内按任务顺序或预先宣布的排序组织，避免把负向结果移出视野。

- **首页图**　原始分数列和差值条共享行高，方法名只放在组头。轴和正负号已足以说明方向时可省去颜色图例。
- **正文实验图**　有原始配对数据时，另给差值区间或按任务分层展示。若仅有汇总差值，不添加虚构误差线。
- **数值示例**　参照 71.8%、本文 74.6%，原始差为 +2.8 pp。另一任务从 53.6% 到 52.2%，画向左的 −1.4 pp，其长度为前者一半。
- **核验与换图**　每根条的像素长度除以差值绝对值应相同。若读者只关心两个原始水平，优先 03 或 04。
- **英文检索词**　`diverging bar chart` · `delta plot` · `percentage point change`
- **认图依据**　条从同一条零线向相反方向展开，数值是相对参照的变化。

[返回本类](../../performance-chart-guidance.md#group-01) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
