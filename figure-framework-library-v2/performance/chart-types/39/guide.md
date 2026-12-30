# 39 精确率–召回率曲线 · Precision–recall curve

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-39) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 7 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=7)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示分类性能](../../performance-chart-guidance.md#intent)。字段可用 true_label, score, positive_class, prevalence。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-39"></a>

#### 39　精确率–召回率曲线（Precision–recall curve）

`pr`　建议版面 通用　方法资料 [R22](../../performance-chart-guidance.md#ref-22)、[R38](../../performance-chart-guidance.md#ref-38)、[R39](../../performance-chart-guidance.md#ref-39)

**性能重点与适用场景**　突出追求更高召回时，被判为正的样本中还能保留多高精确率。适用于正类稀少的检测、事件识别和按分数取回结果的任务。

**所需数据**　需要真值、正类定义、可排序分数和测试集正例总数。涉及目标检测时还要记录 IoU、匹配、重复检测、类别和平均精度采用的评测协议。

**绘制步骤**

1. 按分数降序扫描阈值，同时纳入整组同分项。对每个非空预测正集计算精确率 TP/(TP+FP) 与召回率 TP/(TP+FN)，FN 为漏掉的正例。
2. 横轴为召回率，纵轴为精确率，通常固定 0–1。按协议画原始阈值点、阶梯或插值包络，保留真实波动。无预测正例时的绘图端点须注明约定。
3. 普通二分类可画测试集正例占比的水平参照线。只在相同任务、抽样分布和协议下比较。标出指定召回要求下可实际选择的阈值点。
4. 若标 AP，按评测定义计算。例如非插值 AP 按召回递增顺序累加每次召回增量乘该步精确率。梯形积分面积、插值 AP、跨类 mAP 须分别命名。

- **首页图**　只标一个目标召回下的精确率及其参照。类别基率影响判断时保留基率线或一句短注。
- **正文实验图**　交代逐类或微、宏平均，阈值和并列分数处理。给出原始与插值曲线时使用不同线型并注明计算方法。
- **数值示例**　共 20 个正例，取回 25 个样本且 15 个为真阳性，召回 75%、精确率 60%。在横轴 0.75、纵轴 0.60 处加工作点。
- **核验与换图**　没有正例时不能按常规定义计算召回。不可把一个 F1 或 AP 值画成 PR 曲线。若关心固定候选数下的召回，选 42。
- **英文检索词**　`precision recall curve` · `PR curve` · `average precision`
- **认图依据**　横轴召回，纵轴精确率，曲线由判定阈值或检索截断变化产生。

[返回本类](../../performance-chart-guidance.md#group-07) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
