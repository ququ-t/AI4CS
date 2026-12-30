# 42 召回率随 K 变化的阶梯图 · Recall@K

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-42) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 7 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=7)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　COLING 2020 · PDF 第 4 页 · Figure 1  
[首选原图](references/experiments/42_2020_WikiUMLS_F1.png) · [绘制分析与来源](references/experiments/42_2020_WikiUMLS_F1.md)  
候选深度按倍增顺序排布，离散点给出各方法的 Recall@K，原例每个查询只有一个真值。原图用线引导阅读，未测整数 K 不作插值，也不把折线当作实测阶梯。

**先核材料**　[展示分类性能](../../performance-chart-guidance.md#intent)。字段可用 cutoff, recall, aggregation_rule。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-42"></a>

#### 42　召回率随 K 变化的阶梯图（Recall@K）

`recall_at_k`　建议版面 通用　方法资料 [R25](../../performance-chart-guidance.md#ref-25)

**性能重点与适用场景**　突出扩大检索候选集能找回多少相关项、召回何时趋于饱和，以及固定候选预算下不同系统的差距。适合检索、推荐、向量搜索与候选生成。

**所需数据**　需要查询标识、按排名排列的候选、相关集合或明确的真值近邻、K 列表、去重和并列规则。确定无相关项查询如何处理，记录宏平均或样本池汇总。

**绘制步骤**

1. 固定候选库和相关性协议。对每个查询 q，取其前 K 个结果，与相关集合 Gq 求交。通常单查询 Recall@K 为命中相关项数除以 |Gq|。
2. 对同一批有效查询按协议汇总。若定义为“至少命中一次”的查询比例，应注明 Hit@K 或该领域的 Recall@K 特定定义。近邻评测写清真值集合大小是否也随 K 改变。
3. 横轴使用真实整数 K，纵轴为召回。逐个 K 均有记录时从 K 到 K+1 前保持该级别，在新整数处跳变。只有 K＝1、5、10 时用三个实测点，未测位置不补台阶。
4. 标出预先给定预算或首次达到目标的已测 K。对固定真值和同一排序前缀，召回应非递减。重新运行近似搜索或改变真值集时需解释偏离。

- **首页图**　保留业务常用的两三个 K 和一个直接标值。单一 K 比较多个方法或数据集时选 02 或 07。
- **正文实验图**　展示完整深度、查询计数、置信区间、候选库大小与去重规则。要表达增加 K 的实测代价可另加 16 或 18。
- **数值示例**　某查询有 4 个相关项，排在第 1、4、8、12 位。Recall@1＝25%，@5＝50%，@10＝75%。此查询在这三档的 Hit@K 均为 1。
- **核验与换图**　检查分母是全体相关项、查询总数还是前 K 个结果。命中相关项数除以 K 通常是 Precision@K，只有一个数时不用阶梯图。
- **英文检索词**　`recall at K` · `Recall@K` · `retrieval depth` · `top-k retrieval`
- **认图依据**　横轴是候选深度 K，纵轴是按明确定义统计的召回，阶梯或离散点随 K 展开。

[返回本类](../../performance-chart-guidance.md#group-07) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
