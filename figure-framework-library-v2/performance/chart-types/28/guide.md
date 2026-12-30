# 28 雨云图 · Raincloud plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-28) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 5 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=5)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　INLG 2026 · PDF 第 6 页 · Figure 2  
[首选原图](references/experiments/28_2026_Narratives_F2.png) · [绘制分析与来源](references/experiments/28_2026_Narratives_F2.md)  
各行上侧的半密度、箱线和原始观测标记共用准确率横轴，可同时看分布形状、中心与离散程度。只在同一观测口径下对齐。

**先核材料**　[展示数值分布](../../performance-chart-guidance.md#intent)。字段可用 group, observations, sample_unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-28"></a>

#### 28　雨云图（Raincloud plot）

`raincloud`　建议版面 通栏　方法资料 [R15](../../performance-chart-guidance.md#ref-15)、[R37](../../performance-chart-guidance.md#ref-37)

**性能重点与适用场景**　突出均值背后的多峰、个体差异和罕见慢样本，同时让读者检查汇总统计是否与原始观测相符。适合需要兼顾分布形状与样本透明度的对照研究。

**所需数据**　每组有完整观测与稳定标识。准备共同数轴、核密度估计、中心及离散统计，并说明点层是全部样本还是有规则的抽样。

**绘制步骤**

1. 为每组预留一条横向带，纵向依次留出半密度、紧凑箱体和原始点三层。三层共用同一个数值到横坐标的映射。
2. 依据 27 的带宽和边界规则画朝同一方向的半小提琴。各组使用同一宽度约定，云峰不能覆盖邻组。
3. 紧贴密度基线放细箱线或中位数与四分位线。另一侧放散点，沿非数值方向作可复现的避让，保留每个点的实际数值。
4. 按组直接标名称和 n。若必须抽样显示点，标明展示数、全量数和抽样规则，密度与箱线优先使用全量数据。检查三层的中位数位置是否一致。

- **首页图**　两组且高度足够时使用。空间窄先保留点和中位线转 25，或保留箱体转 26。
- **正文实验图**　展开所有组并附核密度设定、箱须规则及样本来源。若同一对象有两次测量，可另给 30。
- **数值示例**　A 组中位数 42 ms，B 组 38 ms，但 B 的 100 个观测里有 6 个超过 100 ms。用点层保留这 6 个慢请求，云层展示主要集中区。
- **核验与换图**　三层必须属于同一组、同一单位和同一筛选范围。若尾部超标比例才是结论，改用 32 或 36 直接标概率。
- **英文检索词**　`raincloud plot` · `half violin` · `jittered observations`
- **认图依据**　单侧密度、摘要标记和原始点沿同一数轴平行排列。

[返回本类](../../performance-chart-guidance.md#group-05) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
