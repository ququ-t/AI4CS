# 01 分组柱状图 · Grouped bars

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-01) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 1 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=1)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[比较不同方法的性能](../../performance-chart-guidance.md#intent)、[展示消融实验](../../performance-chart-guidance.md#intent)。字段可用 method, condition, score, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 2，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 5.9–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-01"></a>

#### 01　分组柱状图（Grouped bars）

`grouped_bar`　建议版面 通用　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R02](../../performance-chart-guidance.md#ref-02)

**性能重点与适用场景**　要看相同任务下不同方法的实际水平，以及领先关系是否随离散条件改变。适合准确率、成功率、显存、耗时、吞吐等有实际零点的量，尤其适合用少量方法对比多个基准。

**所需数据**　每条记录对应一个条件与一个方法，包含指标值和单位。固定方法顺序，明确重复运行采用哪个统计量。缺项保留空位并注明原因。

**绘制步骤**

1. 横轴放数据集或离散任务，纵轴放同一指标和单位。在有意义的零点建立基线，上界容纳最高柱、误差线与标签。负数延伸至零线下方。
2. 将每个条件划为等宽组。可先让柱组占类别间距约四分之三，组内各柱等宽且间隔小于组间隔。每组都按同一顺序放方法。
3. 从零到实测值画实心柱，本文方法使用稳定强调色，参照方法用可区分的低饱和色或纹理。有统计区间时在对应柱中心画误差线。
4. 将方法图例合并到一处。需要精读时在柱顶标数值，误差线存在时放在区间外。方法名很长则交换横纵轴，改用横向分组条。

- **首页图**　优先标本文值和关键差距，在同一行保留全部有效 benchmark。组内过密时改 07。
- **正文实验图**　可按模型分面，共用同一指标的量程，列出各组样本数及区间定义。
- **数值示例**　Set 1 的参照和本文为 61%、78%，Set 2 为 72%、69%。两组中本文柱保持相同位置，读者能看到第二组中参照方法领先。
- **核验与换图**　核对同高柱是否对应同值。若所有值都接近 100%，不要用截断柱夸大差别，改用 02 或 05。
- **英文检索词**　`grouped bar chart` · `clustered columns` · `benchmark comparison`
- **认图依据**　每个类别内有几根从相同零点出发的并排柱。

[返回本类](../../performance-chart-guidance.md#group-01) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
