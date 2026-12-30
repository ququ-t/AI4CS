# 11 对角线对照散点图 · Parity plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-11) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 2 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=2)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示多方法、多数据集结果](../../performance-chart-guidance.md#intent)。字段可用 instance_id, baseline_value, new_value, direction, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-11"></a>

#### 11　对角线对照散点图（Parity plot）

`parity`　建议版面 通用　方法资料 [R02](../../performance-chart-guidance.md#ref-02)

**性能重点与适用场景**　突出同一批实例上两种方法的相对表现、逆转点和差距是否随基础难度变化。数据很多时，可以用较小面积保留每个配对观测。

**所需数据**　每个任务或实例有两个明确配对的读数，使用同一量纲与可比尺度。不得把毫秒与准确率作为一对放到等值线两侧。

**绘制步骤**

1. 设横轴为参照、纵轴为本文，范围同时覆盖所有成对值。两轴采用相同起止点、相同变换和相同单位长度，绘图区尽量正方形。
2. 画对角参照线 y = x。越高越好时线上方表示本文更好，耗时等越低越好时线下更好。就近写一处方向提示。
3. 一个实例一个点。点密集时减小点径、使用透明度或二维分箱，并交代颜色代表数量。禁止使用会让点跨过等值线的随机扰动。
4. 若比较正耗时且跨多个数量级，可使用双对数轴，并画 2× 等比辅助线。在线性坐标中同一横坐标上的竖直差为原始差，不能把到斜线的距离直接标成百分点。

- **首页图**　用一条等值线和少数有解释价值的点标注，去掉逐点长名。图例能被轴名替代时不重复放置。
- **正文实验图**　报告原有实例数、完整配对数和超时数。可另画差值对基准的关系，检查极端值是否只来自某组任务。
- **数值示例**　参照 60 ms、本文 45 ms 的点落在 (60,45)，在线下，节省 15 ms。另一个点 (30,42) 在线上方，表示变慢。
- **核验与换图**　沿横纵轴分别反查一对值。若两轴是不同目标，如成本和质量，用 16。若每个任务都需精读跨度，用 03。
- **英文检索词**　`parity plot` · `comparison scatter identity line` · `baseline vs proposed`
- **认图依据**　横纵轴是同一量的两次测量，存在 y = x 参考线。

[返回本类](../../performance-chart-guidance.md#group-02) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
