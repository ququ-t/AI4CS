# 02 克利夫兰点图 · Cleveland dot plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-02) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 1 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=1)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　NeurIPS (NIPS) 1996 · PDF 第 5 页 · Figure 1 (ALL)  
[首选原图](references/experiments/02_1996_Comparison_F1.png) · [同图上下文](references/experiments/02_1996_Comparison_F1_full.png) · [绘制分析与来源](references/experiments/02_1996_Comparison_F1.md)  
一行对应一个方法，等大点在共用数轴上标出相对变化。竖直零线同时保留改善和退步，长名称只占行头。

**先核材料**　[比较不同方法的性能](../../performance-chart-guidance.md#intent)。字段可用 method, score, unit, direction。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。窄栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-02"></a>

#### 02　克利夫兰点图（Cleveland dot plot）

`ranked_dot`　建议版面 窄栏　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R02](../../performance-chart-guidance.md#ref-02)

**性能重点与适用场景**　要让读者快速确定一个指标上各方法的顺序、间距和紧邻的竞争者。方法名较长、分数集中在很窄区间、零起点柱状图难以分辨时尤其适用。

**所需数据**　每个方法对应一个可比的点估计，明确指标方向、显示精度和并列规则。多个数据集独立排序时须明确各自的行序。

**绘制步骤**

1. 左侧按性能或预定顺序列出方法。若延迟越小越好，可把最快放在顶行，横轴仍从左向右递增并写 ↓。
2. 横轴放分数或代价，按实际范围选择清楚的起止刻度。每行画一条浅色对齐线，使长名称和对应点可以沿行追踪。
3. 每个值在该行中心画一个等大的实心点。突出本文点，其余点降低饱和度。点大小在本图中没有数值含义。
4. 在点的一侧直接标值，接近右边界时向左放。若多个面板要逐行对照，锁定方法行序和可比面板的横轴范围。

- **首页图**　用方法名作行标签，省去单独图例。局部量程保留首尾刻度，关键分数直接标在点旁。
- **正文实验图**　需要表现不同任务上名次是否稳定时，横向复制小图，并锁定一组共同的方法顺序。
- **数值示例**　五种方法为 93、91、83、80、75 分。横轴取 70–95，93 与 91 两点相距 2 分，不能用它们到左框的距离作比例。
- **核验与换图**　检查名次是否符合优劣方向。若每一行应比较两种方法的成对值，改用 03，有区间时改用 29。
- **英文检索词**　`Cleveland dot plot` · `ranked dot chart` · `horizontal dot plot`
- **认图依据**　每个名称对应数轴上的一个位置，点到轴端的长度不编码数值。

[返回本类](../../performance-chart-guidance.md#group-01) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
