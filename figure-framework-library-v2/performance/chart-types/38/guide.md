# 38 ROC 曲线 · ROC curve

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-38) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 7 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=7)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　EMNLP 2025 · PDF 第 6 页 · Figure 2  
[首选原图](references/experiments/38_2025_RuleDiscovery_F2.png) · [绘制分析与来源](references/experiments/38_2025_RuleDiscovery_F2.md)  
用假阳性率和真阳性率构成两轴，每条线对应一个评分策略的阈值扫描。对角虚线提供随机判别参照，先核定正类再比较。

**先核材料**　[展示分类性能](../../performance-chart-guidance.md#intent)。字段可用 true_label, score, positive_class。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-38"></a>

#### 38　ROC 曲线（ROC curve）

`roc`　建议版面 通用　方法资料 [R21](../../performance-chart-guidance.md#ref-21)、[R41](../../performance-chart-guidance.md#ref-41)

**性能重点与适用场景**　突出正例排序能力和允许一定误报率时能检出的正例比例。适合有连续判别分数、正负类均有观测且读者关心误报约束的二分类问题。

**所需数据**　每个样本有真实二值标签、方向明确的分数和可选权重。准备正例总量 P、负例总量 N。多分类时预先指定一对其余或其他构造与平均方式。

**绘制步骤**

1. 将分数从高到低排序，以高于全部分数的阈值开始。每次将一整组同分样本一起判为正例，逐步累计真阳性 TP 和假阳性 FP。
2. 逐阈值计算 FPR＝FP/N、TPR＝TP/P。横轴 FPR，纵轴 TPR，均为 0–1。全拒绝和全接纳的端点为 (0,0) 与 (1,1)。
3. 依阈值顺序连接实际工作点。并列分数跨越的区段内未必存在对应的确定阈值。画 y＝x 参考线，需要局部低误报视图时直接标明横轴范围。
4. 有部署阈值时标出其坐标与来源。报告 ROC AUC 时注明全部或部分积分范围、类别及平均方法。若负例很少，核对最小可分辨的误报率。

- **首页图**　聚焦一个共同误报预算下可达到的实测 TPR，配小范围横轴和单位。只给 AUC 时改用数值或点图。
- **正文实验图**　展示完整 ROC、关键区域和选阈值协议。多类任务可给逐类曲线与清楚标识的汇总曲线。
- **数值示例**　20 个正例、80 个负例。某阈值检出 16 个正例并误报 4 个负例，对应点 (0.05, 0.80)。横坐标分母是 80。
- **核验与换图**　真实标签只有一个类别时该 ROC 无法照常解释。读者关心检出结果里有多少是真的，尤其正类少时，优先 39。
- **英文检索词**　`ROC curve` · `true positive rate` · `false positive rate`
- **认图依据**　横轴假阳性率，纵轴真阳性率，常有左下到右上的参考对角线。

[返回本类](../../performance-chart-guidance.md#group-07) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
