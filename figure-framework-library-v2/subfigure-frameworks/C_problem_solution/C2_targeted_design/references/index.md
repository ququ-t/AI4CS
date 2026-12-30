# C2 针对性设计：原始参考素材

本区需要把设计动作落在真实作用位置。MLPLearner 支持局部改动前后对照，StarNet 只支持共同路径上的定点选项，CD2VAE 支持与问题标注对应的路径改造。StarNet 不是整张 C 类论证参考。

本目录有 **3 份有效参考**。对应[分区指南](../guide.md)。`full_partition` 表示支持该分区的完整组织职责，不等于完整复现论文方法；`partial_element` 只支持所写明的局部元素，仍需补足其余职责。两类均可是有效参考，但不可混报完整覆盖。

全部 PNG 来自原始完整 PDF 的 400 dpi 渲染裁切；配套 PDF 使用原页内容流与裁切边界，保留原生文字/向量/嵌入图像。未改动原图文字、数字或颜色，未重绘。裁切排除了图外标题、正文和独立图注；必要的图内标签及图例保留。原始图页与每份最终 PNG 均已实际查看。

所有框坐标为 **原完整 PDF 页左上角起算的 `[left, top, right, bottom]`，单位 point（72 pt/in）**；页码从 1 起算。

| 编号 | 来源 | 对应方案 | 范围 | 原图文件 |
|---|---|---|---|---|
| C2-01 | MLPLearner · CVPR 2024 · p1 | 方案 C2-A：局部结构改动前后对照 | `full_partition` | [PNG](C2_01_MLPLearner_fig1_design.png) · [PDF](C2_01_MLPLearner_fig1_design.pdf) |
| C2-02 | StarNet · CVPR 2024 · p1 | 方案 C2-B：共同路径上的定点改造 | `partial_element` | [PNG](C2_02_StarNet_fig1_block.png) · [PDF](C2_02_StarNet_fig1_block.pdf) |
| C2-03 | CD2VAE · ICCV 2025 · p1 | 方案 C2-A；方案 C2-C 的局部问题—动作对应 | `full_partition` | [PNG](C2_03_CD2VAE_fig1_design_context.png) · [PDF](C2_03_CD2VAE_fig1_design_context.pdf) |

相同 `region_key` 代表同一原图区域，跨分区出现时只计一次独立区域。B1/B2 成对保留同一完整方法区域有助于读懂参照与本文角色，不是新增独立素材。

## C2-01 · MLPLearner

**适用情形：**同一局部接口内有明确被替换的操作，且需说明其位置时。

**指南方案：**方案 C2-A：局部结构改动前后对照。范围：`full_partition`。

**原图事实与语义：**左右局部块保留输入和上部FFN结构；下部Self-attention在右侧变为Identical mapping，并以Degenerate改造箭头相连。

**可借鉴的组织方式：**共同局部上下文和接口位置保持可对应，变化点与改造指代明确。

**限制与补充材料：**改造箭头不是左结构执行后接右结构；裁图不含熵诊断和量化结果，不证明数学等价或因果成因。

- 论文：MLP Can Be A Good Transformer Learner。
- 正式会议与年份：CVPR 2024；[官方归属证据](https://openaccess.thecvf.com/content/CVPR2024/html/Lin_MLP_Can_Be_A_Good_Transformer_Learner_CVPR_2024_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Lin_MLP_Can_Be_A_Good_Transformer_Learner_CVPR_2024_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1(b)；`MLPLearner_fig1_design`。
- 原页裁切框：`[228, 238, 378, 383]` pt；PNG `834 × 806` 像素，400 dpi。
- 输出：[PNG](C2_01_MLPLearner_fig1_design.png) · [原生裁切 PDF](C2_01_MLPLearner_fig1_design.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；对应局部结构、残差线、改造箭头和(b)标签完整。

## C2-02 · StarNet

**适用情形：**共同路径仅在一个真实汇合位置改变运算；仍须另备问题材料时。

**指南方案：**方案 C2-B：共同路径上的定点改造。范围：`partial_element`。

**原图事实与语义：**共用Demo block的两支特征在问号位置选择sum或star，外围还有残差旁路；局部选项直接标在汇合处。

**可借鉴的组织方式：**共同路径只画一次，原/新操作在真实作用位置说明；保留分叉和旁路上下文。

**限制与补充材料：**只直接支持共同路径的局部选项，不含具体问题诊断；不能将其普通机制对照自动认定为C类完整论证，也不能把两个选项画成同时执行。

- 论文：Rewrite the Stars。
- 正式会议与年份：CVPR 2024；[官方归属证据](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_Rewrite_the_Stars_CVPR_2024_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Ma_Rewrite_the_Stars_CVPR_2024_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1 left Demo block；`StarNet_fig1_block`。
- 原页裁切框：`[307, 204, 374, 352]` pt；PNG `373 × 823` 像素，400 dpi。
- 输出：[PNG](C2_02_StarNet_fig1_block.png) · [原生裁切 PDF](C2_02_StarNet_fig1_block.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；输入分叉、两支、局部候选、残差旁路和出口完整。

## C2-03 · CD2VAE

**适用情形：**问题状态能落到路径上的表示，设计动作可逐项对应时。

**指南方案：**方案 C2-A；方案 C2-C 的局部问题—动作对应。范围：`full_partition`。

**原图事实与语义：**上排给出全局压缩与高频注入及信息损失/残留标注；下排以主动解耦、针对恢复和可逆融合组织对应的新路径。

**可借鉴的组织方式：**保留同一实例、上下方法路径和问题标注，使设计动作能对应到受影响的表示与输出。

**限制与补充材料：**为保全右下图例，保留整幅Fig1，包括下方诊断/量化；C2参考目标是(a,b)，下方不应填入设计区来冒充机制。原图仅有结构与观测，不独立证明所有因果解释。

- 论文：Decouple to Reconstruct: High Quality UHD Restoration via Active Feature Disentanglement and Reversible Fusion。
- 正式会议与年份：ICCV 2025；[官方归属证据](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Decouple_to_Reconstruct_High_Quality_UHD_Restoration_via_Active_Feature_ICCV_2025_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Liu_Decouple_to_Reconstruct_High_Quality_UHD_Restoration_via_Active_Feature_ICCV_2025_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1(a,b) with shared legend and diagnostic context；`CD2VAE_fig1_design_context`。
- 原页裁切框：`[316, 234, 546, 417]` pt；PNG `1279 × 1017` 像素，400 dpi。
- 输出：[PNG](C2_03_CD2VAE_fig1_design_context.png) · [原生裁切 PDF](C2_03_CD2VAE_fig1_design_context.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；上下方法路径及图例完整，诊断与量化因图例上下文一并保留。

机器可读来源与坐标见 [records.json](records.json)。源数值、模块名称与实现事实仅属于原论文；后续使用组织形式时必须由目标 draft 提供自己的材料。
