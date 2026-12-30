# 03 哑铃图 · Dumbbell plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-03) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 1 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=1)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　ICML 2025 · PDF 第 4 页 · Figure 2 右侧上下两图  
[首选原图](references/experiments/BitDGDM-p4-detail.png) · [同图上下文](references/experiments/BitDGDM-p4.png) · [绘制分析与来源](references/experiments/BitDGDM-p4.md)  
看右列两图。每层的两个端点由短竖线连接，表示同一层处理前后的峰度。两类对象各用自己的量程，连线只在配对内部出现。

**先核材料**　[展示变化前后](../../performance-chart-guidance.md#intent)。字段可用 pair_id, score_ref, score_new, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-03"></a>

#### 03　哑铃图（Dumbbell plot）

`dumbbell`　建议版面 通用　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R02](../../performance-chart-guidance.md#ref-02)

**性能重点与适用场景**　需要同时读两个原始数值和差距，尤其是“同一任务在参照和本文方法下分别得到多少”。允许部分任务退步。连线长度只反映端点相差多少。

**所需数据**　每行有唯一匹配键，如数据集、预算和评测协议。两端的指标、单位与分母须可比。方法身份应能在左右顺序反转时辨识。

**绘制步骤**

1. 行按任务或预算分组，横轴统一放绝对分数。先确定两端的实际坐标，再连接本行的两点。不要把不同任务的端点相连。
2. 先画较细的中性水平线段，再叠加表示基线的方块和表示本文的圆点。始终依据方法赋予符号，不能根据数值大小重新分配。
3. 读数放在两端外侧。两点重合时可使用空心外圈与实心内点，并注明相等。不要人为横向错开，以免改写差值。
4. 若预算组之间更换参照方法，用组标题标明配对关系。连线过短、数值多次碰撞时，将数值统一移到左侧两列。

- **首页图**　只保留一次符号说明，优先标变化较大或出现反向的行。多数间距很短时直接换成 05。
- **正文实验图**　可按实验条件分面，给出全部原值与对应差值。端点区间太多时单列配对差的区间图。
- **数值示例**　某任务基线 66 分、本文 59 分。方块应在右侧，圆点在左侧，线段跨度为 7 分。若交换符号就会把退步画成提升。
- **核验与换图**　从一个发生反转的样例反查图例。方法数超过两种且无唯一参照时考虑 07，不能把无序方法串成连续路径。
- **英文检索词**　`dumbbell plot` · `connected dot plot` · `paired score comparison`
- **认图依据**　每一行有两个不同身份的端点和一条连接它们的短线。

[返回本类](../../performance-chart-guidance.md#group-01) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
