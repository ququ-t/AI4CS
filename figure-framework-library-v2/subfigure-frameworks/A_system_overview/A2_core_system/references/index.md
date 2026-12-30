# A2 核心系统：原始参考素材

本区需要说明主要组成及真实关系。4 份参考分别覆盖短串行链、并行交互、外部监督协作与容纳边界/资源互联；不要为统一视觉样式把它们都改成时间流水线。

本目录有 **4 份有效参考**。对应[分区指南](../guide.md)。`full_partition` 表示支持该分区的完整组织职责，不等于完整复现论文方法；`partial_element` 只支持所写明的局部元素，仍需补足其余职责。两类均可是有效参考，但不可混报完整覆盖。

全部 PNG 来自原始完整 PDF 的 400 dpi 渲染裁切；配套 PDF 使用原页内容流与裁切边界，保留原生文字/向量/嵌入图像。未改动原图文字、数字或颜色，未重绘。裁切排除了图外标题、正文和独立图注；必要的图内标签及图例保留。原始图页与每份最终 PNG 均已实际查看。

所有框坐标为 **原完整 PDF 页左上角起算的 `[left, top, right, bottom]`，单位 point（72 pt/in）**；页码从 1 起算。

| 编号 | 来源 | 对应方案 | 范围 | 原图文件 |
|---|---|---|---|---|
| A2-01 | EfficientSAM · CVPR 2024 · p1 | 候选方案一：串行功能链 | `full_partition` | [PNG](A2_01_EfficientSAM_fig1_pipeline.png) · [PDF](A2_01_EfficientSAM_fig1_pipeline.pdf) |
| A2-02 | BiMTPD · CVPR 2024 · p1 | 候选方案二：并行功能与交互 | `full_partition` | [PNG](A2_02_BiMTPD_fig1_architecture.png) · [PDF](A2_02_BiMTPD_fig1_architecture.pdf) |
| A2-03 | REPA · ICLR 2025 · p1 | 候选方案三：主体与外部监督协作 | `full_partition` | [PNG](A2_03_REPA_fig1_training.png) · [PDF](A2_03_REPA_fig1_training.pdf) |
| A2-04 | TerabyteScale · VLDB 2026 · p1 | 候选方案四：容纳边界与资源互联 | `full_partition` | [PNG](A2_04_TerabyteScale_fig1_architecture.png) · [PDF](A2_04_TerabyteScale_fig1_architecture.pdf) |

相同 `region_key` 代表同一原图区域，跨分区出现时只计一次独立区域。B1/B2 成对保留同一完整方法区域有助于读懂参照与本文角色，不是新增独立素材。

## A2-01 · EfficientSAM

**适用情形：**核心只需少数连续关键转换，并有明确输入与输出对应时。

**指南方案：**候选方案一：串行功能链。范围：`full_partition`。

**原图事实与语义：**输入场景经SAMI预训练编码器及Masked Decoder得到同场景区域输出，方法名及参数标注位于主链附近。

**可借鉴的组织方式：**保留输入—关键转换—对应输出的短链，多个内部功能共属一个系统区。

**限制与补充材料：**仅展示执行概览，预训练过程未展开；参数标签是原论文事实，不能作为目标配置。保留两端实例用于接口上下文。

- 论文：EfficientSAM: Leveraged Masked Image Pretraining for Efficient Segment Anything。
- 正式会议与年份：CVPR 2024；[官方归属证据](https://openaccess.thecvf.com/content/CVPR2024/html/Xiong_EfficientSAM_Leveraged_Masked_Image_Pretraining_for_Efficient_Segment_Anything_CVPR_2024_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Xiong_EfficientSAM_Leveraged_Masked_Image_Pretraining_for_Efficient_Segment_Anything_CVPR_2024_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1 upper pipeline；`EfficientSAM_fig1_pipeline`。
- 原页裁切框：`[306, 243, 548, 304]` pt；PNG `1345 × 339` 像素，400 dpi。
- 输出：[PNG](A2_01_EfficientSAM_fig1_pipeline.png) · [原生裁切 PDF](A2_01_EfficientSAM_fig1_pipeline.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；输入、两模块、输出、参数标签及方法名完整。

## A2-02 · BiMTPD

**适用情形：**多个功能分支在可对齐层级交换信息时。

**指南方案：**候选方案二：并行功能与交互。范围：`full_partition`。

**原图事实与语义：**两条层级分支分别通向深度估计与语义分割，跨任务模块在对应层交互，右旁图例说明三类二值组件。

**可借鉴的组织方式：**在同一层级对齐分支并明确跨支连接；将组件图例留在方法区内。

**限制与补充材料：**没有显式输入实例；跨支双向箭头是协作，不是旧新方案对照，也不自动给出每个方向实现细节。

- 论文：Efficient Multitask Dense Predictor via Binarization。
- 正式会议与年份：CVPR 2024；[官方归属证据](https://openaccess.thecvf.com/content/CVPR2024/html/Shang_Efficient_Multitask_Dense_Predictor_via_Binarization_CVPR_2024_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Shang_Efficient_Multitask_Dense_Predictor_via_Binarization_CVPR_2024_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1 left architecture and legend；`BiMTPD_fig1_architecture`。
- 原页裁切框：`[306, 213, 435, 316]` pt；PNG `717 × 573` 像素，400 dpi。
- 输出：[PNG](A2_02_BiMTPD_fig1_architecture.png) · [原生裁切 PDF](A2_02_BiMTPD_fig1_architecture.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；并行分支、横向交互、末端任务标签及三项图例完整。

## A2-03 · REPA

**适用情形：**主体依赖外部表示或监督，且监督作用点需要显示时。

**指南方案：**候选方案三：主体与外部监督协作。范围：`full_partition`。

**原图事实与语义：**预训练视觉编码器输出与扩散主干经MLP的表示在对齐目标处相遇，主体另有去噪目标，底部两种输入分别进入相应分支。

**可借鉴的组织方式：**以主体与外部监督并置，保留监督作用位置和独立训练目标，避免把资源串成执行流水线。

**限制与补充材料：**图中未完整标出固定/更新状态；输入和目标属于训练，不能当成推理系统的实际产物。

- 论文：Representation Alignment for Generation: Training Diffusion Transformers Is Easier Than You Think。
- 正式会议与年份：ICLR 2025；[官方归属证据](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d9e42b4d7163931f3689d6d6fbaa11d0-Abstract-Conference.html)。
- [官方原 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/d9e42b4d7163931f3689d6d6fbaa11d0-Paper-Conference.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1 left training mechanism；`REPA_fig1_training`。
- 原页裁切框：`[142, 445, 293, 569]` pt；PNG `840 × 690` 像素，400 dpi。
- 输出：[PNG](A2_03_REPA_fig1_training.png) · [原生裁切 PDF](A2_03_REPA_fig1_training.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；两类输入、主干、外部编码器、MLP及两类目标完整。

## A2-04 · TerabyteScale

**适用情形：**系统的关键贡献是部署归属、资源边界或不同互联关系时。

**指南方案：**候选方案四：容纳边界与资源互联。范围：`full_partition`。

**原图事实与语义：**多GPU位于同一机器边界，图中区分高速节点内互联、高带宽网络和外侧Ethernet NIC。

**可借鉴的组织方式：**用容纳边界表达归属，用不同互联关系表达协作，静态拓扑不强改为时间流程。

**限制与补充材料：**设备数量与互联名称属于源配置；原图并未给出查询执行完整步骤。保留(a)标签但不包含旁侧时间柱图。

- 论文：Terabyte-Scale Analytics in the Blink of an Eye。
- 正式会议与年份：VLDB 2026；[官方归属证据](https://vldb.org/2026/program.html)。
- [官方原 PDF](https://www.vldb.org/pvldb/vol19/p141-sen.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1(a)；`TerabyteScale_fig1_architecture`。
- 原页裁切框：`[335, 198.5, 479, 299.5]` pt；PNG `801 × 562` 像素，400 dpi。
- 输出：[PNG](A2_04_TerabyteScale_fig1_architecture.png) · [原生裁切 PDF](A2_04_TerabyteScale_fig1_architecture.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；机器边界、设备、互联、NIC及子图标签完整。

按 VLDB 2026 会议归属记录；PVLDB 卷期出版时间与会议年份不同。

机器可读来源与坐标见 [records.json](records.json)。源数值、模块名称与实现事实仅属于原论文；后续使用组织形式时必须由目标 draft 提供自己的材料。
