# 13 并列指标小图 · Small multiples

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-13) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 3 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=3)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[比较多维综合表现](../../performance-chart-guidance.md#intent)。字段可用 method, metric, value, unit, direction。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 2，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-13"></a>

#### 13　并列指标小图（Small multiples）

`facets`　建议版面 通栏　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R02](../../performance-chart-guidance.md#ref-02)

**性能重点与适用场景**　突出同一批方法在多个互不兼容的指标上有哪些强项和代价。适合准确率、时延、显存并列，也适合同一图型按 backbone 或任务拆开以减少线条交叉。

**所需数据**　每个小图对应清楚的指标或条件。统一方法标识，给每个指标保留单位、优劣方向和显示范围。缺少某种方法时保留对应行位。

**绘制步骤**

1. 先决定分面变量。若分面是指标，每面板有自己的量纲。若分面是模型，且比较的是同一指标，优先统一数轴范围及基线。
2. 选择一种主图元，如水平点图。左侧仅列一次方法名，建立所有面板共享的行中心。每幅图顶部写指标、单位和 ↑ 或 ↓。
3. 在各分面内独立完成坐标变换，使用相同的点径与方法编码。横轴方向要明确，不能仅为让本文点都在右侧而悄悄反转某个指标。
4. 对齐绘图区起止位置和上下边界。保留每幅图自己的必要刻度。图例只解释跨面板共享的含义，单位和特殊条件留在分面内。

- **首页图**　通栏可并排摆放三项指标，窄区可改成上下小图。保留一条共享的方法顺序，优先省掉重复图例。
- **正文实验图**　为每个模型补上完整坐标与误差定义。可添加一个共用图注说明哪些面板允许直接比较绝对高度。
- **数值示例**　本文 F1 为 82%，时延为 36 ms，显存为 8 GB。三个点沿同一行分别落在各自的轴上。时延轴低值更好，不能因 F1 最高就宣布全部领先。
- **核验与换图**　从同一行依次反查三项配置。若只需要比较同一指标在多个数据集上的数值，07 更省空间。
- **英文检索词**　`small multiples` · `faceted point plots` · `aligned panels`
- **认图依据**　多幅同构小图通过共同的行、列、轴或图例关联。

[返回本类](../../performance-chart-guidance.md#group-03) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
