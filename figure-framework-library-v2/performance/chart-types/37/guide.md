# 37 混淆矩阵 · Confusion matrix

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-37) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 7 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=7)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示分类性能](../../performance-chart-guidance.md#intent)。字段可用 actual_class, predicted_class, count, normalization。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.25–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-37"></a>

#### 37　混淆矩阵（Confusion matrix）

`confusion`　建议版面 通用　方法资料 [R20](../../performance-chart-guidance.md#ref-20)

**性能重点与适用场景**　突出哪些真实类别被错分到哪些预测类别，适合解释某一类召回下降、方向性混淆或有针对性的分类改进。通常按一个确定的预测规则统计。

**所需数据**　需要逐样本真值和预测类别，或完整混淆计数。声明行列朝向、类别顺序、阈值和忽略类。多标签任务可按类构造多个二分类矩阵。

**绘制步骤**

1. 建立真实类为行、预测类为列的矩阵，单次预测在对应格加一。未识别、拒绝或其他类按协议另设列。行列使用同一类别顺序以对齐对角线。
2. 选计数、按真实类归一或按预测类归一。按行除以行和可读各类去向，按列除以列和可读各预测类来源。分母为空时标为不可计算。
3. 使用单向色阶，并标 counts、row % 或 column %。格内数值根据底色调整字色。多方法并排时统一顺序、色域和归一规则。
4. 在行头补各类样本量，标一两个关键非对角格。若展示两种方法逐格之差，使用 08 的零心色阶，重新说明对角与非对角的变化含义。

- **首页图**　类别少时保留全矩阵。类别多时展示预先说明的关键子块和其他类汇总，保留原始分母，说明去向是否完整。
- **正文实验图**　同时给计数与归一视图或附原始矩阵。检测任务另写匹配阈值、漏检和重复检测的归属规则。
- **数值示例**　真实 B 有 100 个，预测 A、B、C 分别为 17、72、11。B 行写 17%、72%、11%，B 类召回为 72%，无法只由这一行推出精确率。
- **核验与换图**　计数总和应与纳入样本数一致，非空归一行或列加总约为 100%。若关心阈值扫过后的表现，改 38 或 39。
- **英文检索词**　`confusion matrix` · `normalized confusion matrix` · `class-wise errors`
- **认图依据**　行列分别是真值和预测类别，非对角格具有明确的错分方向。

[返回本类](../../performance-chart-guidance.md#group-07) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
