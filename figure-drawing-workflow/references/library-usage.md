# 图库调用规则

执行阶段、交付约定与通用检查范围见 [workflow.md](../workflow.md)。选框、选材、绘制、审查与交付全程遵守 [绘图与验收规则](drawing-rules.md)。历史参考图仅用于理解表达方式，不能放宽文字、Method、icon 和 Performance 的强制标准。程序检查须有实际实现及运行记录，参考文件存在无法证明其语义和画法适用于本论文。

本次素材库根目录为待提供或定位的 `__LIBRARY_ROOT__`，以 `run.library_path` 为准。实际核实目录、guide 和候选路径，素材库保持只读，目标图与记录另存。下文链接到 [figure-framework-library-v2](../../figure-framework-library-v2/) 的路径及数量来自搭建时的历史盘点。按本次实际目录填写方案与 reference 的相对路径，不复制或重建整库。

**按[主流程的框架选型顺序](../workflow.md#paper-driven-selection)分次读取。** 启动仅确认路径、可读性和任务范围，不浏览画廊选图。完整读稿，按[阶段一内容筛选](../workflow.md#contribution-selection)提取候选、区分参照、核证、合并和排序。将入选项、取舍理由、主图一问、必要关系与出处写回设计后才查主框定义。主类逐一比较、选定并说明最接近备选的取舍后，再选变体，完成布局适配和职责映射才进入局部模板、子模板和图型。总指南中“先查分区与图型”限于已经进入 Performance 选图的环节。图库里示例的数量、既有排布和入口次序不决定本稿主框。依次保证科学准确、真实证据与贡献完整，核实读者能注意到主要变化，再比较图形与必要文字的效率、紧凑和美观。不得仅为压缩指标选错主框。

**选材时同时核对[色卡来源](drawing-rules.md#color-card)。** 全图只选一套。参考图只借鉴颜色如何区分对象和层级，模板、旧稿及下载图标的原配色不能作为新增色源。若图标用色超出所选卡，按许可在工作副本中重配或更换素材。

## 先分清库的三个层次

| 层次与入口 | 用来做什么 | 不能据此推出什么 |
|---|---|---|
| [framework-guide.md](../../figure-framework-library-v2/framework-guide.md) 与 [blank-frameworks](../../figure-framework-library-v2/blank-frameworks/) | 选择整图主叙事、已定义主框／变体，理解主要区关系；细化占位可参考 `teaser-frameworks-refined.pptx` | 空白框不是目标图内容，分区名也不必写进成图 |
| `raw-teaser-figure/`、[manifest.jsonl](../../figure-framework-library-v2/manifest.jsonl)、[index.html](../../figure-framework-library-v2/index.html) | 查看完整原始 teaser 的整体关系及来源；HTML 是浏览入口 | 原图入库不表示其所有数值、协议、编码均已核实；`reference-only/` 不自动是合格完整主框 |
| [subfigure-frameworks/README.md](../../figure-framework-library-v2/subfigure-frameworks/README.md)、[frameworks-index.md](../../figure-framework-library-v2/subfigure-frameworks/frameworks-index.md) | 找分区职责、候选表达与成熟的 Markdown 方案 | 分区 PNG 不是可直接填数据的空模板，Markdown 方案也不是已经生成的 SVG／PPTX |

每个分区的 `guide.md` 解释职责与候选表达，`frameworks/README.md` 是选择表，`frameworks/*.md` 是详细方案，`references/index.md` 和 `records.json` 限定原图区域与用途。当前总索引记录十四分区、47 份方案、52 条引用；52 条是跨区用途记录，对应33个裁切区域、保守31组独立参考，不是52份独立证据。此为现有库自述口径，不宣称本页重新核验全部论文。来源：上述两份索引。

## 按科学问题选主框，不按面板字母套图

| 主类 | 选择条件 | 必须保留的关系 |
|---|---|---|
| A 系统总览 | 贡献来自一个系统内部协作 | 输入／依赖—核心系统—输出及整体评价；训练导向可选已有 A-T 三区变体 |
| B 方案对照 | 同任务下比较解决路线 | 同层机制、共同条件和对应证据；已有方法与本文方法不是先后阶段 |
| C 问题解决 | 针对可定位困难作出改变 | 同问题／对象／条件下的诊断—设计—改善及验证 |
| D 多场景／能力 | 同一机制服务于多个具有独立任务目标的应用 | 核对共享边界、每处输入、调用、输出和独立证据。数据集、主干、指标或模型规模变化本身不构成独立目标 |

从实际索引列全主类，逐一用同一份证据比较。A/B/C/D 是叙事分类，A1…D4 是库内逻辑角色，(a)–(d) 是工作单元。三者均不限定可见分区数。复合示例提供组合参考，不自动成为默认选项。D4 在当前 D 主框中指第三应用，不能充当统一总实验区。按[整体指南](../../figure-framework-library-v2/framework-guide.md)复核主框与变体的真实语义，记录每处适配或排除的论文依据。若论文专用代码有角色检查才运行并记录，最终逐区人工核实。

**用同一组入选内容检验每个主框。** 在既有候选表逐一指出最主要的内容先从哪看、具体困难和改动如何对齐、能力或实测结果归给谁、必要边界放在哪里。试沿关系读到真实接收端和证据，再从结果倒查它对应的问题与适用条件。检查模板中最醒目的位置会落在本文的区别、关键发现，还是普通输入、基础模型和次要读数。主线被切断、只能靠长图注连接、缺少必要位置或必须虚构失败与胜负才能成立时，淘汰该排法或重选。最接近的备选也要写清会丢什么，不能把候选项的数量直接用作分区数。

发现、测量、数据集、基准或工具型论文以原文的认识或覆盖缺口、新观察或可测能力、验证和范围来比较主框。没有干预就不造干预，没有可比旧路线就不造对照。按实际阅读关系选最适合的结构并记录调整，不因缺少“新算法”把研究硬套为系统流程。有独立的实验数据缺口时，仍按原有[证据要求](../workflow.md#performance)处理。

## 每次选择必须做的最小动作

1. **定位候选。** 核对 `design.md` 已完成主框选型。依次读目标分区的 `guide.md`、`frameworks/README.md` 与候选 `frameworks/*.md`。按必需材料筛选，不能只凭“柱图”“流程”“紧凑布局”等名称决定。
2. **读取限制：**打开该方案直接引用的 `references/index.md` 条目，确认 `full_partition` 或 `partial_element`、原图语义、编码限制与来源。`valid` 仅对限定用途成立；局部参考不能升级为完整分区依据。
3. **实际看图：**用图像查看工具打开被选 PNG；借鉴完整主布局时也打开所据完整 teaser／预览。只读文件名、JSON、Markdown 或图片尺寸不算看过。人工识别入口、对象、连接端点、量化区域和阅读顺序，核对索引描述；未打开则记录“未查看”，不得写“已视觉验证”。
4. **留下可执行映射。** 在 `design.md` 写明成图板块、库角色、方案路径、实际打开的图片、借鉴的关系、适配调整、目标材料出处和未决项。将入选内容具体对应到问题对象、变化发生处、实际去向或支撑读数。标明原参考哪些普通组件要收拢，哪些位置要让给本文的困难、技术差异和证据。缺材料时查回原文或改选有依据的表达，保留四类内容职责。不能借用原图数字，也不能通过删区、改名或降低组数绕过验收。

例如 [A2-03](../../figure-framework-library-v2/subfigure-frameworks/A_system_overview/A2_core_system/frameworks/03_supervision_dependency.md)可借 REPA 的主体／监督双路径与目标作用点；不得由此给 MiM 添加 teacher、扩散或跨头通信。[D1-03](../../figure-framework-library-v2/subfigure-frameworks/D_capability_expansion/D1_shared_method/frameworks/03_formation_runtime_layers.md)可借 UniDD 的真实产物桥接与阶段边界；不得复制无关代理、锁、采样循环。来源：对应方案第9–10项。

## 从模板提取解释职责

先读总框架的阅读顺序，再读分区 guide、方案 README 和局部方案的文字指导。从[入选内容的图元对应](drawing-rules.md#contribution-drawing)出发，按[图形优先的七类任务](drawing-rules.md#visual-first)逐项核实读者要判断什么、实际图元怎样变化、哪里可能误读。把科学意图与依据记入 `design.md` 和 `drawing.text_plan`，画面只安排可验证的视觉关系和真正需要的文字。模板或历史 guidance 中的示例标题、步骤名称、框、动词和结论行不产生必填的图面位置。

- 系统总览沿接口显示交接对象、操作及真实汇入点，不用一串模块名称代替协作。
- 方案对照保持对象身份，复用共同输入，对齐分歧处与下游去向。沿[结果归属规则](drawing-rules.md#route-outcomes)优先用终态表达差异。必要时只补有歧义的一侧，共同结论只在父区出现一次。
- 问题解决把异常追到发生点，对应真实干预与同条件证据。只有现象时核实测量、趋势、例外与边界，按[主框适配要求](../workflow.md#paper-driven-selection)重选或有据调整，不能为套框补造干预。
- 能力展开把共享机制画一次，每个真实场景沿自身输入、调用和输出展示不同用途及证据。复合版式按每块实际职责处理。

独立主区只绘制一次编号与短标题。依照[标题和短语判断表](drawing-rules.md#contribution-titles)，图形已清楚可保留通用导航题，整区共享一个重点时可改用准确具体的嵌入标题。区内多处不同变化，只在需要的位置保留问题性质、技术意义、实际作用或适用条件的最短短语。子区可以共享父题、无局部标签、无额外结论行。先排真实图形和必要导航、读数，再对候选说明及名称做[删除与视觉替代](drawing-rules.md#visual-replacement)。只有读完长图注才看懂核心变化的，回到对象和关系重画或换方案。禁止靠缩字、删困难样例或扩大实验区解决空间问题。

<a id="grouping-adaptation"></a>
## 将参考图的分隔方式改成有归属的分组

打开完整参考和局部原图后，先遮住标题下横线、列间竖线和图例短隔条。记录遮住后仍存在的科学关系。按[分组规则](drawing-rules.md#visual-grouping)在自己的方案里还原有效结构。保留能解释读数、依赖、层次和局部对应的线，舍弃只为切分页面的线。不要改写素材原件。先做[内部边界必要性检查](drawing-rules.md#boundary-test)。内部框隐去后归属、顺序、共享和输入输出仍清楚，则删框并收回内外边距。否则复用现有轮廓或补能消歧的最轻边界。

| 参考的叙事用途 | 改画时先找什么 | 如何组织 |
|---|---|---|
| 系统总览 | 模块由哪些节点组成，接口和共用资源在哪 | 复用设备或系统自身轮廓，共用节点归父组。只沿真实接口传递，同一机制内连续操作不逐步套框 |
| 方案对照 | 共同任务、分歧处、终点及各自结果依据 | 入口共享，关键变化对齐，保留各路线必要边界。两侧结果清楚就不添结论行，仅有独立文字结论时才量与所属框的相对位置 |
| 问题与解决 | 原场景中受阻的位置，改动后对应的操作或结果 | 场景、动作和可见后果就近归组。上下换行时仍能追到同一对象。若只是前后对照，不能将分隔线换成因果箭头 |
| 能力展开 | 共享前提与各独立任务、实例 | 保留各场景输入、处理和输出的明确归属，优先复用场景轮廓。共享图例归父区，保留有编码意义的结构边界 |

实验参考另看坐标系。独立小图的轴、单位和必要条件随图走，同轴多组条件用对齐与间距组织。现有坐标域或邻接位置能辨认归属时不另画容器。图例用标记与必要名称配对，指标与图例的作用范围不明时再补轻量边界。不要复制无意义的短竖杠。改画后仍须守住原实验区尺寸、数据映射和必要读数空间。

在 `design.md` 原有“借用表达／本文适配”一栏写出可核实的改画决定。例如“保留共用输入和分流点，移除中线，复用两个设备轮廓，两个输出直接显示保留和丢失的内容，因此不加结论行”。若边界、最小细节或必要文字不清楚，换布局或方案。

## 筛选 Method 参考与语义 icon

**先看对象和操作能否承担主要解释。** 遮住方法及模块名、长标题和优势说明，检查读者能否从图标、真实样例、局部放大、前后状态及动作方向辨认关键变化。优先选在论文栏宽下能看出身份与去向、能展开实际改动的素材。换名即可复用于任何方法的图标仅提示常规对象。独立主区用简短标题，内部已有图形定位时不复制标题。图标无需逐个配字。若仍有歧义，先换素材、展开状态、调整端口或共享定义，最后才在实际位置放一次最短可编辑短语，不沿用素材自带的小字。

按[尺寸与间距](drawing-rules.md#icon-scale)给素材分级，排除透明空边，检查缩印细节、识别需求和可组合的对象关系。普通图标过大或挤占必要状态时连同容器和邻项试缩。按[两版比较](drawing-rules.md#layout-comparison)逐项处理重复标题、无用框、空行、累积边距和绕行箭头，分别核对最先看见什么、最大的普通对象及最难辨认的核心变化，检验替代前后科学信息与重点是否一致。按[重排规则](drawing-rules.md#reflow)回收空间。保留语义空状态、真实图像上下文、坐标域和统计图读数空间，禁止装饰填充。

参考图中的冗字、公式和装饰不能随布局移植。保留区分对象、术语、指标、单位、参照和适用条件所需的最少准确定义。次要协议细节放图外 caption 或正文，删去后会混淆数据组的条件必须在区分处可定位。

Method 完全禁止数学公式。遇到含损失、优化目标或推导的参考，只借用经论文证实的结构与作用关系。用模块、箭头、语义图标、状态和确有必要的短语重新表达。逐一检查截图、SVG、其他图片和转曲路径，排除素材中的公式和无增量的小字。

1. **先明确含义。** 把候选图标与论文里的数据、工具、模型或操作对应起来，确认没有暗示额外能力。图形已清楚时不再叠加图标或名称，普通识别图标不能代替论文特有的机制。
2. **先查本地库。** 打开实际素材核对含义、来源、许可和风格，记录采用的库内相对路径。若库中缺少合适图标，可联网寻找许可明确且允许相应用途的 SVG。记录来源页、作者、许可和所需署名，按许可使用和修改。许可不明的图标不得使用，不把外部素材写回库中。
3. **统一风格并试读。** 协调线宽、轮廓、填充和配色，仅同一语义层级尽量统一尺寸。同一对象在不同分区保持同义。按最终纸面尺寸确认 icon 与其节点、箭头及实际保留的短标签的对应关系清楚。若难以识别，换用语义更准确的图标或调整布局。

<a id="performance-access"></a>

## 按 Performance 证据与原有空间选图

**正常绘图的读取路径。** 启动只核实[素材库入口](../../figure-framework-library-v2/index.html)是否可读。完成论文分析、主框与分区职责选择后，按[主流程的选型步骤](../workflow.md#performance-2)先分清结构可直接读出的作用、具体新增能力和必须依实测成立的收益。逐项核实证据对应的是受控局部对比、整套方案还是特定例子，不能把总体优势贴回单个模块。把每处问题、比较单位、可信字段与空间形态写进 design，再执行以下检索。

1. 从 [Performance 首页](../../figure-framework-library-v2/performance/index.md)读[选型指南](../../figure-framework-library-v2/performance/performance-chart-guidance.md#choose)，用 [index.json](../../figure-framework-library-v2/performance/index.json) 的 `intents`、`groups`、`charts`、`variants` 从 14 种目的核查 01–48 与 V01–V04。逐一比对所需数据、轴和标记语义、缺失项、单位、图例开销、空间、缩印及应换图的条件。可用[本地查询](../../figure-framework-library-v2/performance/query.py)初筛。先保留全库视角，分区和数据标签不匹配时回查原文，不以排序、首项或模板存在代替选择。
2. 每个候选按 `section_anchor` 查完整规则，实际打开 `guide_path`、`svg`、`template`。例如 07 的[详解](../../figure-framework-library-v2/performance/chart-types/07/guide.md)、[示意](../../figure-framework-library-v2/performance/chart-types/07/example.svg)、[可编辑样式参考](../../figure-framework-library-v2/performance/chart-types/07/template.svg)和[原图索引](../../figure-framework-library-v2/performance/chart-types/07/references/index.md)。检查示例字段、视觉映射及小尺寸损失。示意数值不进目标图，颜色服从本图唯一色卡，图形按目标真值在 PPTX 原生重建。组合布局可对照[示例](../../figure-framework-library-v2/performance/examples.md)。
3. 从 `references` 的首页与正文两支逐项看实际 PNG 和分析，参照 `recommended_examples` 及 `records`。索引的 `local_png`、`analysis_path` 相对 performance 解析，records.json 中的 `image`、`analysis` 相对其所在 references 目录解析。首页看有限空间里的层次与相邻关系，正文或附录看坐标、图例、统计量和例外。记录实际路径、来源页图号、匹配等级、借鉴与排除的部分。缺一类时写明哪一类未找到，核实可得的一类及局限。`related` 和 `layout` 只借已核实的局部组织。不能强制 `--source both` 把仅有正文严格样例的适配图型过滤掉。
4. 材料允许时每处至少提出三种读法或组织实质不同的候选，按[固定区域实际试排](../workflow.md#performance-3)筛到两至三版。换色和轻微位移不单计。核查任务、反例、长标签、最小字号、实际版面与心算量。综合 d 仍须满足下列硬条件，局部诊断和应用读数则按对应主张判断。库中可用的表格类或附加变体不能绕过当前分区对原生定量几何和紧凑性的要求。
5. 先排除不合格或明显不适用的方案。仅在适配者同时来自两组时依[选用权重](../../figure-framework-library-v2/performance/performance-chart-guidance.md#usage-weights)按组 7∶3 选一次，19 个相对常用主型权重 7，原缺严格首页图的 30 型（29 个主型及 V04）权重 3。选中组内按实际适配度取首选。仅一组可用时取其最优，V01–V03 单独按需判断。记录入围排序、取舍、分组、所选编号和依据。不得把候选数、图片数当成权重，或反复抽取直到得到偏好结果。

以下从主流程已设置的 `$RunDir` 和 `$FigurePython` 查询。示例中 B3 与矩阵数据仅演示参数，实际按目标替换。先查全库，再缩小范围。

```powershell
$RunJson = (Resolve-Path -LiteralPath (Join-Path $RunDir 'run.json')).Path
$LibraryRoot = (Get-Content -LiteralPath $RunJson -Raw -Encoding UTF8 | ConvertFrom-Json).library_path
if (-not $LibraryRoot) { throw 'Missing run.library_path' }
if (-not [IO.Path]::IsPathRooted($LibraryRoot)) {
    $LibraryRoot = Join-Path (Split-Path -Parent $RunJson) $LibraryRoot
}
$Query = Join-Path $LibraryRoot 'performance/query.py'
& $FigurePython -B -X utf8 $Query
if ($LASTEXITCODE -ne 0) { throw 'Check performance index' }
& $FigurePython -B -X utf8 $Query --slot B3 --data matrix --json
if ($LASTEXITCODE -ne 0) { throw 'Check candidate filters' }
```

仅当试排后确认 02 和 01 均适配且按此顺序排定时，才可执行 `& $FigurePython -B -X utf8 $Query --eligible '02,01' --pick`。实际替换入围列表。可用 `--seed` 复现同一轮。没有合格者按主流程回查数据、选型或构图。

**分开比较图型和版面。** 整图标准版与紧凑版按[逐项对照规则](drawing-rules.md#layout-comparison)检验空间与信息完整性，允许把标签换成等义的准确图形，Performance 的两至三版检验相同条件下的读数与比较。只收窄间距、调整图标或改变画布密度，不能作为两种不同的实验图型。若同一批导出要兼顾两项检查，先确认每个实验候选占用相同预算，保留相同的真实标注和例外，再分别记录两项判断。无法固定比较条件时另做等预算的局部试排。

**如何限定借鉴范围。** 以下是读取真实参考时的判断示例，按目标问题重新选型。

- 08 的[首页裁片](../../figure-framework-library-v2/performance/chart-types/08/references/teaser/FreezeTrain-p1.png)将两个矩阵并排，共用色条。[正文裁片](../../figure-framework-library-v2/performance/chart-types/08/references/experiments/GraphOrder-p7.png)的三个矩阵却各有一条量程不同的色条。比较同一方向的差值时先查参照、相减顺序和范围。若要跨面板比绝对幅度，须统一可比量的色标，不能直接从这组三个面板的颜色深浅推断。
- 19 的[正文裁片](../../figure-framework-library-v2/performance/chart-types/19/references/experiments/19_2025_DataCombination_F6A.png)下方开关矩阵与上方读数共用列中心。每列代表一组实测配置，连线表示该列的选择集合。调整排序时上下必须同步移动，不能把柱高理解成集合计数。原图显示局部量程，新绘用柱长须从零起，近值可改用带读数的点。
- 结构匹配、出版范围和目标实验的可比性分开核实。以上[首页来源](../../figure-framework-library-v2/performance/chart-types/08/references/teaser/FreezeTrain-p1.md)为 2023 年，[开关矩阵来源](../../figure-framework-library-v2/performance/chart-types/19/references/experiments/19_2025_DataCombination_F6A.md)为期刊。两者作为已有布局参考保留，不能计作新检索的 2024–2026 年顶会样例。用户对使用来源另有限定时据实筛除。

**核查库内 SVG 的纸面字号。** 在同一环境调用[库内检查器](../../figure-framework-library-v2/performance/verify.py)。用 `& $FigurePython -B -X utf8 (Join-Path $LibraryRoot 'performance/verify.py') --id $ChartId --width-pt $PlacedWidthPt --scale $RemainingScale`，分别传入图型编号、首次放置的实际宽度（pt）以及后续尚未计入的等比系数乘积。若宽度已是最终纸面宽度，后续系数填 1。仅核对库内原始 `template.svg` 的显式字号与固定结构。出现 `REFLOW REQUIRED` 就重排。嵌套或改写后的 SVG 要单独检查视口和变换，实际 PPTX 与整图仍按[字号验收](drawing-rules.md#font-sizes)复核。

**综合对比区 d 与整图中该区域**

只选能在初始区域内清晰展示 **4–5 组真实可比的 benchmark 或实验条件** 的方案。逐组从论文及补充材料核对同一条件下本文方法与 baseline 的结果、来源、指标方向和真实差值，保留持平与不利结果。同一条件下的方法数、指标数和已有结果的 AVG 不计为新增组。不足 4 组时明确报告可用组数和证据缺口，阻塞 Performance 与整图验收，禁止虚构结果。

在相同论文插入尺度下，扩组后的 Performance 整区连同图例、轴和标签，宽度、高度与占地面积都不得超过初始基准。区内可精简图例标记、调整线宽和点径、压缩多余留白、疏减刻度、使用短标签。拒绝必须靠放大区域、密集表格、缩字或误导编码才能容纳结果的方案。基准选择与核对方法见 [绘图与验收规则](drawing-rules.md)。

- **离散量值。** 有可解释零点可选从零起绘的纵柱或横条，同条件多方法并列在一组内。近值或零点不适合长度表达时可选配对点图。核对尺度和数值映射，并人工确认比较条件及差值是否易读。参见 [A4-01](../../figure-framework-library-v2/subfigure-frameworks/A_system_overview/A4_evidence/frameworks/01_discrete_system_bar.md)。
- **真实顺序／两连续变量：**预算、时间、迭代等有序量才连成曲线；质量—代价权衡可选散点。第三变量存在且编码必要时才用气泡，写明实际面积／半径映射及图例，遵从明确用户要求。自动检查坐标字段／单位／公式，人工核对是否暗示不存在的连续性。来源：[A4 guide](../../figure-framework-library-v2/subfigure-frameworks/A_system_overview/A4_evidence/guide.md)；DPara 特例见 [drawing-rules.md](drawing-rules.md)。
- **多维能力：**雷达不是禁用项；需要同义维度、指标方向、共同且冻结的尺度／归一化边界和可解释变换。未知原图归一化时不能声称其转换已验证，更不能把某套 min–max 公式当原图事实；无适当共同尺度可改分面比较。自动检查每轴方向和变换，人工检查包络是否冒充单一系统。来源：[D2 guide](../../figure-framework-library-v2/subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md)明确目标变换是可选规则。
- **点的语义：**类别—数值点、行列分类矩阵点、每点代表固定计数的单位点阵分别使用；配对线不等于误差线，照片不等于总体统计。自动核对字段类型／计数，人工核对读者会读出的含义。来源：[分区总说明](../../figure-framework-library-v2/subfigure-frameworks/README.md)。

遇到来源疑点时限定借鉴范围。REPA-E 截断柱仅借条件组织，HeadKV 未明确的归一化不能用来校准强度，SpatioLM 可参考整体布局，不移植有疑点的数值与雷达映射。旧 guide 的“待补”是阶段记录，须与实际索引和方案合读。历史查看记录不能替代本轮打开原图。

<a id="performance-maintenance"></a>

**维护边界。** 只有用户明确要求建库、扩充或维护时，才按[维护专项](../workflow.md#performance-maintenance)对 52 型 × 首页与实验两类来源开展 104 项系统检索。每方向 3–5 份的建设目标与当前展示给绘图者的首选例数量分开计算。原缺首页图的 30 型通常选一份最贴切的严格示例，最多两份。正常绘图记录所用及所缺，不触发全库补搜、改写索引或归档。

独立 reviewer 先只看目标尺寸真实导出并自由复述，留存无提示首答和最深印象后补问主要变化的所见依据、区域对应、可删或可替代的文字、可回收空间、必要边界和误读风险。第二轮先独立阅读原文与必要附录并记录自己的归纳，此后才看设计、图注、候选主框与试排预览。按[审查模板](../templates/review.template.md)对照[完整性、显著性与准确性检查](drawing-rules.md#contribution-audit)，核实框架适配、图形承载、空间回收、纸面可读性和科学依据。主框不合回阶段二，误读则按[原因分流](drawing-rules.md#misread-repair)优先修图，重导并独立复审。
