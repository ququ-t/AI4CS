# 17 气泡散点图 · Bubble scatterplot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-17) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 3 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=3)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示性能与成本的权衡](../../performance-chart-guidance.md#intent)。字段可用 configuration, x_value, y_value, size_value, size_unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 5.85–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-17"></a>

#### 17　气泡散点图（Bubble scatterplot）

`bubble_scatter`　建议版面 通用　方法资料 [R05](../../performance-chart-guidance.md#ref-05)

**性能重点与适用场景**　突出质量与成本之外的额外量，例如达到某个准确率和吞吐时还需要多少显存。适合三项指标属于同一配置且第三量差异足够明显的情况。

**所需数据**　每点有横轴值、纵轴值、非负的面积值及配置名。第三量须有可解释的零点与单位。若仅是方法分类，用点形或颜色即可。

**绘制步骤**

1. 先画 16 中的基础散点位置，例如横轴时延、纵轴准确率。然后检查加入圆的面积会遮住多少相邻点。
2. 令面积正比于第三量，按 `r = R × √(v/M)` 算半径。实际绘图区预留最大半径，边界点不裁断。零值与缺测分开标记。
3. 先画大圆，再叠小圆，适当使用透明填充与清楚的圆心。不得为分开两个配置移动其数据坐标。可将名字放在外侧并以短引线相连。
4. 单独画带单位的大小图例，给出至少两个可比圆。若用颜色表示方法族，颜色图例要与大小图例分开。数据点超密时改为 13。

- **首页图**　在图内只保留影响选择的第三量和少数关键名称。若面积仅用于视觉装饰，删除面积编码。
- **正文实验图**　可按硬件或数据集分面。所有分面共享面积换算参数，否则同一个圆大小会对应不同的显存。
- **数值示例**　两个点的时延和精度相近，显存为 4 GB 与 16 GB。若小圆半径为 2.5 pt，大圆应为 5 pt，不能画成 10 pt。
- **核验与换图**　先核绘图区标记和图例的面积比。再遮住气泡外圈，检查两个圆心是否仍对应正确的实测坐标。
- **英文检索词**　`bubble scatter` · `accuracy latency memory` · `model size bubble`
- **认图依据**　两个数值轴决定圆心，第三个数值决定气泡面积。

[返回本类](../../performance-chart-guidance.md#group-03) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
