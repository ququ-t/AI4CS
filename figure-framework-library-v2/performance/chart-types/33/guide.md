# 33 分位数曲线 · Quantile curve

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-33) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 6 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=6)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　USENIX ATC 2024 · PDF 第 12 页 · Figure 13  
[首选原图](references/experiments/2024_USENIXATC_ScalaCache_F13-percentiles.png) · [绘制分析与来源](references/experiments/2024_USENIXATC_ScalaCache_F13-percentiles.md)  
看右侧两图。横轴是等距排放的离散分位标签，纵轴是毫秒时延。每条线随分位次序连接同一配置，左边的归一化柱另有量纲。

**先核材料**　[展示长尾性能](../../performance-chart-guidance.md#intent)。字段可用 percentile, quantile_value, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-33"></a>

#### 33　分位数曲线（Quantile curve）

`quantile`　建议版面 通用　方法资料 [R02](../../performance-chart-guidance.md#ref-02)、[R17](../../performance-chart-guidance.md#ref-17)、[R34](../../performance-chart-guidance.md#ref-34)

**性能重点与适用场景**　突出同一百分位下各方法实际耗时或误差相差多少，适合比较典型体验与尾部体验是否同步改变。与 31 的读数方向相反。

**所需数据**　需要每组完整观测或论文给出的特定分位值、实际样本数、分位数算法和单位。注明数据按请求合并计算，还是先求各次运行分位数后再汇总。

**绘制步骤**

1. 取共同的分位网格，标清横轴是 0–1 还是 0–100。排序后按已声明的方法求 Q(p)。例如线性插值可用从零开始的位置 (n−1)p，在相邻次序统计量间插值。
2. 横轴为分位，纵轴为原单位的性能值。完整序列按所选定义画经验阶梯或分位折线。只掌握 P50、P95、P99 时画三个有标签的点或明确的类别列。
3. 标出最重要的分位，沿同一竖线读各方法数值。尾部拥挤可单列 P95–P100 放大面板。若分位标签等距且实际间隔不等，标为分类轴。
4. 检查每条曲线非递减，报告 n 和极端分位支撑情况。给 P99 的条件与 P50 一致，P100 若展示应标为该样本的最大值。

- **首页图**　只关心几个分位时用三列点或数值矩阵保留原值和单位。避免把稀疏分位填成整条光滑尾部。
- **正文实验图**　给完整分位范围和尾部局部视图，说明分位算法、窗口和跨运行的聚合方式。
- **数值示例**　对 [10, 20, 20, 40, 100] ms，线性法 P50＝20，P90 对应位置 3.6，得到 76 ms。最近秩法得到 100 ms。五个观测只用于演算。
- **核验与换图**　不能把各分片 P99 的均值称为合并样本 P99。问题若是“有多少请求超过 80 ms”，改 32。
- **英文检索词**　`quantile curve` · `percentile latency` · `tail percentiles`
- **认图依据**　横轴为分位等级，纵轴为时延等实际量，沿给定分位读取性能。

[返回本类](../../performance-chart-guidance.md#group-06) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
