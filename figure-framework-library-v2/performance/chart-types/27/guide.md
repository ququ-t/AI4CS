# 27 小提琴图 · Violin plot

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-27) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 5 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=5)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　COLING 2025 · PDF 第 6 页 · Figure 1 (top left)  
[首选原图](references/experiments/27_2025_Reflections_F1_full.png) · [同图局部](references/experiments/27_2025_Reflections_F1.png) · [绘制分析与来源](references/experiments/27_2025_Reflections_F1.md)  
看左上分面。虚线分开模型组，镜像轮廓的宽度表示局部密度，内部短线和粗段保留中位数与四分位范围。平滑尾端不等于实际评分极值。

**先核材料**　[展示数值分布](../../performance-chart-guidance.md#intent)。字段可用 group, observations, bandwidth。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-27"></a>

#### 27　小提琴图（Violin plot）

`violin`　建议版面 通用　方法资料 [R14](../../performance-chart-guidance.md#ref-14)、[R37](../../performance-chart-guidance.md#ref-37)

**性能重点与适用场景**　突出集中区、偏斜、多个峰或不同运行模式。适合样本量足以估计密度且变量近似连续的时延、残差、评分等。用于判断典型值是否掩盖了多个群体。

**所需数据**　需要逐观测数值、组别、单位、取值边界与样本数。记录核函数、带宽选择、密度归一方式和是否在对数域估计。

**绘制步骤**

1. 选定共享数轴和估计网格，按组计算核密度。在相同量纲下尽量用可比的平滑规则。试验合理的较宽、较窄带宽，检查多峰是否稳定。
2. 对非负时延或 0–1 分数处理边界。可用边界校正或合适的变量变换，裁去无效范围。单纯裁切外形不能消除边界估计偏差。
3. 沿数值轴逐点把密度换成距组中心的半宽，将两侧轮廓镜像并填色。明确各组等面积、等最大宽或按样本数缩放，三种宽度含义不同。
4. 中央叠加中位数点和四分位线，各组旁标 n。将组色和内部标记区分开。若使用对数数轴，注明密度对应原量还是对数量。

- **首页图**　只比较少数轮廓差异明确的组，去掉重复网格。中央白点和细线给出读数位置。
- **正文实验图**　在相同分面上补原始点、带宽设定和边界处理。疑似多峰时按负载或样本来源分组验证。
- **数值示例**　200 次请求分别在约 20 ms 与 85 ms 附近聚集。若合理带宽下均能看到两处宽峰，可标出两处位置，成因另查日志。
- **核验与换图**　轮廓宽度表达局部密度，不能直接读出请求总数。仅几个种子或可取值很少时改 25 或离散频数条。
- **英文检索词**　`violin plot` · `kernel density` · `runtime distribution`
- **认图依据**　同一条数值轴两侧有镜像平滑轮廓，最宽处表示密度高。

[返回本类](../../performance-chart-guidance.md#group-05) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
