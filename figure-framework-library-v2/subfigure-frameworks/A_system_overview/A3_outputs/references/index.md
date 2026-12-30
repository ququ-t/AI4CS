# A3 原始参考素材索引

本批有效参考 5 份。PNG 与同名 PDF 是同一参考的两种格式；跨分区副本通过 region_key 关联，不另算独立原始区域。完整分区指能支撑本分区所列表达方案，不代表整图框架或完整 D 类应用。

先读[本分区指南](../guide.md)，再按具体表达任务选择。以下图片保留源论文内容，后续只借鉴组织，不用其文字、数值或结论填充目标论文。

## A3_R01 · LamRA · Figure 1 (b)

- 状态：有效；对应分区 A3；支持范围：完整分区表达参考。
- 文件：[PNG](A3_R01_LamRA_fig1b.png) · [裁切 PDF](A3_R01_LamRA_fig1b.pdf)；400 dpi，1634 × 767 像素。
- 对应 guide 方案：候选方案四：结构化或语言输出摘要；候选方案一：与输入对应的单个输出。
- 原图本来表达：三行请求分别把图像及指令、带修改条件的图像请求、文字问题送入同一候选池与检索/重排服务，右侧保留逐行对应的图像或文字返回；箭头颜色区分请求路线，不编码得分。
- 可借鉴的组织：请求与图像/语言返回沿同一行对应，摘录保留任务条件、共享处理和输出身份。
- 使用限制：这里只借鉴请求条件、接口和返回的对应。区域没有局部量化证据，中央服务的内部机制也未展开；不将它计作完整 D 类应用证据或方法内部实现。右侧雷达未纳入。
- 来源：LamRA: Large Multimodal Model as Your Advanced Retrieval Assistant，CVPR 2025 主会。[官方归属依据](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.html) · [正式 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.pdf)。复用主库已核实归属记录。
- 定位：PDF 第 1 页，Figure 1，子图 (b)。裁切范围：[59, 298, 353, 436]，完整页左上原点、单位 pt。保留原 Fig1(b) 左下整个请求—共同服务—返回区域及(b)标签，排除顶部形成过程和右侧雷达。
- 去重来源键：LamRA-F1-query-service-results；来源类型：existing_teaser。
- 视觉检查：已查看完整原图/相关页及400dpi裁图，边界、文字、箭头和对应关系完整；归档副本与核验裁图SHA256一致。

## A3_R02 · VGGT · Figure 1 完整图

- 状态：有效；对应分区 A3；支持范围：完整分区表达参考。
- 文件：[PNG](A3_R02_VGGT_fig1.png) · [裁切 PDF](A3_R02_VGGT_fig1.pdf)；400 dpi，2762 × 1017 像素。
- 对应 guide 方案：候选方案二：同一对象的互补结果或局部细节。
- 原图本来表达：左侧多张同场景视图共同指向中间三维结果；中间点云与相机位置构成主要输出，右侧按对应视图展示轨迹和深度结果，虚线保留视图/相机对应。图注确认输入为多视图、输出含相机、点图、深度与点轨迹。
- 可借鉴的组织：以主体结果统领多个互补输出，通过相同视图与引线维持局部对应；保留必要输入上下文。
- 使用限制：这是空间对应与多输出组织参考，不是统计散点图或定量深度热图。右侧深度颜色没有带单位色标，不据此读数或确认色值转换；左侧视图排列不自动表示等时间采样。裁图内缺显式输入/输出文字，含义依赖已读图注。
- 来源：VGGT: Visual Geometry Grounded Transformer，CVPR 2025 主会。[官方归属依据](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.html) · [正式 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_VGGT_Visual_Geometry_Grounded_Transformer_CVPR_2025_paper.pdf)。本轮打开官方会议页/保存HTML核对main proceedings及年份。
- 定位：PDF 第 1 页，Figure 1，子图 完整图。裁切范围：[57, 233, 554, 416]，完整页左上原点、单位 pt。保留完整 Fig1 的输入列、箭头、三维主体、相机和右侧对应结果；去除外部图注及正文。
- 去重来源键：VGGT-F1-multiview-outputs；来源类型：new_external。
- 视觉检查：已查看完整原图/相关页及400dpi裁图，边界、文字、箭头和对应关系完整；归档副本与核验裁图SHA256一致。

## A3_R03 · PhysGaussian · Figure 1 完整图

- 状态：有效；对应分区 A3；支持范围：完整分区表达参考。
- 文件：[PNG](A3_R03_PhysGaussian_fig1.png) · [裁切 PDF](A3_R03_PhysGaussian_fig1.pdf)；400 dpi，2745 × 756 像素。
- 对应 guide 方案：候选方案三：行为或状态的短序列；候选方案二：同一对象的互补结果或局部细节。
- 原图本来表达：左侧两行按时间展示不同对象的连续生成状态，下方 t 箭头明确时间方向；右侧同对象用对角分割对齐可见外观与用于模拟的表示。颜色主要为物体外观，画面位置表示时间或表征对应，不是统计量。
- 可借鉴的组织：时间序列与同对象两种表示并置，明确动态输出与表征对应两种关系；不以画面间距推断数值时间。
- 使用限制：序列是定性行为/状态展示，t 没有刻度，不可推断帧间等时长、真实速度或成功率。右侧粒子/外观对照不是误差热图；没有量化证据，不能单独证明完整应用能力。
- 来源：PhysGaussian: Physics-Integrated 3D Gaussians for Generative Dynamics，CVPR 2024 主会。[官方归属依据](https://openaccess.thecvf.com/content/CVPR2024/html/Xie_PhysGaussian_Physics-Integrated_3D_Gaussians_for_Generative_Dynamics_CVPR_2024_paper.html) · [正式 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Xie_PhysGaussian_Physics-Integrated_3D_Gaussians_for_Generative_Dynamics_CVPR_2024_paper.pdf)。本轮打开官方会议页/保存HTML核对main proceedings及年份。
- 定位：PDF 第 1 页，Figure 1，子图 完整图。裁切范围：[49, 213, 543, 349]，完整页左上原点、单位 pt。保留完整 Fig1 两行状态序列、时间箭头和右侧表征对照，排除外部图注及正文。
- 去重来源键：PhysGaussian-F1-temporal-outputs；来源类型：new_external。
- 视觉检查：已查看完整原图/相关页及400dpi裁图，边界、文字、箭头和对应关系完整；归档副本与核验裁图SHA256一致。

## A3_R04 · EfficientSAM · Figure 1 上方输入—处理—输出

- 状态：有效；对应分区 A3；支持范围：完整分区表达参考。
- 文件：[PNG](A3_R04_EfficientSAM_fig1top.png) · [裁切 PDF](A3_R04_EfficientSAM_fig1top.pdf)；400 dpi，1345 × 339 像素。
- 对应 guide 方案：候选方案一：与输入对应的单个输出。
- 原图本来表达：左输入图经中间编码器和解码器指向右侧同场景掩码叠加输出；共同底色把两模块归为主体，方法名和参数说明保留。输出色块区分区域/掩码，不是置信度色阶。
- 可借鉴的组织：保留同场景输入与叠加输出的可辨认对应，中间处理仅作来源上下文；输出本身保持一个清晰主体。
- 使用限制：本条用于同输入对应输出及实例组织，不推断每种掩码颜色的类别，也不把参数标注当精度证据。下方含未明确大小映射的气泡性能区已排除。
- 来源：EfficientSAM: Leveraged Masked Image Pretraining for Efficient Segment Anything，CVPR 2024 主会。[官方归属依据](https://openaccess.thecvf.com/content/CVPR2024/html/Xiong_EfficientSAM_Leveraged_Masked_Image_Pretraining_for_Efficient_Segment_Anything_CVPR_2024_paper.html) · [正式 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Xiong_EfficientSAM_Leveraged_Masked_Image_Pretraining_for_Efficient_Segment_Anything_CVPR_2024_paper.pdf)。复用主库已核实归属记录。
- 定位：PDF 第 1 页，Figure 1，子图 上方输入—处理—输出。裁切范围：[306, 243, 548, 304]，完整页左上原点、单位 pt。保留 Fig1 上排完整输入—处理—输出及方法名，在与下方实验区域之间的分隔线之前裁止。
- 去重来源键：EfficientSAM_fig1_pipeline；来源类型：existing_teaser。
- 视觉检查：已查看完整原图/相关页及400dpi裁图，边界、文字、箭头和对应关系完整；归档副本与核验裁图SHA256一致。

## A3_R05 · Spider2 · Figure 1 完整图

- 状态：有效；对应分区 A3；支持范围：完整分区表达参考。
- 文件：[PNG](A3_R05_Spider2_fig1.png) · [裁切 PDF](A3_R05_Spider2_fig1.pdf)；400 dpi，2223 × 773 像素。
- 对应 guide 方案：候选方案四：结构化或语言输出摘要。
- 原图本来表达：上方自然语言任务与下方环境共同作为条件；环境内将数据库及表结构、文档、代码库分组。右侧模型输出 SQL 片段并与环境交换执行信息，箭头明确调用与反馈。表行列是结构示例，代码颜色是语法强调，不是统计编码。
- 可借鉴的组织：在任务上下文旁呈现带省略说明的结构化输出片段，保持字段、语法和执行接口可追踪；不将其当实验表。
- 使用限制：主要参考输入条件分层及结构化产物的可读摘录。原图是任务定义与工作流说明，不是输出正确性证据；系统图未提供模型内部机制，片段中的数量/省略标记不能移作目标论文事实。
- 来源：Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows，ICLR 2025 主会。[官方归属依据](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) · [正式 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/46c10f6c8ea5aa6f267bcdabcb123f97-Paper-Conference.pdf)。本轮打开官方会议页/保存HTML核对main proceedings及年份。
- 定位：PDF 第 2 页，Figure 1，子图 完整图。裁切范围：[106, 81, 506, 220]，完整页左上原点、单位 pt。保留 PDF 第2页 Fig1 完整任务、工作环境、模型、SQL片段及两向关系；排除页眉、外部图注和正文。
- 去重来源键：Spider2-F1-workflow-context；来源类型：new_external。
- 视觉检查：已查看完整原图/相关页及400dpi裁图，边界、文字、箭头和对应关系完整；归档副本与核验裁图SHA256一致。

## 覆盖与后续缺口

已覆盖同实例输出、互补输出、行为序列、语言与结构化产物。尚未收录带可靠单位色标的连续误差/深度局部放大核心参考；VGGT 的无标尺深度展示不计作该图式完成。
