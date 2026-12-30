# 22 双参数热力图 · Parameter grid

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-22) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 4 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=4)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示参数敏感性](../../performance-chart-guidance.md#intent)、[展示空间分布或双变量响应](../../performance-chart-guidance.md#intent)。字段可用 param_x, param_y, score, observed。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.25–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-22"></a>

#### 22　双参数热力图（Parameter grid）

`parameter_grid`　建议版面 通用　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R04](../../performance-chart-guidance.md#ref-04)

**性能重点与适用场景**　突出两个参数共同变化时的高性能区域、敏感边界与容错范围。适合离散搜索网格、采样预算有限或未测组合较多的情况。

**所需数据**　每个格子有两个参数的真实取值和一个实测响应。重复条件用固定规则汇总。额外变量必须固定或分面。未测和运行失败需要不同标志。

**绘制步骤**

1. 分别按实际值给横纵参数排序。若格子等宽，标题说明按离散档位展示。若要表现真实数值跨度，按相邻采样点中间位置划边界并解释边界假设。
2. 用同一响应量的连续色标填充已测格。格内需要精读时加数字。未测组合留白加斜纹，失败使用独立符号，不能与最低性能共用颜色。
3. 给最佳实测格加单层描边，默认配置加另一种形状。若强调稳健性，可依据已定义阈值勾出达标格群，但不要跨过未测格。
4. 多种模型比较时，固定行列顺序、色阶范围和标志含义。比较同一行或同一列时，解释固定的是哪一个参数。

- **首页图**　保留完整的核心网格、参数刻度和色条。若格内数字太密，只标默认、最高及关键退化格。
- **正文实验图**　报告每格重复次数。可另用一幅同尺寸矩阵显示波动，避免一个格子同时堆放均值、标准差和排名。
- **数值示例**　行为 k = 4、8、16，列为 λ = 0.1、0.2、0.3。若 k = 16 且 λ = 0.2 处实测 90 分，描边该格。若相邻格未测，就不能称整个邻域都稳定。
- **核验与换图**　逐格查两个参数坐标，尤其检查纵轴是否翻转。采样足够密且需要讨论连续水平集时才考虑 23。
- **英文检索词**　`hyperparameter grid` · `two parameter sensitivity heatmap` · `grid search`
- **认图依据**　两个轴都是可控制的实验参数，色块表示响应。

[返回本类](../../performance-chart-guidance.md#group-04) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
