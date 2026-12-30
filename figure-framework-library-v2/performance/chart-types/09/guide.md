# 09 气泡矩阵 · Bubble matrix

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-09) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 2 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=2)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　Nature Communications 2023 · PDF 第 3 页 · Fig. 2b  
[首选原图](references/experiments/Atlas-p3-detail.png) · [同图上下文](references/experiments/Atlas-p3.png) · [绘制分析与来源](references/experiments/Atlas-p3.md)  
看右上 b。方法行和指标列决定圆心，圆大小表示缩放得分，颜色表示排名，两份图例分开。原图的零分仍有最小点径，新稿按面积正比规则重算。

**先核材料**　[展示多方法、多数据集结果](../../performance-chart-guidance.md#intent)。字段可用 row_category, column_category, magnitude, unit。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-09"></a>

#### 09　气泡矩阵（Bubble matrix）

`bubble_matrix`　建议版面 通栏　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R05](../../performance-chart-guidance.md#ref-05)

**性能重点与适用场景**　突出方法和任务组合中哪些数值大、哪些数值小，或同时表达一个非负规模量和一个辅助变量。适合展示加速倍数、吞吐量、缓存命中数等存在自然零点的数据。

**所需数据**　横纵两维均为类别，每格有一个非负面积变量。若颜色再编码第二量，两个量必须来自同一个配置。没有独立第二量时颜色只区分方法或高亮本文。

**绘制步骤**

1. 定位每格中心，给上下左右留等量空间。先算最小行距和列距，最大圆直径可从较小间距的约 75% 起试，保留图例和行列标签。
2. 设面积值为 v，最大值为 M，最大半径为 R。M 大于零时画 `r = R × √(v/M)`。零值可用“0”标记，缺测写 NA。若全为零，改用数值矩阵。
3. 画两到三个有代表性的大小参照圆，图例和数据圆共用同一面积公式。对加速倍数明确显示 1×。若要编码正负差，以绝对值映射面积，同时显式编码方向，或直接改 08。
4. 需要额外量时可让面积表示平均接受长度、颜色表示加速倍数，颜色应有独立单位与图例。圆内空间不足时将数值移出或只标关键格。

- **首页图**　先试单面积通道。颜色已用作方法身份时不要再让同一颜色编码速度。若主要任务是精读相近值，选 07。
- **正文实验图**　可按 backbone 复制一张矩阵。跨面板进行面积比较时固定大小函数、最大参照值和同一物理尺寸。
- **数值示例**　令最大值 4× 的半径为 6 pt，则 1×、2×、4× 的半径分别为 3、约 4.24、6 pt。面积比是 1∶2∶4。
- **核验与换图**　核对 4× 圆的直径是否为 1× 的两倍，并检查最密行没有遮挡。若横纵轴都是连续变量，转 17。
- **英文检索词**　`bubble matrix` · `table bubble plot` · `punch card plot`
- **认图依据**　圆心严格落在类别网格交点，大小承载第三个变量。

[返回本类](../../performance-chart-guidance.md#group-02) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
