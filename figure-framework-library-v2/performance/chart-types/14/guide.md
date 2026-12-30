# 14 雷达图 · Radar chart

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-14) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 3 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=3)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[比较多维综合表现](../../performance-chart-guidance.md#intent)。字段可用 method, dimension, normalized_value, axis_scale。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.2–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-14"></a>

#### 14　雷达图（Radar chart）

`radar`　建议版面 通用　方法资料 [R07](../../performance-chart-guidance.md#ref-07)

**性能重点与适用场景**　突出少量方法的能力轮廓、互补项和短板。适合有固定维度定义及可解释参考范围的多任务能力比较。精确排名或微小差异应另外提供数字。

**所需数据**　需要同一组维度、统一的归一化规则和每个方法的有效值。先记录原始单位、基准上下界与方向，避免把某个方法在当前样本中的最大值自动解释成满分。

**绘制步骤**

1. 选取语义相邻的轴序并对所有方法固定。若上下界为 L、U 且 U 大于 L，效益指标可用 `(v−L)/(U−L)`，代价指标可用 `(U−v)/(U−L)`。超界要标明并调整尺度。
2. k 条轴从同一中心出发，角度间隔为 360°/k。固定起始轴和旋转方向。每个归一值 q 在距中心 `q × R` 处落点，R 为外圈半径。
3. 各轴按同一规则画少数参照圈。在外围放短指标名，左右两侧分别向外对齐。按轴序连接同一方法，缺失维度断开并标注，不能补零形成假凹陷。
4. 用实线与虚线、不同点形区分方法。若使用填色，保持低透明度以免遮住另一条轮廓。重点短板旁可标原始值。

- **首页图**　先试两种方法和少数核心维度，优先保持图形接近正圆。若横向过扁或轴名交叠，改 13。
- **正文实验图**　提供归一化范围、原始结果与轴序。增加方法时改为若干同轴序雷达图，避免把多层色块叠加。
- **数值示例**　时延范围 10–50 ms，越小越好。20 ms 的归一值为 0.75，40 ms 为 0.25。若另一个指标是 80% 的成功率且取 0–100%，其落点为 0.80R。
- **核验与换图**　改变轴序会改变多边形面积。不能据此断言综合性能更高。若每个任务只有支持或不支持，使用能力矩阵。
- **英文检索词**　`radar chart` · `spider plot` · `normalized capability profile`
- **认图依据**　每根辐射轴是一项连续能力，点的半径表示数值。区别于按圈层表示方法、扇区打勾的能力环。

[返回本类](../../performance-chart-guidance.md#group-03) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
