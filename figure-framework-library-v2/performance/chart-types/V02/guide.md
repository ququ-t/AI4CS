# V02 三维曲面图 · 3D response surface

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#v02) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 9 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=9)

**选用分组**　[按需使用](../../performance-chart-guidance.md#usage-weights)。单独按数据与版面需要使用，不参与 7∶3 分配。

**先核材料**　[展示空间分布或双变量响应](../../performance-chart-guidance.md#intent)。字段可用 parameter_x, parameter_y, response, is_measured。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。宽幅优先。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 5.8–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="v02"></a>

### V02　三维曲面图（3D response surface）

`response_surface`　建议版面 宽幅优先　方法资料 [R12](../../performance-chart-guidance.md#ref-12)、[R44](../../performance-chart-guidance.md#ref-44)

**性能重点与适用场景**　突出两个连续参数联合影响下的峰、谷、平台、鞍点和明显交互。只在高度本身有助理解且视角不会掩盖关键区域时考虑，精确查值宜配平面图。

**所需数据**　需要足够密集的二参数测量网格或有明确依据的模型曲面、响应单位、采样位置、有效域及缺失掩膜。保留实测与插值的区别。

**绘制步骤**

1. 水平两个轴放参数 x、y，竖轴放响应 z。固定三轴范围、刻度与单位。规则网格按相邻格连面，不规则数据可在有效域内建三角网。
2. 先画实测顶点，再连相邻面片。对缺测、禁用组合和采样域外区域留空。若画拟合面，叠加独立实测点并注明模型或插值方法。
3. 采用能区分近端与远端的视角，尽量用正交投影。若面片着色也表示 z，统一色条并抑制光照明暗造成的假差异。可在底面投影等高线。
4. 标出实测极值与关键平台，调整视角检查是否遮挡谷底。多方法使用相同视角与尺度，优先并列面板，避免不透明曲面互相覆盖。

- **首页图**　首页空间允许时只展示一个表面，保留最高已测点。轴向或遮挡不清时优先 22 或 23。
- **正文实验图**　同时给俯视图、响应范围、采样位置和拟合方法。区分“拟合峰值”与“最优实测配置”。
- **数值示例**　在 9×9 网格测得准确率范围 62–90%。把达到 90% 的实测顶点圈出，在底面画 80% 和 85% 等高线，说明高值区有多宽。
- **核验与换图**　从俯视图抽查实测顶点和缺失边界。只有 3×3 离散开关组合时用 22 或 19，不能补成光滑连续曲面。
- **英文检索词**　`3D response surface` · `parameter landscape` · `accuracy surface`
- **认图依据**　两个参数定义水平位置，高度表达第三个连续响应，局部面片连接有依据的邻点。

[返回本类](../../performance-chart-guidance.md#more) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
