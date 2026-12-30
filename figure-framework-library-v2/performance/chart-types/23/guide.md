# 23 等高线图 · Contour plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-23) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 4 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=4)

**选用分组**　[相对常用](../../performance-chart-guidance.md#usage-weights)。与相对少用组都有合格候选时，本组占 70%。

**先核材料**　[展示空间分布或双变量响应](../../performance-chart-guidance.md#intent)。字段可用 continuous_x, continuous_y, response, sampling_support。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 2。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 5.6–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-23"></a>

#### 23　等高线图（Contour plot）

`contour`　建议版面 通用　方法资料 [R12](../../performance-chart-guidance.md#ref-12)

**性能重点与适用场景**　突出二维连续参数空间中，达到同样效果的组合、响应变化快的区域和受约束的可行域。适合阈值边界或两个连续参数间的替代关系。

**所需数据**　需要足够稠密的规则网格、可说明插值方法的散点，或有依据的连续响应函数。先说明被画的是实测采样上的插值、代理模型预测，还是解析函数。

**绘制步骤**

1. 两个轴分别放连续参数，保留真实距离、单位和坐标变换。准备同一参数对的响应值。范围外、约束不可行区及大面积缺测处应遮罩。
2. 选择对读者有意义的等值层级，例如每 5 分一层，另加业务门槛。规则网格沿相邻边的响应变化求交点并连接，散点可用已说明的三角插值。
3. 用细线表示等值边界，或使用有序浅色填充相邻等值带。在线条稀疏处直接标级别，可附同单位色条。不同图之间共用层级才可直接比较疏密。
4. 叠加采样位置和最佳实际观测点。估计的最优点需使用另一种符号并写明来源。稀疏区避免画出没有数据支持的封闭峰谷。

- **首页图**　保留少量有意义的层级与阈值边界。需要真实格值或横纵参数为类别时用 22。
- **正文实验图**　提供采样密度、插值方法、掩膜规则与估计误差。确需立体观察且遮挡可控时可试[三维曲面](../../performance-chart-guidance.md#v02)。
- **数值示例**　在固定 β 下，α = 0.2、0.4 两处测到 70、80 分。线性插值得到 75 分的交点约为 α = 0.3。该点不能标成新增测量。
- **核验与换图**　核对等值线相交、越过缺口和超出采样支持范围的情况。同一单值响应面的不同层级不应相交。
- **英文检索词**　`contour plot` · `response surface` · `iso-accuracy line`
- **认图依据**　等值线连接相同响应水平，轴是连续参数。

[返回本类](../../performance-chart-guidance.md#group-04) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
