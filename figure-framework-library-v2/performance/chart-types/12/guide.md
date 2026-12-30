# 12 性能剖面图 · Performance profile

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-12) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 2 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=2)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　Mathematical Programming 2002 · PDF 第 7 页 · Fig. 4.1  
[首选原图](references/experiments/Profiles-p7.png) · [绘制分析与来源](references/experiments/Profiles-p7.md)  
各任务耗时除以该任务最快成功耗时，横轴从一倍开始。四条阶梯用相同尺度显示各方法在给定倍数内覆盖的任务比例。

**先核材料**　[展示多方法、多数据集结果](../../performance-chart-guidance.md#intent)。字段可用 method, task_id, positive_cost, success, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 0，正文严格匹配 2。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-12"></a>

#### 12　性能剖面图（Performance profile）

`performance_profile`　建议版面 通栏　方法资料 [R06](../../performance-chart-guidance.md#ref-06)、[R31](../../performance-chart-guidance.md#ref-31)

**性能重点与适用场景**　突出算法在多少任务上最快、多少任务接近各自最优，以及允许更宽耗时预算时能覆盖多少任务。适合大规模求解器、查询执行器或推理系统的多任务正耗时对照。

**所需数据**　需要固定候选方法集合、共同任务集、成功标准及每项方法在每个任务上的正成本。先定义重复测量如何聚合。失败保留，任务间成本可以相差多个数量级。

**绘制步骤**

1. 对任务 p，取所有成功方法中最小正成本 m。成功方法 s 的比值为 `r(p,s) = cost(p,s) / m`。失败记为无穷大。所有方法都失败时，若保留该任务则全部记为无穷大并单列说明。
2. 从 1 开始选容许倍数 τ。对每个方法算 `ρ(τ) = 满足 r ≤ τ 的任务数 / 预定任务总数`。已知失败不会在有限阈值跳升，普通缺测应另查原因。
3. 横轴为相对最优耗时倍数，纵轴为覆盖比例。按每个实际比值画向上跳的右连续阶梯。跨度大时使用对数横轴，刻度仍写 1×、2×、4×。
4. 在 1× 和一个有业务含义的容许倍数上标读数。并列最快可以同时计入多个方法。可视区右端若没有覆盖所有有限比值，不得称作最终成功率。

- **首页图**　保留少量代表性方法，但计算最优值的候选集合必须写清。隐藏某条曲线不能无说明地改变其他方法的分母或最优参照。
- **正文实验图**　展示更宽的横轴与失败数。若用另一种“超过分数阈值的比例”曲线，要重新定义分数标准化、方向和分母，不能沿用耗时倍数解释。
- **数值示例**　四个任务的相对耗时为 1、1.2、2、失败。在 1×、1.5×、2× 处覆盖率分别为 25%、50%、75%。再放宽有限倍数也不能让失败项计为成功。
- **核验与换图**　检查所有有限比值不小于 1、每条线不下降。若基准固定为单个方法且只需少数具体加速值，可改 07 或 09。
- **英文检索词**　`Dolan Moré performance profile` · `performance ratio` · `fraction of problems solved`
- **认图依据**　横轴从相对最优的 1 倍起，纵轴为任务覆盖率，曲线单调上升。

[返回本类](../../performance-chart-guidance.md#group-02) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
