# 25 蜂群图 · Beeswarm plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-25) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 5 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=5)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　LREC-COLING 2024 · PDF 第 5 页 · Figure 3  
[首选原图](references/experiments/25_2024_Populations_F3.png) · [绘制分析与来源](references/experiments/25_2024_Populations_F3.md)  
每个地方群体对应一个点，按区域分列。纵向读标准化指标，横向散开用于避让。零线给出全局参照，点间水平距离没有数值意义。

**先核材料**　[展示数值分布](../../performance-chart-guidance.md#intent)。字段可用 run_id, method, value。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。窄栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-25"></a>

#### 25　蜂群图（Beeswarm plot）

`beeswarm`　建议版面 窄栏　方法资料 [R02](../../performance-chart-guidance.md#ref-02)、[R14](../../performance-chart-guidance.md#ref-14)

**性能重点与适用场景**　强调少量重复实验是否集中、最差运行是否很差、均值是否受单个样本左右。常见于不同随机种子、相同配置的多次训练或多名受试者下的得分。

**所需数据**　每条记录包含组名、独立观测标识、指标值和单位。保留重复数值。若多个点来自同一样本的多次测量，记录层级并说明点的含义。

**绘制步骤**

1. 让横轴承载可比的性能数值，纵向每个方法分配一条带。记录各组中心线和可用高度。若数值放纵轴，则交换以下两个方向。
2. 将原值投影到准确的横坐标。按值和固定标识稳定排序，先放中心点。对后续点只在垂直方向尝试靠近中心的空位。
3. 计算与附近点的中心距，保证符号不遮挡。放不下时增加行距、略减点径或拆组。数值相同时形成垂直小簇，不能沿数值方向抖动。
4. 用细短线标中位数并注明含义。各行标实际 n，异常或失败运行按预定规则另标。若有配对关系但未连线，图注说明这里只展示边际分布。

- **首页图**　两三行点配中位数短线，直接写组名和 n。组内点太密可改 26 并给出最差值。
- **正文实验图**　增加同轴分面，分别检查硬件、任务或数据切分下的运行间波动。需要追踪同一对象时看 30。
- **数值示例**　一组五个种子得分为 70、72、72、72、79。三个 72 的横坐标相同，中位数线落在 72，右侧单点标识高分运行。
- **核验与换图**　数一遍图中点数能否还原各组 n。仅有均值和标准差时改用定义清楚的 29，不能生成随机点来填图。
- **英文检索词**　`beeswarm plot` · `swarm plot` · `per-seed scores`
- **认图依据**　同组点沿非数值方向避让，每个实际观测占一个点。

[返回本类](../../performance-chart-guidance.md#group-05) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
