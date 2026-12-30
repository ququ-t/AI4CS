# 16 帕累托前沿散点图 · Pareto frontier

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-16) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 3 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=3)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示性能与成本的权衡](../../performance-chart-guidance.md#intent)。字段可用 configuration, cost, quality, cost_unit, quality_unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-16"></a>

#### 16　帕累托前沿散点图（Pareto frontier）

`pareto`　建议版面 通用　方法资料 [R09](../../performance-chart-guidance.md#ref-09)

**性能重点与适用场景**　突出哪些实测配置在质量和成本上没有被其他配置同时盖过，以及固定预算内能达到的最好结果。适用于准确率与时延、检索召回与访问成本、模型质量与压缩后大小。

**所需数据**　每点需要同一配置下的两项实测值、约束和优化方向。若目的是描述两变量关系，保留基础散点层即可。只有明确两个目标的优劣方向才计算前沿。

**绘制步骤**

1. 例如横轴放时延 ms，越左越好，纵轴放质量分，越高越好。标出方向和必要的预算竖线。对不同硬件或不同协议分面。
2. 先画全部有效点，用点形区分模型族。若点 a 成本不高于 b、质量不低于 b，且至少一项严格更好，则 b 被支配。对原始精度数据逐点检查。
3. 对所有未被支配的点加描边或独立符号。相同成本只保留最高质量进入前沿，完全相同的坐标要保留多个方法身份。其余观测点减淡但不消失。
4. 若需画前沿，把前沿点按成本排序。可画淡引导线，或用预算阶梯表示已有配置能达到的最好值。不得暗示两个实测点间每个位置都可实现。

- **首页图**　标一个与论文最相关的预算，例如 50 ms，圈出不超预算且质量最高的实测点。方向明显时可以直接写“更优方向”短注。
- **正文实验图**　报告参与筛选的配置范围、重复测量及约束。不确定性重叠时说明此处按点估计筛选。
- **数值示例**　三点分别为 (20 ms, 75)、(30 ms, 74)、(45 ms, 82)。第二点被第一点支配。预算 35 ms 下最好的已测分数为 75，预算 45 ms 时是 82。
- **核验与换图**　每个非前沿点应能找出一个支配它的观测。若横纵轴是同一指标的两个方法值，转 11。
- **英文检索词**　`Pareto frontier` · `accuracy latency trade-off` · `non-dominated points`
- **认图依据**　横纵轴分别为两个目标，突出没有其他观测点同时占优的边界。

[返回本类](../../performance-chart-guidance.md#group-03) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
