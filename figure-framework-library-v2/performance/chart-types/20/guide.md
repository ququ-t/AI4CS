# 20 瀑布图 · Waterfall chart

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-20) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 4 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=4)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　PVLDB 2018 · PDF 第 2 页 · Figure 2 · Q10 顺序优化  
[首选原图](references/experiments/20_2018_Quickstep_F2.png) · [绘制分析与来源](references/experiments/20_2018_Quickstep_F2.md)  
起点和终点从零计总时长。中间浮柱逐步衔接依次启用优化后的总耗时，未按此顺序进行的独立消融不能累加。

**先核材料**　[展示消融实验](../../performance-chart-guidance.md#intent)。字段可用 stage_order, observed_total, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-20"></a>

#### 20　瀑布图（Waterfall chart）

`waterfall`　建议版面 通用　方法资料 [R11](../../performance-chart-guidance.md#ref-11)

**性能重点与适用场景**　突出从初始系统到最终系统的累计变化路径，既能显示每一步贡献的方向，也能看到哪一步抵消先前收益。适用于逐步添加设计或严格可加的成本分解。

**所需数据**　需要按顺序测得的阶段总值，或有定义的有符号增量与可核对的起终值。各阶段单位、任务及评价口径相同。增量仅对给定路径有效。

**绘制步骤**

1. 按实际实验顺序列阶段，首柱从零到初值。对第 i 步计算 `Δ_i = 当前总值 − 上一步总值`。保留中间的负增量。
2. 浮动柱的两个纵坐标分别取上一步总值和当前总值。上升时由旧值向上，下降时由旧值向下。用细水平线连接前一柱终点和下一柱起点。
3. 用稳定的两种颜色或正负符号标增减。起始、终点和小计柱用中性色，从零起画。小计只展示当前累计量，不再次加入增量。
4. 末柱直接取最终实测总值。检查初值与所有路径增量之和是否等于末值，再为增量和总值分别加数字。

- **首页图**　只保留影响判断的阶段。合并相邻阶段必须给出可追踪的净变化，不能隐藏关键损失。
- **正文实验图**　同时记录改动顺序及每一阶段的控制条件。交换顺序可能产生不同增量，不宜把路径贡献写成唯一归因。
- **数值示例**　成功率从 40% 到 60%、52%、79%，浮动条依次标 +20、−8、+27 pp。终值为 79%，净变化为 +39 pp。
- **核验与换图**　独立地从完整模型移除 A、B、C 得到的差值可能有重叠。即使能算术相加也不能按此路径展示，使用 19。
- **英文检索词**　`waterfall chart` · `cumulative improvements` · `incremental ablation`
- **认图依据**　首尾从零起，中间各条连接连续两次总值。

[返回本类](../../performance-chart-guidance.md#group-04) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
