# 18 有序连线散点图 · Connected scatterplot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-18) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 3 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=3)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　NAACL 2025 · PDF 第 4 页 · Figure 3 · 同策略档位轨迹  
[首选原图](references/experiments/18_2025_TAF_F3.png) · [绘制分析与来源](references/experiments/18_2025_TAF_F3.md)  
四列任务共用图例，上下两排分别读两种效果。点由实测时延和效果定位，只有同一策略内真实有序的参数档位才相连。

**先核材料**　[展示性能与成本的权衡](../../performance-chart-guidance.md#intent)。字段可用 configuration, order, x_value, y_value。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-18"></a>

#### 18　有序连线散点图（Connected scatterplot）

`connected_scatter`　建议版面 通栏　方法资料 [R01](../../performance-chart-guidance.md#ref-01)

**性能重点与适用场景**　突出一个可控量改变时，成本与质量怎样一起移动。例如搜索宽度增大后召回率先升后稳，而延迟仍持续增加。重点在轨迹与拐点。

**所需数据**　每条轨迹对应固定的方法族或控制方案，含真实顺序、两项测量和参数标识。横纵轴都可以发生回退，不能根据横坐标重新猜测顺序。

**绘制步骤**

1. 先按真实时间、预算档位或迭代步排序。相同档位有重复运行时，沿用既定汇总规则或拆成独立轨迹，不任意串接重复测量。
2. 用两项实测值定位每个点。再按原顺序连接邻近点，线只表示顺序关系。若中间档位缺测则中断或明确标记未测跨度。
3. 标出首尾参数值和关键转折。方向仍不明显时，用编号、少量箭头或渐变深浅中的一种。轨迹交叉处用点形区分所属系列。
4. 若要标明边际收益，选择相邻的两个实测点，分别写成本变化与质量变化。不能把折返路径裁剪成表面单调的曲线。

- **首页图**　适合一个主方法与一条参照轨迹。标签以起点、转折和终点为主，完整档位可进入图注。
- **正文实验图**　可按方法共享坐标分面，加不同运行的离散点。若关注任意预算下的最优选择，另给 16。
- **数值示例**　按搜索宽度 2、4、8 的顺序，(时延, 召回率) 为 (20,70)、(35,81)、(33,83)。最后一段应向左上折返，不能按 20、33、35 排序。
- **核验与换图**　核对每条边两端只有计划内的控制量改变。无序的独立算法不应连线，保留普通散点。
- **英文检索词**　`connected scatterplot` · `parameter trajectory` · `budget sweep`
- **认图依据**　两个连续量确定位置，第三个有序变量决定连线顺序。

[返回本类](../../performance-chart-guidance.md#group-03) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
