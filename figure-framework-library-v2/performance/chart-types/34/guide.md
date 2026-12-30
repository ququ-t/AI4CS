# 34 吞吐与时延曲线 · Throughput–latency curve

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-34) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 6 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=6)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示长尾性能](../../performance-chart-guidance.md#intent)。字段可用 load, throughput, latency_statistic, workload。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-34"></a>

#### 34　吞吐与时延曲线（Throughput–latency curve）

`throughput_latency`　建议版面 通栏　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R18](../../performance-chart-guidance.md#ref-18)

**性能重点与适用场景**　突出提高服务吞吐时需要付出的延迟代价，以及在给定延迟上限下可以维持的实测吞吐。适合负载或并发逐步增加的推理、存储和数据库实验。

**所需数据**　每个运行点记录方法、负载档、请求到达率、实测完成吞吐、同一窗口的延迟统计量、失败率和硬件。若使用 P99，确认各档有足够观测。

**绘制步骤**

1. 固定工作负载分布、硬件和统计窗口，逐档施加负载，去掉明确界定的预热期。每档分别求实际完成数除以有效时长，以及同窗口时延分位数。
2. 横轴放实测吞吐并写 requests/s 或 tokens/s，纵轴放指定的时延和单位。各方法的实测点按加载顺序连线，出现吞吐回落时保留回折并标加载方向。
3. 用水平线标出时延上限，检查候选点是否满足失败率或稳态要求。每条路线在合格观测中找到横坐标最大的点，直接标注实测吞吐。
4. 若要报告跨阈值的插值估计，将其与实测点用不同符号区分并说明假设。队列仍增长或大量请求被拒时单独标记，不能声称可长期维持。

- **首页图**　一条时延上限线配两三个方法的合格实测点。若只比较这些点，可转 02 并在标题写清上限。
- **正文实验图**　补到达率、并发档位、队列策略、重复运行区间和不稳定区域。需要看达标请求比例时并列 36。
- **数值示例**　实测 (吞吐, P99) 为 (40, 60)、(65, 92)、(70, 145)，单位为请求/秒与 ms。在 100 ms 上限下，已测合格点最高为 65 请求/秒。
- **核验与换图**　核对横轴到底是输入负载还是成功完成速率。只有每个系统一个质量与成本点时用 16 的散点形式。
- **英文检索词**　`throughput latency tradeoff` · `P99 latency vs throughput` · `saturation`
- **认图依据**　横轴为实测吞吐，纵轴为时延，每个点代表不同负载下的一次测量。

[返回本类](../../performance-chart-guidance.md#group-06) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
