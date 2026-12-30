# 06 斜率图 · Slopegraph

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-06) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 1 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=1)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　Frontiers in Psychology 2021 · PDF 第 8 页 · Figure 5B (top), A as axis context  
[首选原图](references/experiments/06_2021_Learning_F5B.png) · [绘制分析与来源](references/experiments/06_2021_Learning_F5B.md)  
看 B 上排，A 保留共享刻度。每条线只连同一参与者在两个条件下的正确率，斜率显示升降，交叉显示相对次序变化。

**先核材料**　[展示变化前后](../../performance-chart-guidance.md#intent)。字段可用 entity_id, state_before, state_after, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-06"></a>

#### 06　斜率图（Slopegraph）

`slope`　建议版面 通用　方法资料 [R01](../../performance-chart-guidance.md#ref-01)

**性能重点与适用场景**　突出同一批对象经过两个状态后的走向、交叉和顺位反转。适合训练前后、部署前后、旧规则和新规则在同一批任务上的改变。

**所需数据**　每个对象有稳定 ID、两个状态和同一指标的两次观测。横向距离只区分状态，不自动表示时间间隔。

**绘制步骤**

1. 左右各放一条竖直数轴，标明状态名称。两边使用完全相同的上下界、单位和方向，给端点外的文字留出空间。
2. 对每个对象，根据两个数值分别算出左右高度。连接同一 ID 的点，保留真实交叉。若存在未匹配对象，用独立点和缺失说明。
3. 两端可分别标数值，左端附对象短名。大量线交错时只突出目标对象，其余线变浅，必要时按任务族拆面板。
4. 标签相互重叠时只移动文字，保留端点位置并使用短引线。若按升降着色，确保越低越好的指标方向也正确。

- **首页图**　保留可追踪的少量轨迹。若只有两种方法的一次得分比较，改用 03，减少无意义的斜率暗示。
- **正文实验图**　在图注说明配对单位、匹配数量和缺失对象。需要讨论平均处理差异时可与 30 并排。
- **数值示例**　A 从 80 到 89，B 从 69 到 59，C 从 57 到 78。B 与 C 的线应相交，表示后一个状态中 C 超过 B。
- **核验与换图**　两轴同值应位于同一水平线。若状态多于两个且横轴有实际距离，转 21 或 24，避免把两次观测外推成稳定趋势。
- **英文检索词**　`slopegraph` · `paired slope chart` · `before and after plot`
- **认图依据**　两列状态共用纵轴，线跟踪对象，交叉表示相对次序变化。

[返回本类](../../performance-chart-guidance.md#group-01) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
