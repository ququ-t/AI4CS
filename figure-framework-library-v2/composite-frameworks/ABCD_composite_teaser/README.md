# ABCD 复合 teaser 模板库

**Performance 选图**　(d) 按条件和主干组织实测结果，(a) 只按需调用定量诊断。(b) 解释机制，(c) 的支持关系独立核实，不把离散支持符号当成雷达指标。

先查[分区与图型](../../performance/index.md)，按[六步选图](../../performance/performance-chart-guidance.md#choose)核对主张和实测条件。材料足够时比较至少三种不同编码或组合，核对原文步骤、SVG 和真实实例。[首选正文图](../../performance/examples.md)可直接作为依据。常用、少用两组都适配时按[7∶3 选组](../../performance/performance-chart-guidance.md#usage-weights)，组内取最合适者。仅一组适配就直接选择。固定原区宽、高和面积，优先排入 4–5 组真实可比条件。不得把候选数当作实验组数。沿用全图单套色卡，所有可见文字按[成稿 5–8 pt](../../performance/performance-chart-guidance.md#physical)复核。

[本地画廊](index.html) · [如何组织四个板块](guide.md) · [历史整图与来源索引](references/index.md) · [生成源码](frameworks/source/README.md) · [素材清单与校验](manifest.json)

**从这里开始**　先看 [可填充 PPTX](frameworks/ABCD_02_fillable.pptx) 或 [空白 PPTX](frameworks/ABCD_01_layout.pptx)。复制到本次论文工作区再填充。两份均为单页整图，比例 1.75∶1。独立组件用于替换或局部迭代，最终保留一张整图的原生对象。

![可填充整体框架](frameworks/ABCD_02_fillable.png)

## 先选图内要讲的内容

将四区标题放在同一层级，元素名称贴在对应对象上。**说明性文字（Explanatory Text）**要随所选组件变化。双例标预期与实况，核心流程写动作与用途，同心环解释每个状态如何判定，结果图交代比较条件与参照。**核心结论（Takeaway）**写在可指认的差异旁，用较重短句说明读者能得出的判断。图例已有的解释不再抄到各格。详见[整图文字分工](guide.md#panel-text)。

**纯图盲读验收**　把填好的图缩到论文实际宽度，隐藏图注、正文和设计说明。读者应能指出是哪种限制促成了哪项设计，哪项能力可据此判断，哪些条件下有实测支持。若换用四圈或气泡版，重查符号和尺寸读法能否在图内找到。

## 可复用文件

| 模板 | 适用范围 | 文件 |
|---|---|---|
| [整体空白布局](frameworks/README.md) | 先分配面积，再设计内容。四个可删的浅色区域只表示预留范围。 | [PPTX](frameworks/ABCD_01_layout.pptx) · [SVG](frameworks/ABCD_01_layout.svg) · [PNG](frameworks/ABCD_01_layout.png) |
| [可填充整图](frameworks/README.md) | 双问题、核心机制、三圈能力比较和通栏双图位，所有文字和标记均可替换。 | [PPTX](frameworks/ABCD_02_fillable.pptx) · [SVG](frameworks/ABCD_02_fillable.svg) · [PNG](frameworks/ABCD_02_fillable.png) |
| [(a) 两个瓶颈实例](panels/a_bottlenecks/frameworks/README.md) | 共用输入、处理和结果的阅读顺序，两处着色标记不同的失效位置。 | [PPTX](panels/a_bottlenecks/frameworks/A_01_two_cases.pptx) · [SVG](panels/a_bottlenecks/frameworks/A_01_two_cases.svg) · [PNG](panels/a_bottlenecks/frameworks/A_01_two_cases.png) |
| [(b) 核心机制与可选反馈](panels/b_core_method/frameworks/README.md) | 横向的输入、机制与输出，核心内部留有两步操作位，反馈可整组删除。 | [PPTX](panels/b_core_method/frameworks/B_01_core_flow.pptx) · [SVG](panels/b_core_method/frameworks/B_01_core_flow.svg) · [PNG](panels/b_core_method/frameworks/B_01_core_flow.png) |
| [(c) 三圈三维](panels/c_capability_comparison/frameworks/README.md) | 外圈向内三种配置，共用三个等角扇区，九个状态待填。 | [PPTX](panels/c_capability_comparison/frameworks/C_01_rings_3x3.pptx) · [SVG](panels/c_capability_comparison/frameworks/C_01_rings_3x3.svg) · [PNG](panels/c_capability_comparison/frameworks/C_01_rings_3x3.png) |
| [(c) 四圈四维](panels/c_capability_comparison/frameworks/README.md) | 四种配置、四项能力和十六个独立状态位，底部使用局部图例。 | [PPTX](panels/c_capability_comparison/frameworks/C_02_rings_4x4.pptx) · [SVG](panels/c_capability_comparison/frameworks/C_02_rings_4x4.svg) · [PNG](panels/c_capability_comparison/frameworks/C_02_rings_4x4.png) |
| [(d) 并排实验图](panels/d_experimental_evidence/frameworks/README.md) | 两组条件共享方法图例，可填入点图、柱图或有来源的区间。 | [PPTX](panels/d_experimental_evidence/frameworks/D_01_paired_plots.pptx) · [SVG](panels/d_experimental_evidence/frameworks/D_01_paired_plots.svg) · [PNG](panels/d_experimental_evidence/frameworks/D_01_paired_plots.png) |
| [(d) 双排气泡图](panels/d_experimental_evidence/frameworks/README.md) | 两个设置共用尺度、方法色与半径规则。数据区域留空，图例圆只标位置。 | [PPTX](panels/d_experimental_evidence/frameworks/D_02_bubble_rows.pptx) · [SVG](panels/d_experimental_evidence/frameworks/D_02_bubble_rows.svg) · [PNG](panels/d_experimental_evidence/frameworks/D_02_bubble_rows.png) |

## 素材清单与使用边界

- **历史原图**共 3 张完整 PNG 和 26 张局部 PNG。完整图使用同版原件，局部包含 23 张同源裁图及 3 张独立导出。具体用途和版本见各自的 `references/index.md`。
- **历史可编辑源**按引用计有 24 项对应 PPTX、5 项对应 SVG。按路径与文件指纹去重后，共有 8 份 PPTX 和 4 份 SVG。多张局部图可共用同一个整图源。五份 `records.json` 中的 `source_png`、`editable_source` 和脚本路径相对 AI4CS 项目根目录。历史编辑源、脚本及审计文件保留在原项目中，未随本库发布。现有 8 套可编辑模板可直接使用。
- **新建框架**为 2 张整图、6 个独立组件。每份都提供原生 PPTX、分组 SVG 和来自该 PPTX 的 PNG。没有旧论文数值、预定胜负或粘贴的整区截图。编辑前无需安装生成工具。
- **额外推导**包括横向输入与可选反馈、四圈版局部色键、两幅并排空轴。用法和历史差异见[整图指南](guide.md)。[数据映射工具](panels/d_experimental_evidence/frameworks/plot_geometry.mjs)按新论文数值计算标记，模板本身不绑定工作表。

| 分区 | 指南 | 组件 | 历史参考 |
|---|---|---|---|
| (a) | [内部组织与检查](panels/a_bottlenecks/guide.md) | [1 份模板](panels/a_bottlenecks/frameworks/README.md) | [5 张参考](panels/a_bottlenecks/references/index.md) |
| (b) | [内部组织与检查](panels/b_core_method/guide.md) | [1 份模板](panels/b_core_method/frameworks/README.md) | [6 张参考](panels/b_core_method/references/index.md) |
| (c) | [内部组织与检查](panels/c_capability_comparison/guide.md) | [2 份模板](panels/c_capability_comparison/frameworks/README.md) | [7 张参考](panels/c_capability_comparison/references/index.md) |
| (d) | [内部组织与检查](panels/d_experimental_evidence/guide.md) | [2 份模板](panels/d_experimental_evidence/frameworks/README.md) | [8 张参考](panels/d_experimental_evidence/references/index.md) |

## 复用前检查

在 PowerPoint 选择窗格展开 `panel_a` 至 `panel_d`，整图分隔线在 `panel_layout`。SVG 中对应的组与叶对象用同名 ID。中点仅占状态位置，方括号标注需替换。先核实目标稿件，再填写符号、数据和结论。连接线与箭尖可分开编辑，移动节点后需人工校准。改变 PPTX 后不会自动同步 SVG，两份请按同一版本重新生成。

[返回复合框架索引](../README.md) · [四类主框架](../../framework-guide.md) · [十四分区](../../subfigure-frameworks/README.md)
