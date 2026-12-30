# 47 火焰图 · CPU flame graph

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-47) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 8 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=8)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　OSDI 2024 · PDF 第 5 页 · Figure 2  
[首选原图](references/experiments/2024_OSDI_HongMeng_F2.png) · [绘制分析与来源](references/experiments/2024_OSDI_HongMeng_F2.md)  
由下向上追踪调用深度，框宽对应累计 CPU 权重。局部框和引线标出热点，横向位置不表示程序执行时间。

**先核材料**　[展示计算过程及并行关系](../../performance-chart-guidance.md#intent)。字段可用 stack_path, sample_count, event_type。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.0–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-47"></a>

#### 47　火焰图（CPU flame graph）

`flame`　建议版面 通栏　方法资料 [R28](../../performance-chart-guidance.md#ref-28)

**性能重点与适用场景**　突出采样时 CPU 主要花在哪些调用路径、某个函数的工作来自哪些上层调用。适合有可加权调用栈的热点分析，可辅助解释系统优化方向。

**所需数据**　需要每个栈从调用者到被调用者的完整路径及采样数或权重，记录采样频率、线程范围和采样事件。CPU 样本、分配字节和阻塞时间要分开解释。

**绘制步骤**

1. 合并相同的栈路径并累加权重，以共享前缀构建调用树。每个节点的包含权重为所有经过该节点的栈权重之和，记录在该节点终止的自身权重。
2. 根部在下，逐层向上排列调用深度。根宽代表总权重。每个矩形的宽度按包含权重分配，子节点放在对应父块的水平范围内。
3. 同一父节点下按稳定规则排列兄弟节点。子块没有覆盖的父块宽度对应其自身权重。不同调用路径中的同名函数保留不同块，不随意合并。
4. 宽块标函数名和占比，窄块用可查缩写或外置索引。说明横向宽度的单位和抽样范围。颜色用于模块或突出路径时写明规则，避免暗示深色一定更耗时。

- **首页图**　只保留有标记的关键子树和热点占比，写明占全栈还是子树。完整栈过密时首页可改 02 排列独占开销。
- **正文实验图**　保留更完整层级、线程或进程分组，并注明采样开销与符号解析情况。两版比较时一并报告总 CPU 成本或耗时。
- **数值示例**　100 次样本中 68 次经过 serve，其中 46 次进入 decode，22 次进入 copy。serve 宽占全图 68%，decode 宽占全图 46%，占父块约 67.6%。
- **核验与换图**　同一路径的父子块包含重叠样本，不能跨层相加。横向相邻不表示时间先后。要回答何时执行改 46。
- **英文检索词**　`CPU flame graph` · `sampled stacks` · `inclusive samples`
- **认图依据**　层叠矩形体现调用深度，宽度对应累计样本权重，横向没有连续时间刻度。

[返回本类](../../performance-chart-guidance.md#group-08) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
