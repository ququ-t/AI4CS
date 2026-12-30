# B1 参照方案：原始参考素材

本区负责参照路线。3 份参考均保留完整方法对照区域，并与 B2 使用同一 region_key、同一裁切框。B1 的目标侧分别为 RSD 图左侧、SketchyNet 图上排、MambaOut 图右侧；另一侧是角色对应上下文。

本目录有 **3 份有效参考**。对应[分区指南](../guide.md)。`full_partition` 表示支持该分区的完整组织职责，不等于完整复现论文方法；`partial_element` 只支持所写明的局部元素，仍需补足其余职责。两类均可是有效参考，但不可混报完整覆盖。

全部 PNG 来自原始完整 PDF 的 400 dpi 渲染裁切；配套 PDF 使用原页内容流与裁切边界，保留原生文字/向量/嵌入图像。未改动原图文字、数字或颜色，未重绘。裁切排除了图外标题、正文和独立图注；必要的图内标签及图例保留。原始图页与每份最终 PNG 均已实际查看。

所有框坐标为 **原完整 PDF 页左上角起算的 `[left, top, right, bottom]`，单位 point（72 pt/in）**；页码从 1 起算。

| 编号 | 来源 | 对应方案 | 范围 | 原图文件 |
|---|---|---|---|---|
| B1-01 | RSD · ICCV 2025 · p1 | 方案一：双主体协作与约束 | `full_partition` | [PNG](B1_01_RSD_fig1_methods.png) · [PDF](B1_01_RSD_fig1_methods.pdf) |
| B1-02 | SketchyNet · CVPR 2025 · p1 | 方案二：输入—关键处理—输出链 | `full_partition` | [PNG](B1_02_SketchyNet_fig1_methods.png) · [PDF](B1_02_SketchyNet_fig1_methods.pdf) |
| B1-03 | MambaOut · CVPR 2025 · p1 | 方案三：分支—汇合与共享路径 | `full_partition` | [PNG](B1_03_MambaOut_fig1_methods.png) · [PDF](B1_03_MambaOut_fig1_methods.pdf) |

相同 `region_key` 代表同一原图区域，跨分区出现时只计一次独立区域。B1/B2 成对保留同一完整方法区域有助于读懂参照与本文角色，不是新增独立素材。

## B1-01 · RSD

**适用情形：**参照方法包含两类协作主体及多个显式接口/约束时。

**指南方案：**方案一：双主体协作与约束。范围：`full_partition`。

**原图事实与语义：**左侧OFA参照保留教师/学生、重复投影接口及约束；右侧RSD保留对应主体而更换接口。

**可借鉴的组织方式：**B1目标为左侧路线；保留右侧作为角色对应上下文，供B2配对使用。

**限制与补充材料：**原图局部符号需在目标draft中重新定义；重复接口数量不能机械照搬。两方案不是串联执行。

**配对角色：**见 [B2-01](../../B2_proposed_method/references/index.md)，两目录裁图属于同一 `RSD_fig1_methods`。本条使用哪一侧已在上述组织说明中明确。

- 论文：Cross-Architecture Distillation Made Simple with Redundancy Suppression。
- 正式会议与年份：ICCV 2025；[官方归属证据](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Cross-Architecture_Distillation_Made_Simple_with_Redundancy_Suppression_ICCV_2025_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Zhang_Cross-Architecture_Distillation_Made_Simple_with_Redundancy_Suppression_ICCV_2025_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1 upper method pair；`RSD_fig1_methods`。
- 原页裁切框：`[316, 211, 556, 287]` pt；PNG `1334 × 423` 像素，400 dpi。
- 输出：[PNG](B1_01_RSD_fig1_methods.png) · [原生裁切 PDF](B1_01_RSD_fig1_methods.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；两方案主体、输入、投影/AAD、约束和方案标签完整。

## B1-02 · SketchyNet

**适用情形：**参照可用输入—处理—任务出口的短链解释时。

**指南方案：**方案二：输入—关键处理—输出链。范围：`full_partition`。

**原图事实与语义：**上排参照使用高分辨率素描进入大模型完成检索，下排方法从矢量素描经画布选择和低分辨率表示进入小模型。

**可借鉴的组织方式：**B1取上排输入—处理—检索输出链；下排保留作为B2的对应上下文。

**限制与补充材料：**输入表示和分辨率并不完全相同；不得写成全部输入条件保持不变。保留模型和末端Retrieval标签。

**配对角色：**见 [B2-02](../../B2_proposed_method/references/index.md)，两目录裁图属于同一 `SketchyNet_fig1_methods`。本条使用哪一侧已在上述组织说明中明确。

- 论文：Sketch Down the FLOPs: Towards Efficient Networks for Human Sketch。
- 正式会议与年份：CVPR 2025；[官方归属证据](https://openaccess.thecvf.com/content/CVPR2025/html/Sain_Sketch_Down_the_FLOPs_Towards_Efficient_Networks_for_Human_Sketch_CVPR_2025_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Sain_Sketch_Down_the_FLOPs_Towards_Efficient_Networks_for_Human_Sketch_CVPR_2025_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1 right method pair；`SketchyNet_fig1_methods`。
- 原页裁切框：`[452, 229, 555, 335]` pt；PNG `573 × 590` 像素，400 dpi。
- 输出：[PNG](B1_02_SketchyNet_fig1_methods.png) · [原生裁切 PDF](B1_02_SketchyNet_fig1_methods.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；下缘已扩展到335 pt，完整保留Canvas-size selector及两路线出口。

## B1-03 · MambaOut

**适用情形：**参照的分支、门控、汇合需与本文逐点对应时。

**指南方案：**方案三：分支—汇合与共享路径。范围：`full_partition`。

**原图事实与语义：**右侧Mamba block在门控分支中包含SSM，左侧Gated CNN block保留可对应的分叉、卷积、激活和合流关系。

**可借鉴的组织方式：**B1目标为右侧参照；按入口、支路职责、合流与出口和B2建立对应。

**限制与补充材料：**原图左右顺序是本文在左参照在右，与B主框默认顺序相反；仅借角色关系。图注说明省略Normalization和shortcut，不得认为这些结构不存在。

**配对角色：**见 [B2-03](../../B2_proposed_method/references/index.md)，两目录裁图属于同一 `MambaOut_fig1_methods`。本条使用哪一侧已在上述组织说明中明确。

- 论文：MambaOut: Do We Really Need Mamba for Vision?。
- 正式会议与年份：CVPR 2025；[官方归属证据](https://openaccess.thecvf.com/content/CVPR2025/html/Yu_MambaOut_Do_We_Really_Need_Mamba_for_Vision_CVPR_2025_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Yu_MambaOut_Do_We_Really_Need_Mamba_for_Vision_CVPR_2025_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1(a)；`MambaOut_fig1_methods`。
- 原页裁切框：`[57, 227, 318, 432]` pt；PNG `1451 × 1139` 像素，400 dpi。
- 输出：[PNG](B1_03_MambaOut_fig1_methods.png) · [原生裁切 PDF](B1_03_MambaOut_fig1_methods.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；两结构分叉、支路、合流、出口和名称完整。

机器可读来源与坐标见 [records.json](records.json)。源数值、模块名称与实现事实仅属于原论文；后续使用组织形式时必须由目标 draft 提供自己的材料。
