# 41 风险–覆盖率曲线 · Risk–coverage curve

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-41) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 7 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=7)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　ICML 2019 · PDF 第 7 页 · Figure 2(a)  
[首选原图](references/experiments/41_2019_SelectiveNet_F2a.png) · [同图上下文](references/experiments/41_2019_SelectiveNet_F2a_full.png) · [绘制分析与来源](references/experiments/41_2019_SelectiveNet_F2a.md)  
同一覆盖率下对比两种策略在保留样本上的错误率。点标明实际评价的覆盖档位，分母只含被接受的预测。

**先核材料**　[展示分类性能](../../performance-chart-guidance.md#intent)。字段可用 confidence, loss, sample_id。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-41"></a>

#### 41　风险–覆盖率曲线（Risk–coverage curve）

`risk_coverage`　建议版面 通用　方法资料 [R24](../../performance-chart-guidance.md#ref-24)

**性能重点与适用场景**　突出允许系统拒答或转交一部分样本后，已接纳样本的错误率或平均损失如何变化。适用于选择性分类、自动处理、拒答及人工复核。

**所需数据**　每个候选样本有可用于接纳决策的分数、真实结果、损失定义及总样本分母。知道哪些样本永远不允许接纳，并明确分数是越大越可信还是相反。

**绘制步骤**

1. 按可信度从高到低排序，或按不确定性从低到高排序。逐步放宽接纳门限，同分项按事先确定的规则整体接纳或作明确的并列处理。
2. 令接纳集合为 A，覆盖率为 |A|/n，风险为 A 中损失之和除以 |A|。无样本接纳时风险没有定义，跳过该点。
3. 横轴覆盖率，纵轴选择性风险，按实际门限作图。真实曲线可能局部下降，保留波动。若覆盖到 100%，末点应与全样本的同口径风险一致。
4. 标出可接受风险上限和满足要求的实测覆盖率，或在固定覆盖率比较风险。阈值若来自验证集，测试时报告实际获得的覆盖率。面积汇总须交代范围和算法。

- **首页图**　优先标出同一风险上限下的覆盖率差异，或同一覆盖率下的风险差异。两项都写会挤时只留主张所需的一项。
- **正文实验图**　补充拒绝比例、分数来源、损失函数、门限选择过程和不同组的风险。若要报告转人工后的系统效果，需要人工部分的结果。
- **数值示例**　总共 1000 例，系统接纳 800 例，其中 24 例错误。覆盖率 80%，已接纳风险 3%。24/1000 表达全体中的接纳错误占比。
- **核验与换图**　分母必须随接纳集合变化。若问题是概率能否被相信，转 40。只有单一拒绝设置时画单点或 04。
- **英文检索词**　`risk coverage curve` · `selective prediction` · `abstention`
- **认图依据**　横轴为实际接纳份额，纵轴为接纳集合内部的损失或错误率。

[返回本类](../../performance-chart-guidance.md#group-07) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
