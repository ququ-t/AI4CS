# 07 数值热力图 · Annotated heatmap

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-07) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 2 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=2)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示多方法、多数据集结果](../../performance-chart-guidance.md#intent)。字段可用 method, dataset, metric, score, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.25–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-07"></a>

#### 07　数值热力图（Annotated heatmap）

`heatmap`　建议版面 通用　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R04](../../performance-chart-guidance.md#ref-04)

**性能重点与适用场景**　突出多种方法在多个 benchmark 上的绝对水平、整列最佳值和整行的稳定性。适合 4 种方法 × 5 个数据集这类需要同时保留 20 个精确数值的结果区。

**所需数据**　按方法和数据集建立唯一单元格，记录单位、目标方向、评测拆分与缺失原因。跨列颜色可比需要同一含义的标尺，仅仅都写成百分数还不充分。

**绘制步骤**

1. 列放短数据集名，行放方法。将长名放行侧以节省标题高度。固定本文所在行和列的阅读顺序，必要时按任务族留细小间隔。
2. 统一指标时定义共享的单调色阶并标出范围。如果各列只适合内部比较，分别归一、明确注明“列内着色”，保留原数值。全列相同时使用同一中性色。
3. 每格铺等大的色块，在中心以等宽数字或表格数字标出实测值。按明度切换字色。最优值可加粗，按原精度处理并列。缺测位置用空心纹理或 NA。
4. 在上边或右端只放一次方向和色阶图例。检查逐列最大值或最小值，确认颜色没有把低延迟误标为差表现。

- **首页图**　直接使用行列标签和一条色标。每格只留能区分实际差距的小数位。某一列量纲不同就单独成面板。
- **正文实验图**　可增加分块表头、独立均值列和误差说明。均值只在定义明确时加入，避免把均值列再次计入平均。
- **数值示例**　同一列 A、B、C、本文为 61、63、79、87 分，本文格最深。另一列若为 55、74、72、70，最深格应属于 B。
- **核验与换图**　抽查两个已知格的位置和颜色。若精确查值优先且颜色无法统一，使用[纯数值矩阵](../../performance-chart-guidance.md#v01)。若只需比较与同一基准的差距，转 08。
- **英文检索词**　`annotated heatmap` · `results matrix` · `table heatmap`
- **认图依据**　两条类别轴构成规则方格，格内有数字，颜色代表得分。

[返回本类](../../performance-chart-guidance.md#group-02) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
