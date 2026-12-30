# 45 桑基图 · Sankey diagram

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#perf-45) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 8 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=8)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　EMNLP 2025 · PDF 第 9 页 · Figure 3  
[首选原图](references/experiments/2025_EMNLP_CrossLingual_F3.png) · [绘制分析与来源](references/experiments/2025_EMNLP_CrossLingual_F3.md)  
从左侧来源读到右侧目标，带宽表示本次分配量，颜色区分类别。图中每个目标只展示前四个来源，不能按全量守恒反推遗漏流量。

**先核材料**　[展示资源流动](../../performance-chart-guidance.md#intent)。字段可用 source, target, amount, unit, observation_window。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通栏。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.25–6.35 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="perf-45"></a>

#### 45　桑基图（Sankey diagram）

`sankey`　建议版面 通栏　方法资料 [R26](../../performance-chart-guidance.md#ref-26)

**性能重点与适用场景**　突出请求、字节、能量等可计量的流从哪里来、经过哪些阶段、在哪个分支分流或汇聚，以及主要损失去向。适合有实测边流量的路由和分配实验。

**所需数据**　每条记录包含来源、去向、阶段、流量、单位和窗口。明确是唯一请求、传输次数、复制份数还是压缩前后的字节，说明新增、终止和重试。

**绘制步骤**

1. 把处理阶段按顺序排成列，同阶段的同名节点合并。先汇总每条有向边的权重，对每个中间节点核对流入、流出及已知增减量。
2. 选定整图共享的“每单位对应多少高度”。按边权形成带宽，节点按该侧边带的总宽排布。对有差额的节点显式画出丢弃、生成或其他边。
3. 按主要路径和相邻节点位置调整上下顺序，减少相交。逐条累计节点两侧的起止高度，用上下两条平滑边界连成带，确保两端厚度一致。
4. 节点标名称和总量，核心边标实测值。若发生复制或单位变化，标出增量来源或拆成不同量纲的面板。颜色可按来源或去向固定一种规则。

- **首页图**　两三列已足以展示关键分流。低频边合并时保留总量和终止去向。只有纯连接关系时参考[加权网络图](../../performance-chart-guidance.md#v04)。
- **正文实验图**　展开来源与去向交叉计数、窗口、回路和损失归属，另列最终成本或成功率。需要解释顺序和耗时再加 46。
- **数值示例**　A 有 82 个请求，60 命中、22 未命中。B 的 18 个都未命中。终点为命中 60、未命中 40，三条带宽依次按 60、22、18 分配。
- **核验与换图**　只有两边节点总量无法确定每条边。缺少转移记录时画两组独立的 43，不按想象分配路径。未量化的箭头不能声明流量大小。
- **英文检索词**　`Sankey diagram` · `request routing` · `flow volume`
- **认图依据**　带子从来源分支并在去向合并，带宽有统一的数量尺度。

[返回本类](../../performance-chart-guidance.md#group-08) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
