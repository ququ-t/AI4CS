# V04 加权网络图 · Weighted network

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#v04) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 9 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=9)

**选用分组**　[相对少用](../../performance-chart-guidance.md#usage-weights)。与相对常用组都有合格候选时，本组占 30%。

**正文实例**　Frontiers in Artificial Intelligence 2024 · PDF 第 6 页 · Figure 3  
[首选原图](references/experiments/2024_FrontAI_EHR_F3.png) · [绘制分析与来源](references/experiments/2024_FrontAI_EHR_F3.md)  
节点分角色，弯曲箭头给出发送方向，边宽和数字表达各方向消息总量。原图未说明节点按半径还是面积缩放，只借鉴已核实的边权。

**先核材料**　[展示资源流动](../../performance-chart-guidance.md#intent)。字段可用 source, target, weight, unit, window。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。节点较少时可紧凑排版。首页严格匹配 0，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.35–6.6 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="v04"></a>

### V04　加权网络图（Weighted network）

`weighted_network`　建议版面 节点较少时可紧凑排版　方法资料 [R45](../../performance-chart-guidance.md#ref-45)

**性能重点与适用场景**　突出系统中哪些节点或链路承担主要负载、瓶颈是否集中于特定连接，以及新的路由如何改变通信结构。适合存在回路、多对多或真实拓扑约束的网络。

**所需数据**　需要节点表、带方向的边、统一窗口和每条边的实测权重。拓扑位置、节点属性与边属性分别记录。仅有邻接关系时可展示结构，不能展示吞吐差异。

**绘制步骤**

1. 用物理位置、机架分组或固定的布局算法定位节点。比较两版时将共同节点锁在相同坐标，确保读者看到的变化来自权重或连接关系。
2. 分别汇总每一有向节点对的字节率、请求数或其他量。在可辨范围内用统一线宽比例表示权重，给两三个标尺。反向边用分离弧线，末端加箭头。
3. 节点大小默认一致。若又要表示节点负载，另设面积图例。边颜色可以表示拥塞或利用率，需要独立定义。测得零与未采集的链路要可区分。
4. 直接标关键边和单位。边太多时按有依据的阈值筛选并注明覆盖流量与省略边数，或改邻接矩阵。布局中的几何距离只有在有物理定义时才能解释为成本。

- **首页图**　保留核心路径及最繁忙的几条边，旁边写一个可复查的负载数字。若只有流程结构，把性能放到独立小图。
- **正文实验图**　同时报告完整拓扑、权重标尺、窗口与汇总方法。跨拓扑比较要固定可比身份，密集网络可用带数值的邻接热力图。
- **数值示例**　A→B 为 80 MB/s，A→C 为 20 MB/s，B→C 为 40 MB/s。线性宽度可取 2.4、0.6、1.2 pt。这里的 pt 是线宽，旁边文字仍须 5–8 pt。
- **核验与换图**　核对权重和箭头方向。通路某一跳的流量不能自动解释成端到端吞吐。若要追踪有依据的分流和汇合，选 45。
- **英文检索词**　`weighted network graph` · `communication topology` · `traffic volume`
- **认图依据**　节点代表实体，边的方向与粗细对应实际通信，允许回路与多对多。

[返回本类](../../performance-chart-guidance.md#more) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
