# 04 子弹图 · Bullet graph

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-04) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 1 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=1)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　Quantitative Imaging in Medicine and Surgery 2026 · PDF 第 13 页 · Figure 6  
[首选原图](references/experiments/MetaLearning-p13.png) · [绘制分析与来源](references/experiments/MetaLearning-p13.md)  
主条从零伸到实测误差，共用目标线贯穿所有方法。读条端到目标的距离即可比较是否达标，灰色余段仅作背景。

**先核材料**　[比较不同方法的性能](../../performance-chart-guidance.md#intent)。字段可用 condition, value, reference, reference_role, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。窄栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-04"></a>

#### 04　子弹图（Bullet graph）

`bullet`　建议版面 窄栏　方法资料 [R03](../../performance-chart-guidance.md#ref-03)

**性能重点与适用场景**　突出当前配置是否达到既定门槛、是否超过某一参照，同时保留实际完成量。适合把少量指标嵌在系统输出或场景实例旁边。

**所需数据**　每行至少有实测值与同单位参照值，并注明参照是基线、工程目标还是预算上限。只有有依据的评级边界才可增加背景区间。

**绘制步骤**

1. 每行安排一个指标或场景，预留左侧短标签。使用从零起算的横轴。指标单位不一致时分开标尺，或改用 13。
2. 用实心细条从零延伸到当前值。若有正式等级区间，先画低对比度底带，再在中央画较窄的实测条。
3. 在基线或目标的精确位置放短竖线，竖线两端略超出实测条。即使实测未达标，也保留条外的目标线，避免裁掉。
4. 用“条 = 本文、刻线 = 目标”或对应实义的标签解释两层。对时延上限等越小越好的指标，写清条端在刻线左侧才达标。

- **首页图**　一项应用可只放一条，旁边写当前值和上限。避免再加仪表盘外圈、装饰刻度或多层卡片。
- **正文实验图**　可排列多种配置，使用同一目标规则。目标随场景变化时将每个门槛值列在对应行。
- **数值示例**　当前 P99 为 82 ms，上限为 100 ms，轴取 0–120 ms。条端位于竖线左侧 18 ms，标签写“低于上限 18 ms”。
- **核验与换图**　核对刻线含义与可接受方向。两个方法地位对等且都要精确读值时，03 更直观。
- **英文检索词**　`bullet chart` · `bullet graph` · `target marker` · `SLO threshold`
- **认图依据**　一根主条上叠加横截主条的参照刻线，可含分档底带。

[返回本类](../../performance-chart-guidance.md#group-01) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
