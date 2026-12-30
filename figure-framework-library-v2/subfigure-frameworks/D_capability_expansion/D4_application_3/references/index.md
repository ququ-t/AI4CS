# D4 应用分区参考索引

本目录含4份有效参考。`valid`仅针对下列明确限定的组织用途；`full_partition`为完整应用组织依据，`partial_element`不能独立替代本应用的机制或量化证据。原图的文字与数据仅作来源记录，不移植到目标论文。所有PNG从原生PDF区域以400 dpi渲染，并附原生裁剪PDF；未重绘、改色或改字。

D2、D3采用同一内部语法，因此共享区域保持一致source_key、region_key和裁剪边界；共享不表示多个案例自动构成多项能力。D4仍是独立第三应用，下面的过程或输出局部须与目标稿件的共享功能和本应用证据结合。

| ID | 用途 | 覆盖 | 来源区域 |
|---|---|---|---|
| D4_R01 | 操作应用的结构、行为与局部比较 | full_partition | SpatioLM Fig.1 / PDF p.1 |
| D4_R02 | 用户反馈影响后续帧的行为过程 | partial_element | LiveInteractive Fig.1 / PDF p.1 |
| D4_R03 | 多视图输入、空间输出与局部表示说明 | partial_element | SpatialSplat Fig.1 / PDF p.1 |
| D4_R04 | 动态输出序列与可视/模拟表示对应 | partial_element | PhysGaussian Fig.1 / PDF p.1 |

## D4_R01 操作应用的结构、行为与局部比较

[裁图PNG](D4_R01_SpatioLM_F1_manipulation_application.png) · [原生裁剪PDF](D4_R01_SpatioLM_F1_manipulation_application.pdf)

**论文来源：** SpatioLM: Towards General Physical Spatial Intelligence in Vision-Language Models；ICML 2026。 [官方主会证据](https://proceedings.mlr.press/v306/wu26bi.html) · [正式PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wu26bi/wu26bi.pdf)。

**子面板：** 底部 Downstream - Manipulation 完整应用；未编号子面板。

**区域：** PDF第1页，Figure 1；完整原页左上为原点、72 pt/in的bbox为 `[54, 377, 543, 457]`。区域键：`SpatioLM-F1-manipulation-application`。

**原始语义：** 共享视觉语言基础适配为离散及连续动作两种配置，语言和图像请求对应动作输出及行为帧列，右侧比较该操作任务的平均成功率。

**用于哪种方案：** 方案一：应用入口—方法作用与输出—局部比较；方案二：真实行为过程（过程实例部分）；覆盖范围为 `full_partition`。

**原图量化编码：** 横轴 Discrete / Continuous 表示离散/连续动作设置；组内灰色 Baseline 与橙色 Ours 为方法系列。每柱表示该配置在 LIBERO 四个任务套件上的平均成功率（%，越高越好），柱高从零基线线性编码数值；纵轴刻度为0、20、40、60、80、100，图内未写百分号，单位由PDF第8页 Table 4及相邻正文确认。离散组为79.2和91.0，连续组为95.3和96.3；两组 Baseline 分别是 SenseNovaSI-VLA0 和 SenseNovaSI-OFT，Ours 分别是 SpatioLM-VLA0 和 SpatioLM-OFT。每套件500次试验（10任务×50回合），单柱不是单个行为实例。颜色只区分系列，柱宽不编码数据，无误差线或区间。

**借鉴组织：** 完整保留本应用的配置/作用说明、请求、两种输出语义、行为实例和就近量化证据；三者在一个应用父区内横向相邻。

**限制及影响范围：**

- 原图是宽横排列，用于目标应用时按实际材料重排内部关系，不改变主框位置，也不必须复制适配模块或行为帧数。
- 柱图纵轴未在图内写出百分比；已由源PDF第8页 Table4及相邻正文确认四柱为 LIBERO 成功率百分比，分别比较离散与连续动作设置。每任务套件500次试验（10任务×50回合），表格给出四套件结果及平均。两组 Baseline 是对应动作设置的不同基线配置，不是同一个固定系统。
- 图内没有误差线或区间；行为帧列未给时间戳，不能推断等间隔、动作耗时或统计轨迹。
- 上方问答算术与雷达疑点不在此裁区；本区数值与正文一致不等于核验整篇所有结论。

**检查与状态：** `valid`；原图和裁后PNG均已实际查看，分辨率400 dpi，像素尺寸2717×445。

## D4_R02 用户反馈影响后续帧的行为过程

[裁图PNG](D4_R02_LiveInteractive_F1_correction_process.png) · [原生裁剪PDF](D4_R02_LiveInteractive_F1_correction_process.pdf)

**论文来源：** Live Interactive Training for Video Segmentation；CVPR 2026。 [官方主会证据](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_Live_Interactive_Training_for_Video_Segmentation_CVPR_2026_paper.html) · [正式PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_Live_Interactive_Training_for_Video_Segmentation_CVPR_2026_paper.pdf)。

**本地来源：** [PDF（既有原生teaser裁剪，保留原完整页坐标）](../../../../raw-teaser-figure/C_problem_solution/2026_CVPR_LiveInteractive_fig1.pdf)。

**子面板：** Fig.1 上部 Current / Ours 交互过程；未编号子面板，排除底部量化区。

**区域：** PDF第1页，Figure 1；完整原页左上为原点、72 pt/in的bbox为 `[317, 213, 554, 421]`。区域键：`LiveInteractive-F1-correction-process`。

**原始语义：** 同一视频上的传统交互与学习反馈两种过程：共同序列随时间推进，人工纠正和局部学习作用于后续分割输出。

**用于哪种方案：** 方案二：有真实顺序的行为过程与过程级验证（仅过程局部）；覆盖范围为 `partial_element`。

**借鉴组织：** 共同对象/序列对齐两种过程，干预说明靠近作用点，后续输出紧接可追踪反馈路径；用于独立交互分割应用的过程部分。

**限制及影响范围：**

- 裁图区保留必要共同序列、箭头及上下两过程；上下方案不是先后阶段，也不能当成D2与D3两项能力。
- 图下量化的修正次数与caption不一致，已全部排除量化区；图内“高效/低效”仅为原图标签，不作为本记录已验证结论。
- 没有时间戳、过程曲线或统计区间；只能借鉴行为与干预组织，目标D4仍需本应用真实量化证据。

**检查与状态：** `valid`；原图和裁后PNG均已实际查看，分辨率400 dpi，像素尺寸1317×1156。

## D4_R03 多视图输入、空间输出与局部表示说明

[裁图PNG](D4_R03_SpatialSplat_F1b_input_method_output.png) · [原生裁剪PDF](D4_R03_SpatialSplat_F1b_input_method_output.pdf)

**论文来源：** SpatialSplat: Efficient Semantic 3D from Sparse Unposed Images；ICCV 2025。 [官方主会证据](https://openaccess.thecvf.com/content/ICCV2025/html/Sheng_SpatialSplat_Efficient_Semantic_3D_from_Sparse_Unposed_Images_ICCV_2025_paper.html) · [正式PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Sheng_SpatialSplat_Efficient_Semantic_3D_from_Sparse_Unposed_Images_ICCV_2025_paper.pdf)。

**本地来源：** [PDF（既有原生teaser裁剪，保留原完整页坐标）](../../../../raw-teaser-figure/C_problem_solution/2025_ICCV_SpatialSplat_fig1.pdf)。

**子面板：** (b) Paired Images / SpatialSplat / Duel-field Architecture。

**区域：** PDF第1页，Figure 1；完整原页左上为原点、72 pt/in的bbox为 `[252, 230, 445, 363]`。区域键：`SpatialSplat-F1b-input-method-output`。

**原始语义：** 成对图像输入形成冗余感知的空间高斯表示，输出的局部区域通过放大关系连接到细粒度实例场与粗粒度语义场。

**用于哪种方案：** 方案一：应用入口—方法作用与输出—局部比较（输入/方法/输出及局部表示部分）；覆盖范围为 `partial_element`。

**借鉴组织：** 输入—方法—输出依赖与输出局部表示并置，保留定位框、放大连接和两层语义关系；可支持独立空间重建应用的输出解释。

**限制及影响范围：**

- 只裁Fig1(b)，排除左侧旧方案和右侧量化；源图的“No Redundancy”等文字保留为原始主张，不将单个示意作为已验证机制结论。
- 原Fig1(c)柱缺少完整数轴刻度，本记录不把其长度或大小关系作为定量编码参考；目标应用须另配真实量化证据。
- 源方法不是本库D1的实际共享模块；借鉴到D4时必须由目标稿件提供真实共享功能及调用关系，不能复制论文名称替代。

**检查与状态：** `valid`；原图和裁后PNG均已实际查看，分辨率400 dpi，像素尺寸1073×739。

## D4_R04 动态输出序列与可视/模拟表示对应

[裁图PNG](D4_R04_PhysGaussian_F1_temporal_outputs.png) · [原生裁剪PDF](D4_R04_PhysGaussian_F1_temporal_outputs.pdf)

**论文来源：** PhysGaussian: Physics-Integrated 3D Gaussians for Generative Dynamics；CVPR 2024。 [官方主会证据](https://openaccess.thecvf.com/content/CVPR2024/html/Xie_PhysGaussian_Physics-Integrated_3D_Gaussians_for_Generative_Dynamics_CVPR_2024_paper.html) · [正式PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Xie_PhysGaussian_Physics-Integrated_3D_Gaussians_for_Generative_Dynamics_CVPR_2024_paper.pdf)。

**子面板：** Fig.1 完整动态输出区；无编号子面板。

**区域：** PDF第1页，Figure 1；完整原页左上为原点、72 pt/in的bbox为 `[49, 213, 543, 349]`。区域键：`PhysGaussian-F1-temporal-outputs`。

**原始语义：** 两个物体场景的动态渲染/模拟状态沿时间展开，右侧斜分对照可见外观与用于模拟的高斯表示。

**用于哪种方案：** 方案二：有真实顺序的行为过程与过程级验证（仅行为输出部分）；覆盖范围为 `partial_element`。

**借鉴组织：** 同一对象连续状态沿明确t箭头排列，多对象分别成行；侧边同画面表示对照解释可见外观与模拟结构的对应。

**限制及影响范围：**

- 时间箭头给顺序但没有刻度或采样间隔，不能推断等时间间隔、仿真速度或物理精度。
- 图内没有输入条件、机制细节或量化性能，是应用行为输出的局部参考；不能单独当作完整D4。
- 两种对象是动态生成应用中的示例，不自动构成独立能力；斜分对照是表示差异而非方法改动前后实验。

**检查与状态：** `valid`；原图和裁后PNG均已实际查看，分辨率400 dpi，像素尺寸2745×756。

## 尚未覆盖的候选

本轮没有把未确认归一规则的雷达当作核心多指标参考，也没有为凑数提供未经语义核实的覆盖矩阵或单位点阵。D2/D3 的矩阵与雷达规范、D4 的真实过程曲线与单位点阵仍须按实际目标数据选择；上述参考仅覆盖各条声明的组织关系。

元数据、完整来源PDF路径、图像散列与限定用途见 [records.json](records.json)。既有官方归属与URL复用库中manifest及本轮已核查来源记录，未重新核验所有论文结论。
