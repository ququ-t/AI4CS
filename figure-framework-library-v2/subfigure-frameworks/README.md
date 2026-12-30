# 主框架分区作图指南与参考库

**Performance 选图**　A4 验证系统，B3 比较路线，C1 定量诊断与 C3 验证对齐，D2–D4 分应用取证。复合 (a) 可借局部诊断，(d) 展开实测比较。共享的 48 种主图与 4 种补充画法按 14 种目的检索，独立于原有分区和方案计数。

先查[分区与图型](../performance/index.md)，按[六步选图](../performance/performance-chart-guidance.md#choose)核对主张和实测条件。材料足够时比较至少三种不同编码或组合，核对原文步骤、SVG 和真实实例。[首选正文图](../performance/examples.md)可直接作为依据。常用、少用两组都适配时按[7∶3 选组](../performance/performance-chart-guidance.md#usage-weights)，组内取最合适者。仅一组适配就直接选择。固定原区宽、高和面积，优先排入 4–5 组真实可比条件。不得把候选数当作实验组数。沿用全图单套色卡，所有可见文字按[成稿 5–8 pt](../performance/performance-chart-guidance.md#physical)复核。

独立入口　[ABCD 复合 teaser](../composite-frameworks/ABCD_composite_teaser/README.md) · [本地画廊](../composite-frameworks/ABCD_composite_teaser/index.html) · [组装指南](../composite-frameworks/ABCD_composite_teaser/guide.md)。上方三栏、下方通栏的单页可编辑框架。小写 (a)–(d) 对应画面位置，原有四类与十四分区的分类和计数保持不变。

**详细绘制方案入口**　[详细绘制方案库](frameworks-index.md) 提供十四分区的 47 份方案说明及 14 份选择表。先选叙事和分区，再按目标论文材料决定具体画法。

**分区配色**　先读[整图色卡规则](../framework-guide.md#color-card)。即使分区单独绘制，也须先从 X01–X10 中为整图选一套，后续各区沿用。

本目录把[整图指南](../framework-guide.md)中的四个主版本细化为十四个分区的内部表达选择，当前占位依据是[teaser-frameworks-refined.pptx](../blank-frameworks/teaser-frameworks-refined.pptx)。分区指南说明可选表达；`references/` 保存原始参考图及其索引；`frameworks/` 预留可复用子框架。

2026-12-09 首批参考收集已完成：十四个分区各有 3–5 条有效参考，共 **52 条分区引用、52 张 PNG、52 份裁切 PDF**。没有绘制子框架，没有改写十四份 guide、整图框架或原始 teaser。图内原始文字、数据、箭头和编码继续保留；它们是来源内容，不能作为目标论文的内容使用。

## 先分配图内文字

每个分区先定一条**核心结论（Takeaway）**，再找出支撑它的图元，设计读者看图时需要的**说明性文字（Explanatory Text）**。标题在上沿点题，元素标签贴对象，操作说明贴改变关系的箭头或比较位置，结论在证据旁加重。结论可以由标题兼任。避免给每个框另添一行小字。

- **A** 用同一对象名从请求追到产物，解释系统如何协作，再用配置名把产物接到实测结果。
- **B** 在同一功能位置成对标出参照做法及限制、本文动作及直接好处。效果有多大由 B3 说清。
- **C** 在异常处说清哪里偏离预期、为什么重要，在对应位置写干预，在原条件下报告复测发现。
- **D** 共享操作只解释一次，各应用写各自的调用条件、输出含义和证据边界。

**纯图盲读验收**　只看论文宽度的导出图，遮住图注和正文。先单看分区，指出哪处图形支持本区判断。再合读相邻区，沿同一个对象或配置复述从问题到实测发现的关系。若必须翻正文才能理解，就改写对应说明。删掉重复解释和无用小字，Method 不放公式或重复的实验结果。详见[文字与图元的对应](frameworks-index.md#in-figure-text)。

## 十四个分区与实际覆盖

表中“完整 / 局部”是参考的使用范围：完整表示支持该分区某一种已注明的完整表达组织；局部仅支持内部要素，不等于覆盖完整分区。“已有 / 新区域”按分区引用计，后者包括已有论文的正文新图与新引入论文，不意味着全部是新论文。候选图式未出现在本表中不表示 guide 被删改。

| 分区 | 指南与已保存素材 | 有效数 | 完整 / 局部 | 已有 teaser / 新区域 | 当前覆盖的表达方式 |
|---|---|---:|---:|---:|---|
| A1 输入与任务边界 | [guide.md](A_system_overview/A1_input_and_task/guide.md) · [参考索引](A_system_overview/A1_input_and_task/references/index.md) | 4 | 3 / 1 | 2 / 2 | 请求—输入—输出对应、多输入束、结构化任务与条件片段 |
| A2 核心系统与依赖 | [guide.md](A_system_overview/A2_core_system/guide.md) · [参考索引](A_system_overview/A2_core_system/references/index.md) | 4 | 4 / 0 | 4 / 0 | 串行功能链、分支交互、外部监督依赖、资源互联边界 |
| A3 输出与实际表现 | [guide.md](A_system_overview/A3_outputs/guide.md) · [参考索引](A_system_overview/A3_outputs/references/index.md) | 5 | 5 / 0 | 2 / 3 | 输入输出对应、互补输出、动态状态序列、结构化返回内容 |
| A4 整体能力与代价证据 | [guide.md](A_system_overview/A4_evidence/guide.md) · [参考索引](A_system_overview/A4_evidence/references/index.md) | 3 | 3 / 0 | 1 / 2 | 离散规模柱图、有序预算多系列曲线、质量—时间权衡 |
| B1 参照路线及共同条件 | [guide.md](B_method_comparison/B1_reference_method/guide.md) · [参考索引](B_method_comparison/B1_reference_method/references/index.md) | 3 | 3 / 0 | 3 / 0 | 共同职责与约束、输入—处理—输出链、分支汇合 |
| B2 本文路线及改动解释 | [guide.md](B_method_comparison/B2_proposed_method/guide.md) · [参考索引](B_method_comparison/B2_proposed_method/references/index.md) | 3 | 3 / 0 | 3 / 0 | 与B1对应的接口变化、处理路线改动、分支共享/重排 |
| B3 统一比较证据 | [guide.md](B_method_comparison/B3_comparative_evidence/guide.md) · [参考索引](B_method_comparison/B3_comparative_evidence/references/index.md) | 4 | 1 / 3 | 1 / 3 | 条件内并列柱、有序条件曲线、逐层配对点、配对原值及差值 |
| C1 问题情境与诊断 | [guide.md](C_problem_solution/C1_problem_diagnosis/guide.md) · [参考索引](C_problem_solution/C1_problem_diagnosis/references/index.md) | 3 | 2 / 1 | 1 / 2 | 逐层成对诊断、层×头热图、张量分布直方图与离群诊断 |
| C2 洞察与针对性改造 | [guide.md](C_problem_solution/C2_targeted_design/guide.md) · [参考索引](C_problem_solution/C2_targeted_design/references/index.md) | 3 | 2 / 1 | 3 / 0 | 局部结构前后对照、共同路径定点改动、问题—动作对应 |
| C3 改善状态与验证边界 | [guide.md](C_problem_solution/C3_improvement_evidence/guide.md) · [参考索引](C_problem_solution/C3_improvement_evidence/references/index.md) | 4 | 1 / 3 | 1 / 3 | 同对象案例邻接量化、问题条件曲线、前后配对点与差值 |
| D1 共享基础与共同条件 | [guide.md](D_capability_expansion/D1_shared_method/guide.md) · [参考索引](D_capability_expansion/D1_shared_method/references/index.md) | 4 | 2 / 2 | 2 / 2 | 共享接口与多出口、共同服务、完整机制、形成与运行分层 |
| D2 应用单元一 | [guide.md](D_capability_expansion/D2_application_1/guide.md) · [参考索引](D_capability_expansion/D2_application_1/references/index.md) | 4 | 1 / 3 | 4 / 0 | 请求/条件与返回实例；输入—方法作用—输出—局部柱图完整单元 |
| D3 应用单元二 | [guide.md](D_capability_expansion/D3_application_2/guide.md) · [参考索引](D_capability_expansion/D3_application_2/references/index.md) | 4 | 1 / 3 | 4 / 0 | 独立应用的情境问答与输出；与D2共用的完整应用组织 |
| D4 第三应用单元 | [guide.md](D_capability_expansion/D4_application_3/guide.md) · [参考索引](D_capability_expansion/D4_application_3/references/index.md) | 4 | 1 / 3 | 3 / 1 | 完整应用及局部证据、交互纠正过程、动态输出、局部表示对应 |

每个参考索引记录具体文件、适用方案、使用范围、原图语义、可借鉴组织、编码与限制，以及论文标题、会议年份、官方归属依据、PDF 链接、本地来源、PDF 页码、图号/子图和裁切范围。机器可读记录位于各 `references/records.json`；[总目录 reference-catalog.json](reference-catalog.json) 汇总全部记录及复用分组。路径以 `figure-framework-library-v2/` 为基准，源 PDF 缓存仍保留在记录所指位置，未混入原始 teaser 目录。

## 去重与来源口径

- **52 条有效引用**是分区中的用途记录，不是 52 张互不相同的素材。跨分区的同一区域使用相同 `region_key`；PNG 与裁切 PDF 只算一份，区内没有重复区域。
- 跨区去重后是 **33 个不同裁切区域**。BitDGDM Figure 2 的完整图与右侧局部、REPA-E Figure 2 的完整组合与柱图局部，各合并为一组，因此保守计为 **31 组独立参考**，来自 **22 篇论文的 25 幅原图**。上下文版本不增加独立参考数，合并明细见总目录 `families` 与 `family_aliases`。
- 52 条中，**34 条**裁自已有 teaser；**4 条**来自已入库论文的新正文图（LamRA Figure 2、UniDD Figure 3、REPA-E Figure 2 及其局部）；**14 条**来自分区库新引入的 6 篇论文：VGGT、PhysGaussian、Spider 2.0、HeadKV、DART、BitDGDM。后两组共 18 条新区域引用；同图复用仍只计一次独立素材。
- 独立参考按同一口径分别为 **21 组已有 teaser、3 组已有论文正文图、7 组新论文区域**。新引入是相对当前素材库而言，不表示所有文件都是首次网络下载；有合格的本地缓存时已复用。
- 已核实过的官方会议与主会归属记录予以复用；新引入论文记录了官方 proceedings、CVF、ACL Anthology 或 PMLR 依据。没有把缓存日期或 arXiv 年份当作会议年份。实际图像、图注及必要正文用于确认此次采用区域的语义，不据此宣称整篇论文和被排除区域均重新核实。

## 后续使用方式

1. 读目标 paper draft、绘图要求及真实数据，先按整图指南确定主版本与主张，记录各分区内容、机制关系、实例和数据出处。
2. 打开对应 `guide.md` 选择表达，再读 `references/index.md` 中的原图语义与使用限制，实际打开图片。优先看覆盖范围，不能把“局部要素”提升为完整分区依据。候选方案不要求全部使用。
3. B1/B2 先统一功能层级、输入输出角色与比较条件；配套参考保留两条路线的上下文。C1/C2/C3 固定同一问题、对象与条件。D1 明确共享程度，D2–D4 各自组织应用与局部证据；D4 仍是第三个独立应用，不是全图统一实验区。
4. 后续制作目标图时另建可编辑产物，以真实数据重建图形几何。原始参考文件不得清空、重绘或替换数字；框架与目标图可以在对应阶段创建，本次参考收集不构成禁止后续绘制的限制。
5. 当前空白整图只含主要分区框；未来填入分区的模块、坐标轴、图表与案例不自动成为新的主要框。相邻关系也不自动表示执行箭头。缺失关键数据时缩小主张或标明待完成，不以原图数据补齐。

## 三种“点图”不可混称

- **类别—数值点图：** 一个轴给类别，另一个轴给连续测量；点的位置承载测量，点通常代表某条件下的方法统计量。详见 B3 及 D2/D3。
- **矩阵点图：** 行列均为分类，一个位置代表条件组合；颜色或经过定义的面积表达数值。详见 B3 及 D2/D3。它不是两个连续变量的散点图。
- **单位点阵：** 一个等大小点代表固定数量的试验、对象或事件；排布仅用于计数，颜色区分结果类别。详见 D4。没有真实计数时不选此图。

其他映射也由各分区具体定义：气泡面积与半径不能混用；折线横轴须有真实顺序；柱长须有可解释基线；雷达半径须有明确方向和转换；误差线须注明统计含义；缺失不等于零。不同量纲不直接比较，整体结果不自动证明组件因果作用。各 guide.md 保留本区具体字段与组织方式，不以本段代替说明。

## 已完成检查及限制

各参考已从完整 PDF 页面或可靠本地矢量裁切 PDF 提取，PNG 按 400 dpi 渲染，另存裁切 PDF。已实际查看各独立区域的原图与最终裁切，核对图内边界、标签、连接端点、坐标/图例和可读性；保存副本通过散列及尺寸比对。来源、页码、裁切框与索引可追踪，十四区均达到首批数量目标。

“valid”仅对索引限定的结构用途成立，不是认可原图所有绘图做法或数值。例：REPA-E 柱图有截断基线，只借鉴条件内组织；HeadKV 热图的归一化阶段不能完全确认，只用于位置/条件的诊断组织；REPA-E 的 PCA 颜色不作为已校准的跨图数值编码；VGGT 的深度色彩不作为有单位的热图模板。SpatioLM 有疑点的速度问答和雷达、LiveInteractive 的数值冲突区、SpatialSplat 缺少明确数轴的量化区均未作为有效核心参考。具体限制留在对应条目，没有通过已入库状态消除旧疑点。

## 尚待补充的参考类型

本批数量目标完成，但不声称覆盖 guide 中所有候选图式。以下类型尚无足以作为该编码核心依据的参考，未以低相关图片补数：

| 关联分区 | 尚缺的类型或语义 | 当前边界 |
|---|---|---|
| A1、A3 | 更明确的条件/目标层级、带连接说明的局部放大与校准误差图 | 现有输入组合与输出对应可用；不把单幅照片当任务说明，不把无刻度颜色当数值证据 |
| A4 | 第三变量明确且面积映射/图例可核对的气泡图、含统计定义的不确定性表达 | 已有质量—代价、预算曲线与离散配置；没有用未经核对的大小编码凑气泡参考 |
| B3 | 双分类矩阵点图、误差含义明确的配对点图 | 当前配对点连接表示同一层的前后配对，不是误差线；现有柱/曲线的局部限制见索引 |
| C1、C3 | 定位失败的校准局部图、跨条件可直接比较的热图色标、带不确定性的改善验证 | 现有分布/位置诊断及配对改善可用；中间诊断改善不自动证明最终任务性能 |
| D1 | 可直接复用到不同任务接口的更多共享边界表达 | 现有完整机制和形成/运行分层已有参考；仍需按目标 draft 验证共享范围 |
| D2、D3 | 条件覆盖矩阵、归一化/方向转换可核对的应用雷达图 | 已有完整应用单元与输入输出局部参考；未将没有量化的案例宣称为完整实验证据 |
| D4 | 带分母和单位的试验点阵、含统计定义的过程曲线 | 已有行为顺序与局部应用证据；时间箭头不证明等间隔，过程案例不证明成功率 |

未来按实际绘图需求补充这些类型即可，不要求全部补齐后才能使用已完成参考。现有 guide 中“参考素材待补”的历史提示本次未改写，应结合本索引判断哪些组织已有参考、哪些关键编码仍待核实。
