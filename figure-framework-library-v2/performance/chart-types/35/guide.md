# 35 强扩展曲线 · Strong scaling

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-35) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 6 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=6)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　Procedia Computer Science 2025 · PDF 第 4 页 · Figure 1  
[首选原图](references/experiments/2025_ProcediaComputerScience_Leonardo_F1.png) · [绘制分析与来源](references/experiments/2025_ProcediaComputerScience_Leonardo_F1.md)  
看左图。固定总工作量，横向按倍增的节点数排布，纵向为相对单节点的加速比。实测点与理想虚线的间隔显示扩展损失。

**先核材料**　[展示长尾性能](../../performance-chart-guidance.md#intent)。字段可用 device_count, elapsed_time, baseline_time, fixed_workload。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-35"></a>

#### 35　强扩展曲线（Strong scaling）

`strong_scaling`　建议版面 通用　方法资料 [R19](../../performance-chart-guidance.md#ref-19)

**性能重点与适用场景**　突出固定总问题规模时增加设备或线程的加速收益、偏离理想线的程度和收益递减位置。适合并行训练、批量处理和科学计算。

**所需数据**　记录总工作量、设备类型与数量 p、各规模的运行时间 T(p)、参照数量 p₀ 和重复测量口径。保持全局任务、精度、数据量和计时边界可比。

**绘制步骤**

1. 以能实际完成任务的最小参照规模为起点。计算加速 S(p)＝T(p₀)/T(p)，理想加速为 p/p₀，相对并行效率为 S(p)/(p/p₀)。
2. 横轴用真实设备数量，纵轴用加速倍数。画通过 (p₀, 1) 的理想参考线。若采用以 2 为底的对数横轴，按相同坐标映射重算理想线位置。
3. 对每个设备数画实测点，按规模相连。多方法比较若各自使用不同基线，写明基准时间，另给绝对耗时以判断实际快慢。
4. 标出目标规模的加速与效率。若超出理想线，核查缓存、算法、内存或测量波动后再解释。让未能运行的规模保持缺口并说明原因。

- **首页图**　一条理想线、一条实测线和末端的倍数通常足够。保留参照规模及工作量固定的说明。
- **正文实验图**　并列绝对时间、效率或通信开销。不同模型规模分别作图，列清全局批量和计时范围。
- **数值示例**　2 张卡用 120 s，8 张卡用 40 s。以 2 卡为参照，加速 3×，理想 4×，相对并行效率 75%。
- **核验与换图**　若每卡工作量固定而总规模随卡数增长，应改画弱扩展的耗时或效率，并明确新的理想关系。不能套用上述固定工作量公式。
- **英文检索词**　`strong scaling` · `parallel speedup` · `fixed problem size`
- **认图依据**　设备数量对加速倍数，理想与实测同时出现，工作总量固定。

[返回本类](../../performance-chart-guidance.md#group-06) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
