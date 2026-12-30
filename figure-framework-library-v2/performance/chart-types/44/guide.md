# 44 马赛克图 · Mosaic plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-44) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 8 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=8)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　Frontiers in Oncology 2025 · PDF 第 4 页 · Figure 1  
[首选原图](references/experiments/44_2025_Smolar_F1.png) · [绘制分析与来源](references/experiments/44_2025_Smolar_F1.md)  
两列宽度按各组样本量分配，列内高度表示本组构成。因此每块面积是其占全体的比例，格内百分数可用原始计数复核。

**先核材料**　[展示组成比例](../../performance-chart-guidance.md#intent)。字段可用 category, subgroup, count, denominator。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.2–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-44"></a>

#### 44　马赛克图（Mosaic plot）

`mosaic`　建议版面 通用　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R02](../../performance-chart-guidance.md#ref-02)、[R42](../../performance-chart-guidance.md#ref-42)

**性能重点与适用场景**　突出不同规模群体各自的命中、失败、路由或资源构成，同时看出哪一群体贡献了最多事件。适合两个离散维度构成的交叉计数。

**所需数据**　需要成对类别计数或同单位权重，例如任务类型 × 命中状态。各个格子互斥，总数可加。只有每组成功率且无组大小时不能推出联合面积。

**绘制步骤**

1. 汇总交叉表，得到总数 N、各组总数 nᵢ 和组内各状态计数 nᵢⱼ。先选择用宽度表示哪个群体，固定列和状态的顺序。
2. 在相同总高度内按 nᵢ/N 分配列宽。列内按 nᵢⱼ/nᵢ 分配竖向高度，逐块累加。这样每块面积正比于 nᵢⱼ/N。
3. 各列使用相同状态色和堆叠方向。用细边界分隔，避免大缝隙扭曲面积。列下标组名和总数，图注注明宽度与高度分别代表什么。
4. 块内优先标计数或条件比例的一种，并在图例说明。极窄块改外标。总数为零的组用文字注明，不能生成等宽空列。

- **首页图**　保留两三组和少数状态。若只关注条件成功率，用等宽 100% 条更容易比较。
- **正文实验图**　附完整交叉表和组内比例，分方法显示时注明总画布是否各自归一。绝对总数不同时另给全量 N。
- **数值示例**　A、B、C 分别有 50、30、20 项，命中 38、14、6。A 占半幅宽，命中块高度为 76%，面积占全图 38%。
- **核验与换图**　检查各块面积比例是否能恢复联合频数。若只知道比例，改 43 的归一版本。若要显示连续多段转移，改 45。
- **英文检索词**　`mosaic plot` · `Marimekko chart` · `joint frequency`
- **认图依据**　分组列宽随组大小改变，列内分割高度表达条件比例。

[返回本类](../../performance-chart-guidance.md#group-08) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
