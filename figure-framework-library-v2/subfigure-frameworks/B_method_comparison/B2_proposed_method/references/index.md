# B2 本文方案：原始参考素材

本区负责本文路线。3 份参考均保留完整方法对照区域，并与 B1 使用同一 region_key、同一裁切框。B2 的目标侧分别为 RSD 图右侧、SketchyNet 图下排、MambaOut 图左侧；不要把物理左右顺序误当成固定角色。

本目录有 **3 份有效参考**。对应[分区指南](../guide.md)。`full_partition` 表示支持该分区的完整组织职责，不等于完整复现论文方法；`partial_element` 只支持所写明的局部元素，仍需补足其余职责。两类均可是有效参考，但不可混报完整覆盖。

全部 PNG 来自原始完整 PDF 的 400 dpi 渲染裁切；配套 PDF 使用原页内容流与裁切边界，保留原生文字/向量/嵌入图像。未改动原图文字、数字或颜色，未重绘。裁切排除了图外标题、正文和独立图注；必要的图内标签及图例保留。原始图页与每份最终 PNG 均已实际查看。

所有框坐标为 **原完整 PDF 页左上角起算的 `[left, top, right, bottom]`，单位 point（72 pt/in）**；页码从 1 起算。

| 编号 | 来源 | 对应方案 | 范围 | 原图文件 |
|---|---|---|---|---|
| B2-01 | RSD · ICCV 2025 · p1 | 方案一：保留主体职责，改变接口或约束 | `full_partition` | [PNG](B2_01_RSD_fig1_methods.png) · [PDF](B2_01_RSD_fig1_methods.pdf) |
| B2-02 | SketchyNet · CVPR 2025 · p1 | 方案二：在同一任务链中呈现处理路线变化 | `full_partition` | [PNG](B2_02_SketchyNet_fig1_methods.png) · [PDF](B2_02_SketchyNet_fig1_methods.pdf) |
| B2-03 | MambaOut · CVPR 2025 · p1 | 方案三：呈现分支共享、合流或路径重排 | `full_partition` | [PNG](B2_03_MambaOut_fig1_methods.png) · [PDF](B2_03_MambaOut_fig1_methods.pdf) |

相同 `region_key` 代表同一原图区域，跨分区出现时只计一次独立区域。B1/B2 成对保留同一完整方法区域有助于读懂参照与本文角色，不是新增独立素材。

## B2-01 · RSD

**适用情形：**共同主体职责保持，但接口或约束发生具体变化时。

**指南方案：**方案一：保留主体职责，改变接口或约束。范围：`full_partition`。

**原图事实与语义：**右侧RSD在教师与学生之间呈现AAD及目标，左侧OFA提供多接口参照。

**可借鉴的组织方式：**B2目标为右侧路线；共同输入和主体职责与B1对应，变化紧邻真实作用点。

**限制与补充材料：**两套方案的图不能独立证明单个接口的因果效果；此裁片不含性能实验。

**配对角色：**见 [B1-01](../../B1_reference_method/references/index.md)，两目录裁图属于同一 `RSD_fig1_methods`。本条使用哪一侧已在上述组织说明中明确。

- 论文：Cross-Architecture Distillation Made Simple with Redundancy Suppression。
- 正式会议与年份：ICCV 2025；[官方归属证据](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Cross-Architecture_Distillation_Made_Simple_with_Redundancy_Suppression_ICCV_2025_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Zhang_Cross-Architecture_Distillation_Made_Simple_with_Redundancy_Suppression_ICCV_2025_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1 upper method pair；`RSD_fig1_methods`。
- 原页裁切框：`[316, 211, 556, 287]` pt；PNG `1334 × 423` 像素，400 dpi。
- 输出：[PNG](B2_01_RSD_fig1_methods.png) · [原生裁切 PDF](B2_01_RSD_fig1_methods.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；两方案主体、输入、投影/AAD、约束和方案标签完整。

## B2-02 · SketchyNet

**适用情形：**同一任务目标下改变表示、选择步骤和处理资源时。

**指南方案：**方案二：在同一任务链中呈现处理路线变化。范围：`full_partition`。

**原图事实与语义：**下排在与上排相同检索目标下加入Canvas-size selector，改变表示和处理模型。

**可借鉴的组织方式：**B2取下排；使新增选择步骤、中间对象与末端任务在一条可追踪路线内组织。

**限制与补充材料：**原图示意不能说明选择策略的全部实现；具体候选数和尺度来自论文，不是模板要求。

**配对角色：**见 [B1-02](../../B1_reference_method/references/index.md)，两目录裁图属于同一 `SketchyNet_fig1_methods`。本条使用哪一侧已在上述组织说明中明确。

- 论文：Sketch Down the FLOPs: Towards Efficient Networks for Human Sketch。
- 正式会议与年份：CVPR 2025；[官方归属证据](https://openaccess.thecvf.com/content/CVPR2025/html/Sain_Sketch_Down_the_FLOPs_Towards_Efficient_Networks_for_Human_Sketch_CVPR_2025_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Sain_Sketch_Down_the_FLOPs_Towards_Efficient_Networks_for_Human_Sketch_CVPR_2025_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1 right method pair；`SketchyNet_fig1_methods`。
- 原页裁切框：`[452, 229, 555, 335]` pt；PNG `573 × 590` 像素，400 dpi。
- 输出：[PNG](B2_02_SketchyNet_fig1_methods.png) · [原生裁切 PDF](B2_02_SketchyNet_fig1_methods.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；下缘已扩展到335 pt，完整保留Canvas-size selector及两路线出口。

## B2-03 · MambaOut

**适用情形：**局部操作删除后仍能沿共同分叉和汇合锚点追踪变化时。

**指南方案：**方案三：呈现分支共享、合流或路径重排。范围：`full_partition`。

**原图事实与语义：**左侧Gated CNN block相较右侧Mamba block省去SSM，门控合流仍可对应。

**可借鉴的组织方式：**B2目标为左侧本文模块；以保留的分支锚点定位删除操作，支路数无需为对称而改造。

**限制与补充材料：**本图支持删除SSM后的分支对应，不直接支持任意参数共享或路由重排；省略的Normalization/shortcut不是被该设计删除。

**配对角色：**见 [B1-03](../../B1_reference_method/references/index.md)，两目录裁图属于同一 `MambaOut_fig1_methods`。本条使用哪一侧已在上述组织说明中明确。

- 论文：MambaOut: Do We Really Need Mamba for Vision?。
- 正式会议与年份：CVPR 2025；[官方归属证据](https://openaccess.thecvf.com/content/CVPR2025/html/Yu_MambaOut_Do_We_Really_Need_Mamba_for_Vision_CVPR_2025_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Yu_MambaOut_Do_We_Really_Need_Mamba_for_Vision_CVPR_2025_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1(a)；`MambaOut_fig1_methods`。
- 原页裁切框：`[57, 227, 318, 432]` pt；PNG `1451 × 1139` 像素，400 dpi。
- 输出：[PNG](B2_03_MambaOut_fig1_methods.png) · [原生裁切 PDF](B2_03_MambaOut_fig1_methods.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；两结构分叉、支路、合流、出口和名称完整。

机器可读来源与坐标见 [records.json](records.json)。源数值、模块名称与实现事实仅属于原论文；后续使用组织形式时必须由目标 draft 提供自己的材料。
