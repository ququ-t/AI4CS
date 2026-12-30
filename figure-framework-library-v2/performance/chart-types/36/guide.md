# 36 服务目标达标率曲线 · SLO attainment curve

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-36) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 6 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=6)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　MLSys 2025 · PDF 第 9 页 · Figure 7  
[首选原图](references/experiments/2025_MLSys_SOLA_F7.png) · [绘制分析与来源](references/experiments/2025_MLSys_SOLA_F7.md)  
横轴是每秒请求数，纵轴是联合达标比例。上下两排分别使用紧、松门限，列分工作负载，方法图例只占一行。

**先核材料**　[展示长尾性能](../../performance-chart-guidance.md#intent)。字段可用 arrival_rate, latency_limit, success_count, total_count, target_rate。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 5.65–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-36"></a>

#### 36　服务目标达标率曲线（SLO attainment curve）

`slo_attainment`　建议版面 通用　方法资料 [R18](../../performance-chart-guidance.md#ref-18)

**性能重点与适用场景**　突出服务在不同负载下有多少请求满足明确目标，以及达标比例维持在要求之上的负载范围。适合首字延迟、逐 token 延迟、总响应时间或联合约束。

**所需数据**　每档保存纳入分母的请求标识、成功状态、各项目标的实测值、门限、负载和观测窗口。说明超时、拒绝与窗口末未完成请求的处理。

**绘制步骤**

1. 写出每个请求的合格判断。联合要求时在同一请求上逐项判定再取交集。把请求级上限与系统要求的达标比例分别记录。
2. 按系统与负载档分组，算合格请求数除以约定总数。若分母为所有提交请求，失败、拒绝和超时不得因缺失时延而从分母消失。
3. 横轴放施加的到达率或并发数，纵轴放达标比例。用点标实测、细线连接相邻档，画系统比例目标的水平线。观测反弹时保留原值。
4. 标出满足规则的负载点和分母。若要声称整个负载范围都合格，检查更低档是否全部符合。达标吞吐需另以合格数除以有效时长计算。

- **首页图**　将单请求条件写在轴名或短注中，目标线直接标 95% 等要求。只强调实测范围内的合格负载。
- **正文实验图**　逐档给 n、拒绝率、重试策略和重复测量区间。联合指标可补两条边际达标线解释瓶颈。
- **数值示例**　1000 个提交请求中 980 个完成，其中 940 个同时满足两项时延约束。全提交口径达标率 94%，未达到 95% 目标。
- **核验与换图**　两个单项达标率不能直接相乘估计联合比例。只有一个固定负载点时用 04，只有固定窗口的完整时延样本可用 31。
- **英文检索词**　`SLO attainment` · `fraction meeting deadline` · `request rate`
- **认图依据**　横轴为外部负载，纵轴为符合条件的占比，常配指定的目标水平线。

[返回本类](../../performance-chart-guidance.md#group-06) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
