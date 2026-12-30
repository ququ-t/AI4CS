# 19 开关矩阵与结果条 · Ablation matrix + bars

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-19) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 4 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=4)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　Nature Communications 2025 · PDF 第 10 页 · Figure 6A · 输入开关与测得的 ROC AUC  
[首选原图](references/experiments/19_2025_DataCombination_F6A.png) · [同图上下文](references/experiments/19_2025_DataCombination_F6A_full.png) · [绘制分析与来源](references/experiments/19_2025_DataCombination_F6A.md)  
下方开关矩阵每列是一种组件组合，与上方同列得分逐一对齐。只借鉴列对应，原图柱轴有截断，新稿应从零起柱或改用点位。

**先核材料**　[展示消融实验](../../performance-chart-guidance.md#intent)。字段可用 configuration, component_flags, score, evaluation_protocol。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.35–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-19"></a>

#### 19　开关矩阵与结果条（Ablation matrix + bars）

`ablation_matrix`　建议版面 通栏　方法资料 [R01](../../performance-chart-guidance.md#ref-01)、[R10](../../performance-chart-guidance.md#ref-10)

**性能重点与适用场景**　突出哪些组件同时启用、每个真实配置取得什么效果，以及哪些行可以构成只差一个组件的严格对照。适合非连续、非累积消融。

**所需数据**　需要每个配置的组件开关、其余超参数、评价协议和实测结果。允许只测部分组合，不能自动生成全部组合并补分。区分关闭、未测和不适用。

**绘制步骤**

1. 左边做组件矩阵，每列一个模块，每行一个实测配置。用实心点表示启用、空心点表示关闭，未知项用不同符号。列名较长时用简短代号并在外部说明。
2. 优先将只有一个开关不同且其余条件一致的行邻接。若是从完整系统中逐项移除，完整系统作为共同参照，其他行直接标明去掉什么。
3. 右侧与矩阵共用行中心。从零起画分数条，或在局部数轴上画点。一个指标一列，必要时增加一列相对完整系统的差值，避免把两种量混在同一段长度里。
4. 用细线或轻底色指明实际对照行。比较某组件时逐列检查除该项外是否相同。若要论证交互作用，需完整匹配的组合对照。

- **首页图**　保留核心开关列、代表性对照及完整配置。图形右端直接标分，减少重复配置名。
- **正文实验图**　列出全部实测组合、种子和资源变化。重要的单项效应可以用 29 补充不确定性。
- **数值示例**　A、A+B、A+C、A+B+C 得分为 48、67、71、82。在已有 A 时加入 B 增加 19 分，在已有 A+C 时加入 B 增加 11 分。两者的参照条件不能混用。
- **核验与换图**　逐行从开关重建配置，再核分数。若对照一次改变多个组件，只能报告组合差异。确有单一路径时才考虑 20。
- **英文检索词**　`ablation study` · `component on off matrix` · `module combination bars`
- **认图依据**　一侧开关点阵与另一侧实测条逐行对齐。上方仅表示集合计数的 UpSet 图只能借鉴布局。

[返回本类](../../performance-chart-guidance.md#group-04) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
