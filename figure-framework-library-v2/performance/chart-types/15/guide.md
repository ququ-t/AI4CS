# 15 平行坐标图 · Parallel coordinates

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-15) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 3 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=3)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　Nature Communications 2025 · PDF 第 5 页 · Figure 3a · 七轴配置轨迹  
[首选原图](references/experiments/15_2025_Portfolio_F3a.png) · [同图上下文](references/experiments/15_2025_Portfolio_F3a_full.png) · [绘制分析与来源](references/experiments/15_2025_Portfolio_F3a.md)  
七根竖轴各有量程，优向统一朝上。同一条折线串起一个配置在所有指标上的值，背景解集衬托重点方案的取舍。

**先核材料**　[比较多维综合表现](../../performance-chart-guidance.md#intent)。字段可用 configuration, metric, value, axis_scale, direction。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-15"></a>

#### 15　平行坐标图（Parallel coordinates）

`parallel_coordinates`　建议版面 通栏　方法资料 [R08](../../performance-chart-guidance.md#ref-08)

**性能重点与适用场景**　突出同一个配置从质量、速度到资源消耗的完整轨迹，以及多个目标之间是否存在稳定的冲突。适合需要追踪几个具体配置在多个指标上如何取舍的场景。

**所需数据**　每行是完整配置，每列为指标。确认各列量程、量纲、方向及缺失值。不同配置之间需要有可解释的共同评价条件。

**绘制步骤**

1. 横向依次安排竖轴，指标顺序按阅读目的固定，例如质量、速度、内存效率、稳定性。希望直接比较的维度放相邻位置。
2. 给每轴确定上界和下界，标明单位。可以统一按上方更好组织，但要在代价轴显式反转刻度或注明所用效用变换。常数轴单列固定值，不做除零归一化。
3. 每个配置在各轴按实际尺度落点，用连续折线依次连接同一配置。缺值处保留断口，不能越过缺值直接接线。普通配置先画，强调的配置最后画。
4. 在首轴或末轴旁直接标出少量方法，保留端点刻度。线条遮挡严重时，固定轴序按配置族分面，或用背景淡线表示其余配置。

- **首页图**　宽幅区域内只高亮少量完整轨迹。若目标是精读每格数值，用 07 或 13。
- **正文实验图**　可增加更多配置、轴端原单位及分组图例。若存在相关性主张，另用散点或统计分析检验。
- **数值示例**　甲的得分为 87、时延为 70 ms，乙为 83、30 ms。将得分轴按上高下低、时延轴按上低下高绘制，两条线交叉，体现不同取舍。
- **核验与换图**　指定任意一条线，从第一根轴逐个追到最后，确保未在交点交换身份。交叉本身不证明因果关系。
- **英文检索词**　`parallel coordinates` · `multi-objective configurations`
- **认图依据**　每个指标各有一条竖轴，每条横跨多轴的线绑定一个配置。

[返回本类](../../performance-chart-guidance.md#group-03) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
