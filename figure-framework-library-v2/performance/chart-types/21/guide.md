# 21 参数响应折线图 · Sensitivity curve

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-21) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 4 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=4)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示参数敏感性](../../performance-chart-guidance.md#intent)。字段可用 parameter_value, controlled_conditions, score。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 2。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-21"></a>

#### 21　参数响应折线图（Sensitivity curve）

`sensitivity`　建议版面 通用　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R02](../../performance-chart-guidance.md#ref-02)

**性能重点与适用场景**　突出单个参数影响下的稳健区间、收益饱和、突然退化或最优实测档位。适合压缩率、阈值、批大小、候选数和上下文长度等有序变量。

**所需数据**　每个点需要参数真实取值、实测指标和其余受控条件。多种方法的参数须语义可比。若每个参数点分别调优其他参数，明确结果代表调优后的组合。

**绘制步骤**

1. 横轴按数值距离排参数，纵轴画目标指标。参数按倍数增长且全为正时可用对数横轴，刻度显示原值。零值不能直接放在对数轴。
2. 用明显标记给出每个实际测量点，再按参数顺序用直线段连接。离散档位只有在状态确实保持至下一档时才用阶梯线，并说明跳变发生在哪一边。
3. 多方法共享轴，改变颜色和线型。标出默认工作点与最佳实测点。若某段没有测量，不能用平滑曲线虚构峰值或穿过缺口。
4. 若要标“稳定区间”，先给出允许下降的阈值，画对应水平参考线，并指出符合标准的已测档位。未测点的稳定性需单独验证。

- **首页图**　一个主指标配一个默认点和一条允许损失线即可。只有两个档位时优先画点或 03，避免把两点连线解释为趋势。
- **正文实验图**　展示扫描范围、重复次数和区间。不同资源约束分别分面，避免在同一坐标上叠过多曲线。
- **数值示例**　参数为 0.1、0.2、0.5，得分为 77、82、81。最后一段横向间距为第一段的三倍。以最高已测值下降不超过 1 分为准，0.2 和 0.5 达标。
- **核验与换图**　确认横轴没有将不等距数值等距化。若变化的是无序模块名称，转 01 或 19。两个连续参数联动时看 22、23。
- **英文检索词**　`sensitivity analysis` · `hyperparameter sweep` · `threshold response`
- **认图依据**　横轴为实际取值，点是控制其他条件后的响应，曲线连接同一方法。

[返回本类](../../performance-chart-guidance.md#group-04) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
