# 31 经验累积分布 · ECDF

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-31) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 6 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=6)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　FAST 2026 · PDF 第 11 页 · Figure 9  
[首选原图](references/experiments/2026_FAST_HATS_F9.png) · [绘制分析与来源](references/experiments/2026_FAST_HATS_F9.md)  
三个负载共用方法图例和累计比例轴。横向按对数时延读阈值，纵向只放大累计分布高端，分母仍为全部有效时间窗观测。

**先核材料**　[展示长尾性能](../../performance-chart-guidance.md#intent)。字段可用 observations, unit, denominator, timeout_rule。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-31"></a>

#### 31　经验累积分布（ECDF）

`ecdf`　建议版面 通用　方法资料 [R17](../../performance-chart-guidance.md#ref-17)

**性能重点与适用场景**　突出某个时间、误差或成本上限以内能覆盖多少样本，也可比较两组分布在不同区间的相对位置。适合逐请求时延或逐样本误差。

**所需数据**　需要完整观测、样本数、单位、负载和采样口径。若存在未完成且真实时长未知的请求，应明确删失处理或仅对已完成请求作条件分布。

**绘制步骤**

1. 把同组有效观测从小到大排序，相同数值合并计数。设总数 n，逐个不同值 x 累加计数，得到 F(x)＝数量(X≤x)/n。
2. 横轴为真实阈值，纵轴为累计比例 0–1 或 0–100%。从最小值左侧的 0 开始，在每个观测值处按对应占比垂直上跳，向右保持水平。
3. 所有方法共用单位和比例轴。画一条业务阈值竖线，按右连续定义取该点跳后的高度。需要读 P95 时可从 95% 水平线向左找首次达到处。
4. 在竖线一侧直接标各方法比例，列清样本数。检查曲线单调不降，完整未删失样本在最大值处到 100%。若曲线交叉，指出各自占优的范围。

- **首页图**　重点突出一个有依据的阈值和两个交点。轴标题直接写“在阈值内的请求比例”，保留单位。
- **正文实验图**　按负载或请求长度分面，报告时间窗口、各组 n、失败处理和采样方式。重复运行的合并或等权规则写入图注。
- **数值示例**　时延 [10, 20, 20, 40, 100] ms，20 ms 处由 20% 跳到 60%。两个相同观测共同贡献 40 个百分点。
- **核验与换图**　任取一个阈值重新计数原始样本。关注超过上限的少量坏请求时改 32。只有几个分位数时改 33 的离散点。
- **英文检索词**　`ECDF` · `empirical cumulative distribution` · `latency CDF`
- **认图依据**　横轴为阈值，纵轴为小于等于该阈值的累计比例，阶梯向上。

[返回本类](../../performance-chart-guidance.md#group-06) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
