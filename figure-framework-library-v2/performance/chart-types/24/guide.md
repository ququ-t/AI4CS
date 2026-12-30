# 24 带区间的学习曲线 · Learning curve + band

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-24) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 4 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=4)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　NeurIPS 2025 · PDF 第 8 页 · Figure 1 · 八任务学习曲线  
[首选原图](references/experiments/24_2025_VDRL_F1.png) · [同图局部](references/experiments/24_2025_VDRL_F1_detail.png) · [绘制分析与来源](references/experiments/24_2025_VDRL_F1.md)  
八个任务按训练步数对齐。每个进度的中心线和阴影分别表示四个种子的平均回报和标准差，带宽不能当成置信区间。

**先核材料**　[展示参数敏感性](../../performance-chart-guidance.md#intent)。字段可用 step, center, lower, upper, interval_type, run_count。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 0，正文严格匹配 2。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 5.9–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-24"></a>

#### 24　带区间的学习曲线（Learning curve + band）

`learning_band`　建议版面 通栏　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R13](../../performance-chart-guidance.md#ref-13)

**性能重点与适用场景**　突出训练速度、样本效率、达到目标的时间和多次运行稳定性。固定更新次数、固定样本量和固定墙钟时间分别检验不同主张。

**所需数据**　需要按运行 ID 组织的训练轨迹，以及同一检查点的指标和时间或样本量。也可直接使用已报告的中心与区间，但需知道区间含义和运行数。

**绘制步骤**

1. 按主张选横轴。比较硬件或调度效率用实际时间，比较样本效率用累计样本数。先核对步长、批大小和评估频率。
2. 对齐可比进度点，必要时只用共同观测点，或注明插值方法与区间。早停、失败及后段缺测不得默认用最后一个值填充。记录每个位置有效运行数。
3. 在每个位置计算中心量和对应上下界，例如均值与标准差，或中位数与分位区间。先画半透明上下界带，再在上方画中心线。区间类型在图例或 caption 中明示。
4. 画出目标水平和已测达到目标的检查点。若主张“平均多久达标”，应逐运行求首次达标时刻并说明未达标者，不能用均值曲线穿线的时间代替。

- **首页图**　保留一条重点线和少量参照线。色带重叠时按方法分面或只在关键检查点画区间。省略频繁的点标签。
- **正文实验图**　可加入淡色原始轨迹、每点运行数以及平滑方式。点态置信区间不要标为整条曲线的同时置信带。
- **数值示例**　在第 10k 步，三个独立运行得分为 70、72、74，均值为 72，样本标准差为 2。若展示均值 ± 1 SD，此处带宽从 70 到 74。
- **核验与换图**　核对每个进度点的有效样本和实际纵轴范围。单次训练只画实测轨迹，不能把时间滑窗的波动标为跨运行不确定性。
- **英文检索词**　`learning curve` · `training dynamics` · `mean shaded standard deviation`
- **认图依据**　横轴为训练进度，中心线与上下带来自同一进度的重复测量。

[返回本类](../../performance-chart-guidance.md#group-04) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
