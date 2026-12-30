# 40 可靠性图／校准曲线 · Reliability diagram

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-40) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 7 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=7)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示分类性能](../../performance-chart-guidance.md#intent)。字段可用 probability, true_label, bin_count, bin_rule。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-40"></a>

#### 40　可靠性图／校准曲线（Reliability diagram）

`calibration`　建议版面 通用　方法资料 [R23](../../performance-chart-guidance.md#ref-23)、[R40](../../performance-chart-guidance.md#ref-40)

**性能重点与适用场景**　突出概率预测是否与实际频率匹配，例如标称 90% 置信的预测是否约有九成正确。适合概率校准、置信度估计和校准前后的对照。

**所需数据**　需要逐样本概率和相应二值事件。区分正类概率与真实正类事件、最高类别置信度与预测正确事件。拟合校准器和评估使用的数据应区分。

**绘制步骤**

1. 定义事件和概率，选择等宽或等频分箱并说明边界归属。多方法比较时尽量用共同边界，分位箱各自不同则记录每组边界。
2. 对每个非空箱计算平均预测概率、真实事件频率及样本量。横坐标取该箱平均预测值，纵坐标取实际频率。空箱不填零。
3. 两轴使用统一的 0–1 范围，画 y＝x 理想线。用点标箱统计量，可连接相邻有支持的箱。下方加同轴样本量条或标注稀疏区。
4. 对同一事件，点在对角线下表示预测概率偏高，在上表示偏低。若附 ECE，给定分箱和权重定义。例如逐箱绝对偏差按样本占比加权。

- **首页图**　保留理想线、校准前后和样本充足的关键区间。用一条垂直差线示意偏差大小。
- **正文实验图**　增加样本量分布和频率区间。报告分箱数、事件定义、校准器训练划分与对分箱方式的敏感性。
- **数值示例**　某箱 100 个预测，平均最高置信度为 0.90，实际正确 76 个。画点 (0.90, 0.76)，该箱过度自信 14 pp，不能把它直接作为全局 ECE。
- **核验与换图**　检查每个概率与被统计的事件是否对应。只有未经概率化的打分时可评估排序，转 38 或 39。
- **英文检索词**　`reliability diagram` · `calibration curve` · `confidence histogram`
- **认图依据**　两轴分别是预测概率和观测频率，理想对角线旁是逐箱统计点。

[返回本类](../../performance-chart-guidance.md#group-07) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
