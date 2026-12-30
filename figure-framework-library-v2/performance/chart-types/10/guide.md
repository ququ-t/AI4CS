# 10 胜／平／负占比图 · Win–tie–loss bars

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-10) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 2 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=2)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示多方法、多数据集结果](../../performance-chart-guidance.md#intent)。字段可用 opponent, task_id, outcome, tie_rule, count。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。窄栏。首页严格匹配 1，正文严格匹配 2。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.35–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-10"></a>

#### 10　胜／平／负占比图（Win–tie–loss bars）

`win_tie_loss`　建议版面 窄栏　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R02](../../performance-chart-guidance.md#ref-02)、[R30](../../performance-chart-guidance.md#ref-30)

**性能重点与适用场景**　突出本文相对不同对手的获胜覆盖率，以及退步是否只发生在少量任务上。适合跨任务量纲不同、但每个任务内部均能可靠判断优劣的实验。

**所需数据**　对每个对手有逐项结果、优劣方向、平局判据、有效总数和缺失处理。判据可来自预先定义的实际容差。差异未达到统计显著性不能自动判作等效或平局。

**绘制步骤**

1. 将每个任务转成“越大越好”的有向差 d。按预先定义的容差 ε 判定，d 大于 ε 为胜，d 小于 −ε 为负，其余落入声明的平局区。逐任务容差可因量纲而异。
2. 按对手统计三类计数，核对其和等于有效任务数。共同任务集合不同会影响横向可比性，应报告各行分母与任务范围。
3. 每行画同宽的 100% 横条，固定胜、平、负顺序。各段长度等于该类计数除以行分母再乘以可用宽度。平局用中性色，配合文字避免只靠颜色。
4. 宽段内标数量或百分数，过窄段移到端外。若任务数相同可在图头统一写 n，不同时每行单列 n。明确从哪一方视角判胜。

- **首页图**　一行对应一个关键对手，附一项有代表性的差值或正文定位，防止仅凭胜次误读收益大小。
- **正文实验图**　可按领域分面，并用 08 或 11 提供幅度和异常任务。标注测试集合的筛选过程和失败判法。
- **数值示例**　20 个任务中 13 胜、2 平、5 负，横向三段依次占 65%、10%、25%。不能将 65% 的胜率写成“平均提高 65%”。
- **核验与换图**　检查每一任务只投一次票，避免将某个任务的多个种子重复当成多个任务。若关心输得有多严重，改用 08 或 11。
- **英文检索词**　`win tie loss chart` · `pairwise wins draws losses` · `stacked comparison`
- **认图依据**　一条对应一个对手，三段表示同一批比较的三类互斥结果。

[返回本类](../../performance-chart-guidance.md#group-02) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
