# A1 原始参考素材索引

本批有效参考 4 份。PNG 与同名 PDF 是同一参考的两种格式；跨分区副本通过 region_key 关联，不另算独立原始区域。完整分区指能支撑本分区所列表达方案，不代表整图框架或完整 D 类应用。

先读[本分区指南](../guide.md)，再按具体表达任务选择。以下图片保留源论文内容，后续只借鉴组织，不用其文字、数值或结论填充目标论文。

## A1_R01 · LamRA · Figure 1 (b)

- 状态：有效；对应分区 A1；支持范围：完整分区表达参考。
- 文件：[PNG](A1_R01_LamRA_fig1b.png) · [裁切 PDF](A1_R01_LamRA_fig1b.pdf)；400 dpi，1634 × 767 像素。
- 对应 guide 方案：候选方案一：单个代表性输入与最小任务说明；候选方案二：共同输入束与条件说明。
- 原图本来表达：三行请求分别把图像及指令、带修改条件的图像请求、文字问题送入同一候选池与检索/重排服务，右侧保留逐行对应的图像或文字返回；箭头颜色区分请求路线，不编码得分。
- 可借鉴的组织：任务指令与输入对象同组；组合请求保留条件身份；通过保留服务与返回上下文让输入角色可追踪。
- 使用限制：这里只借鉴请求条件、接口和返回的对应。区域没有局部量化证据，中央服务的内部机制也未展开；不将它计作完整 D 类应用证据或方法内部实现。右侧雷达未纳入。
- 来源：LamRA: Large Multimodal Model as Your Advanced Retrieval Assistant，CVPR 2025 主会。[官方归属依据](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.html) · [正式 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.pdf)。复用主库已核实归属记录。
- 定位：PDF 第 1 页，Figure 1，子图 (b)。裁切范围：[59, 298, 353, 436]，完整页左上原点、单位 pt。保留原 Fig1(b) 左下整个请求—共同服务—返回区域及(b)标签，排除顶部形成过程和右侧雷达。
- 去重来源键：LamRA-F1-query-service-results；来源类型：existing_teaser。
- 视觉检查：已查看完整原图/相关页及400dpi裁图，边界、文字、箭头和对应关系完整；归档副本与核验裁图SHA256一致。

## A1_R02 · VGGT · Figure 1 完整图

- 状态：有效；对应分区 A1；支持范围：局部要素参考。
- 文件：[PNG](A1_R02_VGGT_fig1.png) · [裁切 PDF](A1_R02_VGGT_fig1.pdf)；400 dpi，2762 × 1017 像素。
- 对应 guide 方案：候选方案二：共同输入束与条件说明。
- 原图本来表达：左侧多张同场景视图共同指向中间三维结果；中间点云与相机位置构成主要输出，右侧按对应视图展示轨迹和深度结果，虚线保留视图/相机对应。图注确认输入为多视图、输出含相机、点图、深度与点轨迹。
- 可借鉴的组织：将同次处理的多个视图作为一个输入集合，保留共同去向与对应产物；不是孤立的一张主题照片。
- 使用限制：这是空间对应与多输出组织参考，不是统计散点图或定量深度热图。右侧深度颜色没有带单位色标，不据此读数或确认色值转换；左侧视图排列不自动表示等时间采样。裁图内缺显式输入/输出文字，含义依赖已读图注。
- 来源：VGGT: Visual Geometry Grounded Transformer，CVPR 2025 主会。[官方归属依据](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.html) · [正式 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.pdf)。本轮打开官方会议页/保存HTML核对main proceedings及年份。
- 定位：PDF 第 1 页，Figure 1，子图 完整图。裁切范围：[57, 233, 554, 416]，完整页左上原点、单位 pt。保留完整 Fig1 的输入列、箭头、三维主体、相机和右侧对应结果；去除外部图注及正文。
- 去重来源键：VGGT-F1-multiview-outputs；来源类型：new_external。
- 视觉检查：已查看完整原图/相关页及400dpi裁图，边界、文字、箭头和对应关系完整；归档副本与核验裁图SHA256一致。

## A1_R03 · Spider2 · Figure 1 完整图

- 状态：有效；对应分区 A1；支持范围：完整分区表达参考。
- 文件：[PNG](A1_R03_Spider2_fig1.png) · [裁切 PDF](A1_R03_Spider2_fig1.pdf)；400 dpi，2223 × 773 像素。
- 对应 guide 方案：候选方案三：结构化输入片段与任务边界；候选方案二：共同输入束与条件说明。
- 原图本来表达：上方自然语言任务与下方环境共同作为条件；环境内将数据库及表结构、文档、代码库分组。右侧模型输出 SQL 片段并与环境交换执行信息，箭头明确调用与反馈。表行列是结构示例，代码颜色是语法强调，不是统计编码。
- 可借鉴的组织：用任务请求统领数据库结构、文档和代码环境，按角色分组必要条件；保留表与文件片段而非装饰图标集合。
- 使用限制：主要参考输入条件分层及结构化产物的可读摘录。原图是任务定义与工作流说明，不是输出正确性证据；系统图未提供模型内部机制，片段中的数量/省略标记不能移作目标论文事实。
- 来源：Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows，ICLR 2025 主会。[官方归属依据](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) · [正式 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/46c10f6c8ea5aa6f267bcdabcb123f97-Paper-Conference.pdf)。本轮打开官方会议页/保存HTML核对main proceedings及年份。
- 定位：PDF 第 2 页，Figure 1，子图 完整图。裁切范围：[106, 81, 506, 220]，完整页左上原点、单位 pt。保留 PDF 第2页 Fig1 完整任务、工作环境、模型、SQL片段及两向关系；排除页眉、外部图注和正文。
- 去重来源键：Spider2-F1-workflow-context；来源类型：new_external。
- 视觉检查：已查看完整原图/相关页及400dpi裁图，边界、文字、箭头和对应关系完整；归档副本与核验裁图SHA256一致。

## A1_R04 · UniDD · Figure 1 (a)

- 状态：有效；对应分区 A1；支持范围：完整分区表达参考。
- 文件：[PNG](A1_R04_UniDD_fig1a.png) · [裁切 PDF](A1_R04_UniDD_fig1a.pdf)；400 dpi，1623 × 923 像素。
- 对应 guide 方案：候选方案二：共同输入束与条件说明。
- 原图本来表达：上方将真实图像集合与不同任务标签分开成组，噪声初始化从旁进入共同处理；下方按对应任务分组展示产物。颜色沿条件与产物的对应关系延续，箭头表示条件进入和生成输出，位置不是统计坐标。
- 可借鉴的组织：区分内容输入、任务条件和初始化，多个条件沿颜色/箭头对应到产物；适用时解释这些是否为离线/训练输入。
- 使用限制：此处输入包含数据集构建/训练条件，不应误当所有系统运行时的用户输入。共享主体只是概括名称，不是内部机制参考；右侧雷达不纳入，不确认其尺度或效果。
- 来源：Towards Universal Dataset Distillation via Task-Driven Diffusion，CVPR 2025 主会。[官方归属依据](https://openaccess.thecvf.com/content/CVPR2025/html/Qi_Towards_Universal_Dataset_Distillation_via_Task-Driven_Diffusion_CVPR_2025_paper.html) · [正式 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Qi_Towards_Universal_Dataset_Distillation_via_Task-Driven_Diffusion_CVPR_2025_paper.pdf)。复用主库已核实归属记录。
- 定位：PDF 第 1 页，Figure 1，子图 (a)。裁切范围：[75, 214, 367, 380]，完整页左上原点、单位 pt。保留 Fig1(a) 左侧输入/任务标签—共用处理—分组输出及(a)标题，完整保留上下箭头；排除右侧量化雷达。
- 去重来源键：UniDD-F1-task-input-output；来源类型：existing_teaser。
- 视觉检查：已查看完整原图/相关页及400dpi裁图，边界、文字、箭头和对应关系完整；归档副本与核验裁图SHA256一致。

## 覆盖与后续缺口

已覆盖任务/实例、输入组合及结构化条件。VGGT 缺显式输入标签，故限定局部组织用途；当前未另收只含单张照片的条目。真实可选输入状态或缺失输入的完整示意可在后续有需要时补充。
