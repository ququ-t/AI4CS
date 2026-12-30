# 30 配对估计图 · Paired estimation plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-30) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 5 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=5)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　Frontiers in Psychology 2021 · PDF 第 8 页 · Figure 5A  
[首选原图](references/experiments/30_2021_Learning_F5A.png) · [同图上下文](references/experiments/30_2021_Learning_F5A_full.png) · [绘制分析与来源](references/experiments/30_2021_Learning_F5A.md)  
看 A 的上下两层。上层连接每个对象的一对结果，下层用独立差值轴显示均差、区间、重采样分布和零线。只读个体变化可选 06。

**先核材料**　[展示变化前后](../../performance-chart-guidance.md#intent)。字段可用 pair_id, before, after, resampling_unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-30"></a>

#### 30　配对估计图（Paired estimation plot）

`paired_estimation`　建议版面 通栏　方法资料 [R16](../../performance-chart-guidance.md#ref-16)、[R35](../../performance-chart-guidance.md#ref-35)

**性能重点与适用场景**　突出同一批对象前后的变化，以及平均或中位变化的大小和不确定性。适合相同样本、测试实例或有合理一一匹配设计的重复运行。

**所需数据**　每对有唯一标识、参照值、本文值和共同条件，记录未配对项及其原因。明确目标是配对差均值、差的中位数，还是需要重算的整体指标差。

**绘制步骤**

1. 按标识连接两张记录表，检查一对多、重复和缺失。对可逐对相减的量计算 dᵢ＝本文ᵢ−参照ᵢ。选择与研究问题一致的效应统计量。
2. 左区设置两个分类位置和共同原值纵轴，按真实数值画每对端点，以细线连接同一对象。保持连线身份，避免为减少交叉而重新配对。
3. 右区使用标明单位的差值轴，画零线和效应点。若用配对 bootstrap，每次对独立配对单位有放回抽样，双方使用同一组索引，逐次重算效应后按所选方法取区间。
4. 可在效应旁画重采样分布轮廓，注明它代表估计量。标出配对数、效应、区间、重采样单位和方法。F1 等非线性指标按抽到的样本分别重算后再相减。

- **首页图**　配对少时保留细线与右侧效应。配对多且线条糊成一片时直接给 29 的配对效应行和配对数。
- **正文实验图**　展示个体变化、重采样次数与随机种子、缺对处理、聚类策略及预先选定的统计量。
- **数值示例**　三对得分 70→73、80→79、65→69，差为 +3、−1、+4，均差 +2 分。小例只示范配对与算差，不据三对数据宣称稳定。
- **核验与换图**　核对每条线的两端标识相同。只有两组汇总均值时用 03 或 05。无配对设计时应采用适合独立组的分析和 29。
- **英文检索词**　`paired estimation plot` · `Gardner–Altman plot` · `paired mean difference`
- **认图依据**　一侧有逐对原值连线，另一侧为配对效应及其区间，有时带自助分布。

[返回本类](../../performance-chart-guidance.md#group-05) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
