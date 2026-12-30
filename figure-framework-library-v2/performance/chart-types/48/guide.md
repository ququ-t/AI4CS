# 48 屋顶线图 · Roofline plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-48) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 8 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=8)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　ICS 2025 · PDF 第 8 页 · Figure 1  
[首选原图](references/experiments/2025_ICS_GPUModels_F1.png) · [绘制分析与来源](references/experiments/2025_ICS_GPUModels_F1.md)  
双对数轴上，带宽斜线与不同精度的计算上限水平线限定性能边界。点位由内核的算术强度与实测吞吐决定，硬件分别成图。

**先核材料**　[展示计算过程及并行关系](../../performance-chart-guidance.md#intent)。字段可用 arithmetic_intensity, measured_throughput, peak_compute, bandwidth, precision。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 5.75–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-48"></a>

#### 48　屋顶线图（Roofline plot）

`roofline`　建议版面 通用　方法资料 [R29](../../performance-chart-guidance.md#ref-29)

**性能重点与适用场景**　突出算子的实测计算速率距给定硬件的带宽与算力上界有多远，适合解释算术强度变化、数据复用和不同优化的潜在限制。

**所需数据**　需要同一工作量下的运算数 F、指定存储层传输字节 B、实测秒数 t、该层带宽上界 BW 和匹配精度及计算单元的算力上界 Ppeak。

**绘制步骤**

1. 统一单位与操作计数约定，包括乘加如何计数。计算算术强度 I＝F/B，实测速率 P＝F/t。若使用 GB/s 和 GFLOP/s，要保持一致的十进制换算。
2. 以 I 为横轴、P 为纵轴，通常均取对数。画 P＝BW×I 的斜线与 P＝Ppeak 的水平线，取两者较小值形成屋顶，交点 I*＝Ppeak/BW。
3. 在 (I,P) 放每个算子的实测点，标运算精度与访存层级。比较优化前后时只连接同一算子的两个版本。多层带宽线要各自匹配对应的数据流量口径。
4. 标出关键点与相应上界的比率。左侧上界由带宽决定，右侧由算力决定。若实测远低于上界，继续核查并行度、访问模式和其他开销后再判断实际瓶颈。

- **首页图**　保留一套匹配的屋顶线和少数关键算子。标带宽、算力与主要工作点。极窄位置可只给实测吞吐，屋顶线移正文。
- **正文实验图**　交代硬件、频率、数据类型、稀疏性、峰值来源、计数器、存储层级以及测量窗口。峰值可注明理论值或持续实测值。
- **数值示例**　带宽 50 GB/s、算力 500 GFLOP/s，交点为 10 FLOP/B。I＝4 时上界为 200 GFLOP/s，实测 150 GFLOP/s 相当于该上界的 75%。
- **核验与换图**　点超过上限时核查精度、时间和字节统计。仅有模型参数量、总 FLOPs 和耗时仍缺传输字节，改用 16 的普通散点。
- **英文检索词**　`Roofline model` · `operational intensity` · `memory bandwidth` · `FLOP/s`
- **认图依据**　通常是双对数轴，斜向带宽线接水平算力线，实测算子落在同一坐标系内。

[返回本类](../../performance-chart-guidance.md#group-08) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
