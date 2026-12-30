# V03 饼图／环图 · Pie or donut chart

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#v03) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 9 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=9)

**选用分组**　[按需使用](../../performance-chart-guidance.md#usage-weights)。单独按数据与版面需要使用，不参与 7∶3 分配。

**先核材料**　[展示组成比例](../../performance-chart-guidance.md#intent)。字段可用 part, value, total, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(a)](../../../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。少量分项。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.35–7.3 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="v03"></a>

### V03　饼图／环图（Pie or donut chart）

`pie_donut`　建议版面 少量分项　方法资料 [R02](../../performance-chart-guidance.md#ref-02)、[R43](../../performance-chart-guidance.md#ref-43)

**性能重点与适用场景**　突出单个总量中少数部分的大致份额，例如一次推理能耗的主要来源。适合一眼识别谁占多数。若读者需要比较多个方案或辨认 1–2 pp 差别，优先用条形。

**所需数据**　需要属于同一整体的非负、互斥、穷尽的分项及正总量。总量可以是能耗、字节、互斥活动时间或请求数。保留其单位和计数范围。

**绘制步骤**

1. 对分项求和核对总量，各项占比 pᵢ＝vᵢ/Σv。若有未归因份额，单列其他。多选标签占比总和超过 100% 时不能直接用饼图。
2. 选择固定起始方向和顺逆时针次序。每个扇区转角为 360°×pᵢ，按累计占比确定起止边界。外半径一致，环图再扣除同心等半径的内圆。
3. 按自然顺序或份额排序，只强调核心部分。用直接标签写名称和占比，环图中心可写总量与单位。窄扇区用短引线外标，避免透视、爆炸或半径变化。
4. 检查全部扇区围合一周。按未舍入值绘制，显示百分比有舍入误差时在图注说明。颜色承担类别身份，份额还有角度与数字可读。

- **首页图**　一个小环配一项主占比和总量即可。标签放不下时改为单行 100% 堆叠条。
- **正文实验图**　补分项的实际数量和归因口径。多配置比较时画 43，避免逐个圆周比角度。
- **数值示例**　一次运行用 100 J，计算 60 J、内存 25 J、通信 15 J。依次分配 216°、90°、54°，在环心标 100 J。
- **核验与换图**　每个扇区都能追回同一总量。若计算和通信时间有重叠且要解释墙钟时长，转 46。
- **英文检索词**　`pie chart` · `donut chart` · `energy breakdown` · `resource share`
- **认图依据**　一个圆周按同一总量的份额分成扇区，中心可留白标注总量。

[返回本类](../../performance-chart-guidance.md#more) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
