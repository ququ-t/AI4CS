# 46 并行时间线 · Gantt / trace timeline

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-46) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 8 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=8)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　PVLDB 2024 · PDF 第 2 页 · Figure 1  
[首选原图](references/experiments/2024_PVLDB_GENTI_F1.png) · [绘制分析与来源](references/experiments/2024_PVLDB_GENTI_F1.md)  
每种方法用成对的 CPU 和 GPU 轨道，块端标起止时刻，同组上下重叠显示并行。各组时间尺度不同，跨组比较总时长须读数或重排。

**先核材料**　[展示计算过程及并行关系](../../performance-chart-guidance.md#intent)。字段可用 resource, start_time, end_time, clock。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-46"></a>

#### 46　并行时间线（Gantt / trace timeline）

`timeline`　建议版面 通栏　方法资料 [R27](../../performance-chart-guidance.md#ref-27)

**性能重点与适用场景**　突出各设备或线程何时开始、重叠多久、哪里在等待，以及优化怎样减少整体完成时间。适合并行流水、调度、通信与计算重叠的实测轨迹。

**所需数据**　需要事件标识、资源或线程、开始与结束时间、时钟来源、事件类别。若要证明因果等待或关键路径，还需要依赖关系、同步事件或调度记录。

**绘制步骤**

1. 统一时钟和单位，校正跨设备偏移，选择共同起点与结束边界。对比优化前后时选同一工作单元，别把每条轨道的首个事件各自移到零点。
2. 横轴为真实时间，纵向每行一个资源。事件的左端取开始时刻，宽度取结束减开始。单轨道内部允许重叠时拆子轨，避免相互遮挡。
3. 用稳定颜色或纹理区分计算、I/O 和等待。只对记录明确的依赖加箭头。重叠区可用两条垂直引导线标记，空隙无记录时不能直接断言空闲。
4. 用外侧括号标端到端时间。两区间的重叠为 max(0, min(结束时刻)−max(开始时刻))。多区间总活动时间按并集合并。关键路径需结合依赖和资源约束分析。

- **首页图**　截取一个注明范围的典型窗口，给 2–4 条关键轨道和一处重叠。若标加速，另给完整工作量的实测总时长。
- **正文实验图**　放前后两套对齐轨迹，注明时钟精度、采样方式、重复次数、截取依据与完整统计。极短事件可局部放大。
- **数值示例**　CPU 在 0–5 ms 工作，GPU 在 3–9 ms 工作。重叠 2 ms，覆盖区间 9 ms。简单相加的 11 ms 表示两条轨道活动量之和。
- **核验与换图**　对照事件开始和结束时间重算块宽。只有总阶段耗时且没有时间戳时不能复原并行顺序。互斥时可画 43。
- **英文检索词**　`execution timeline` · `Gantt chart` · `trace overlap` · `GPU stream`
- **认图依据**　多条资源轨道共用时间轴，块左端和右端分别对应真实起止时刻。

[返回本类](../../performance-chart-guidance.md#group-08) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
