# D2 应用分区参考索引

本目录含4份有效参考。`valid`仅针对下列明确限定的组织用途；`full_partition`为完整应用组织依据，`partial_element`不能独立替代本应用的机制或量化证据。原图的文字与数据仅作来源记录，不移植到目标论文。所有PNG从原生PDF区域以400 dpi渲染，并附原生裁剪PDF；未重绘、改色或改字。

D2、D3采用同一内部语法，因此共享区域保持一致source_key、region_key和裁剪边界；共享不表示多个案例自动构成多项能力。D4仍是独立第三应用，下面的过程或输出局部须与目标稿件的共享功能和本应用证据结合。

| ID | 用途 | 覆盖 | 来源区域 |
|---|---|---|---|
| D2_R01 | 单一空间测量请求与回答 | partial_element | SpatioLM Fig.1 / PDF p.1 |
| D2_R02 | 多种请求共用检索服务并对应返回 | partial_element | LamRA Fig.1 / PDF p.1 |
| D2_R03 | 任务条件驱动的合成输出组 | partial_element | UniDD Fig.1 / PDF p.1 |
| D2_R04 | 操作应用的结构、行为与局部比较 | full_partition | SpatioLM Fig.1 / PDF p.1 |

## D2_R01 单一空间测量请求与回答

[裁图PNG](D2_R01_SpatioLM_F1_perception_single_query.png) · [原生裁剪PDF](D2_R01_SpatioLM_F1_perception_single_query.pdf)

**论文来源：** SpatioLM: Towards General Physical Spatial Intelligence in Vision-Language Models；ICML 2026。 [官方主会证据](https://proceedings.mlr.press/v306/wu26bi.html) · [正式PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wu26bi/wu26bi.pdf)。

**子面板：** 右上 Spatial Perception 的第一组距离问答；未编号子面板。

**区域：** PDF第1页，Figure 1；完整原页左上为原点、72 pt/in的bbox为 `[230, 174, 447, 225]`。区域键：`SpatioLM-F1-perception-single-query`。

**原始语义：** 图像中标记点的距离问答：请求包含图像、标记位置和米制要求，回答作为对话返回。

**用于哪种方案：** 方案一：任务实例、方法作用与单指标证据相邻（仅实例局部）；覆盖范围为 `partial_element`。

**借鉴组织：** 任务说明和输入缩略图合并成请求，返回与请求就近配对；可用于应用入口及对应输出的紧凑组织。

**限制及影响范围：**

- 仅保留右上第一组问答，未保留方法内部作用或本应用统计证据，不能独立填满应用分区。
- 第二组速度问答存在算术不一致，已整体排除；两张雷达的归一规则及逐轴参照包络未确认，也已排除。
- 单个距离回答只是源图示例，未核实场景真实距离，不能据此声称模型准确性。

**检查与状态：** `valid`；原图和裁后PNG均已实际查看，分辨率400 dpi，像素尺寸1206×284。

## D2_R02 多种请求共用检索服务并对应返回

[裁图PNG](D2_R02_LamRA_F1_query_service_results.png) · [原生裁剪PDF](D2_R02_LamRA_F1_query_service_results.pdf)

**论文来源：** LamRA: Large Multimodal Model as Your Advanced Retrieval Assistant；CVPR 2025。 [官方主会证据](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.html) · [正式PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.pdf)。

**子面板：** (b) The Capability to Handle Diverse Retrieval Tasks。

**区域：** PDF第1页，Figure 1；完整原页左上为原点、72 pt/in的bbox为 `[59, 298, 353, 436]`。区域键：`LamRA-F1-query-service-results`。

**原始语义：** 相似图检索、图像加修改指令的检索、文本问答所需段落检索，各类请求经候选池与同一检索/重排服务得到图像或文本返回。

**用于哪种方案：** 方案一：任务实例、方法作用与单指标证据相邻（请求—服务—输出部分）；覆盖范围为 `partial_element`。

**借鉴组织：** 请求、共用服务和返回沿对应行排列；颜色连线保持各请求到结果的关系，共用服务只出现一次。

**限制及影响范围：**

- 这是多种检索应用的组合局部；填入单个D2或D3时借鉴一个有完整语义的请求—调用—返回关系，不能将所有行冒充同一个应用或把行序读为执行先后。
- 右侧集中雷达已排除，此裁图没有量化证据；共享服务内部机制仅概括，目标稿件仍须说明实际调用功能。
- 返回是检索得到的候选而非必然由模型生成的编辑图或最终答案；不能改变原始检索语义。

**检查与状态：** `valid`；原图和裁后PNG均已实际查看，分辨率400 dpi，像素尺寸1634×767。

## D2_R03 任务条件驱动的合成输出组

[裁图PNG](D2_R03_UniDD_F1_task_input_output.png) · [原生裁剪PDF](D2_R03_UniDD_F1_task_input_output.pdf)

**论文来源：** Towards Universal Dataset Distillation via Task-Driven Diffusion；CVPR 2025。 [官方主会证据](https://openaccess.thecvf.com/content/CVPR2025/html/Qi_Towards_Universal_Dataset_Distillation_via_Task-Driven_Diffusion_CVPR_2025_paper.html) · [正式PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Qi_Towards_Universal_Dataset_Distillation_via_Task-Driven_Diffusion_CVPR_2025_paper.pdf)。

**子面板：** (a) One Universal Dataset Distillation Framework for Multi-Tasks。

**区域：** PDF第1页，Figure 1；完整原页左上为原点、72 pt/in的bbox为 `[75, 214, 367, 380]`。区域键：`UniDD-F1-task-input-output`。

**原始语义：** 真实数据与类别、检测框、像素掩码等任务标签指导统一数据集蒸馏，从初始化噪声产生面向分类、检测和分割的合成数据。

**用于哪种方案：** 方案一：任务实例、方法作用与单指标证据相邻（条件—共享作用—输出部分）；覆盖范围为 `partial_element`。

**借鉴组织：** 把输入数据和任务条件分组，经共同处理后按输出监督类型对应展示；各条条件连接与输出组保留一致的语义。

**限制及影响范围：**

- 多任务概览不是一个完整应用；用于D2/D3时只借鉴与目标独立应用相关的条件和输出组织，不把不同任务压成单一统计条件。
- 输出是合成训练数据，不是模型预测的分类、检测或分割结果。
- 共享处理框未展开内部机制，右侧雷达已排除，不能独立支持蒸馏质量或各任务效果主张。

**检查与状态：** `valid`；原图和裁后PNG均已实际查看，分辨率400 dpi，像素尺寸1623×923。

## D2_R04 操作应用的结构、行为与局部比较

[裁图PNG](D2_R04_SpatioLM_F1_manipulation_application.png) · [原生裁剪PDF](D2_R04_SpatioLM_F1_manipulation_application.pdf)

**论文来源：** SpatioLM: Towards General Physical Spatial Intelligence in Vision-Language Models；ICML 2026。 [官方主会证据](https://proceedings.mlr.press/v306/wu26bi.html) · [正式PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wu26bi/wu26bi.pdf)。

**子面板：** 底部 Downstream - Manipulation 完整应用；未编号子面板。

**区域：** PDF第1页，Figure 1；完整原页左上为原点、72 pt/in的bbox为 `[54, 377, 543, 457]`。区域键：`SpatioLM-F1-manipulation-application`。

**原始语义：** 共享视觉语言基础适配为离散及连续动作两种配置，语言和图像请求对应动作输出及行为帧列，右侧比较该操作任务的平均成功率。

**用于哪种方案：** 方案一：任务实例、方法作用与单指标证据相邻（完整应用组织及并列柱）；覆盖范围为 `full_partition`。

**原图量化编码：** 横轴 Discrete / Continuous 表示离散/连续动作设置；组内灰色 Baseline 与橙色 Ours 为方法系列。每柱表示该配置在 LIBERO 四个任务套件上的平均成功率（%，越高越好），柱高从零基线线性编码数值；纵轴刻度为0、20、40、60、80、100，图内未写百分号，单位由PDF第8页 Table 4及相邻正文确认。离散组为79.2和91.0，连续组为95.3和96.3；两组 Baseline 分别是 SenseNovaSI-VLA0 和 SenseNovaSI-OFT，Ours 分别是 SpatioLM-VLA0 和 SpatioLM-OFT。每套件500次试验（10任务×50回合），单柱不是单个行为实例。颜色只区分系列，柱宽不编码数据，无误差线或区间。

**借鉴组织：** 完整保留本应用的配置/作用说明、请求、两种输出语义、行为实例和就近量化证据；三者在一个应用父区内横向相邻。

**限制及影响范围：**

- 原图是宽横排列，用于目标应用时按实际材料重排内部关系，不改变主框位置，也不必须复制适配模块或行为帧数。
- 柱图纵轴未在图内写出百分比；已由源PDF第8页 Table4及相邻正文确认四柱为 LIBERO 成功率百分比，分别比较离散与连续动作设置。每任务套件500次试验（10任务×50回合），表格给出四套件结果及平均。两组 Baseline 是对应动作设置的不同基线配置，不是同一个固定系统。
- 图内没有误差线或区间；行为帧列未给时间戳，不能推断等间隔、动作耗时或统计轨迹。
- 上方问答算术与雷达疑点不在此裁区；本区数值与正文一致不等于核验整篇所有结论。

**检查与状态：** `valid`；原图和裁后PNG均已实际查看，分辨率400 dpi，像素尺寸2717×445。

## 尚未覆盖的候选

本轮没有把未确认归一规则的雷达当作核心多指标参考，也没有为凑数提供未经语义核实的覆盖矩阵或单位点阵。D2/D3 的矩阵与雷达规范、D4 的真实过程曲线与单位点阵仍须按实际目标数据选择；上述参考仅覆盖各条声明的组织关系。

元数据、完整来源PDF路径、图像散列与限定用途见 [records.json](records.json)。既有官方归属与URL复用库中manifest及本轮已核查来源记录，未重新核验所有论文结论。
