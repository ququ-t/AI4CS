# 43 分段堆叠条 · Stacked bars

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-43) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 8 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=8)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示组成比例](../../performance-chart-guidance.md#intent)。字段可用 configuration, stage, additive_value, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。窄栏。首页严格匹配 2，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-43"></a>

#### 43　分段堆叠条（Stacked bars）

`stacked`　建议版面 窄栏　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R02](../../performance-chart-guidance.md#ref-02)

**性能重点与适用场景**　突出总开销由哪些阶段构成、优化主要减少了哪部分，或比较各方案资源占比。适合互斥时间、内存分类、能耗分项、字节数和请求类别。

**所需数据**　每个方法有同一计量窗口内的互斥组成项、统一单位、可核对的合计数及残差。确认不同组件的峰值是否同时发生，时间段是否重叠。

**绘制步骤**

1. 对同一配置将分项求和，与独立记录的总量核对。若有可解释且非负的剩余，列为其他或未归因。若分项重叠或口径冲突，先处理重计。
2. 强调总成本时使用原量纲，横轴从零起。强调份额时每行除以该行总量画成 100% 条，标出每行真实总量。合计为零时不计算比例。
3. 固定阶段顺序与颜色，以各阶段累积值为边界绘制相邻矩形。最想直接比较的分段尽量贴零点。相邻极小段可合并为有定义的其他。
4. 条末对齐显示总量。段内足够宽时再标数值，过窄时移到外部或附表。对比同一分段的变化可加短引线、独立点列或 05。

- **首页图**　两三条横向堆叠配共享图例。若要说明总体提速，优先绝对耗时，条末显示总数。
- **正文实验图**　并列绝对量和组成比时明确区分单位，解释归因规则以及未计入开销。若要解释并行重叠另画 46。
- **数值示例**　读取、计算、写回耗时原为 20、58、14 ms，改后为 10、36、8 ms。互斥时总量为 92 与 54 ms，计算段减少 22 ms。
- **核验与换图**　不能将分项 P99 相加当作端到端 P99，也不能将各组件不同时刻的峰值相加当作系统峰值。单个总量分解也可参考[饼图与环图](../../performance-chart-guidance.md#v03)。
- **英文检索词**　`stacked latency breakdown` · `resource breakdown` · `100% stacked bar`
- **认图依据**　同一条内有相邻的组成段，段长合计表示总量或 100%。

[返回本类](../../performance-chart-guidance.md#group-08) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
