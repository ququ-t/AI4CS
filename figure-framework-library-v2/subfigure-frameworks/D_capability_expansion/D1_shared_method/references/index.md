# D1 共享方法：原始参考素材

本区需要交代可以被多个应用调用的方法基础。前两份只能支持共享基础/接口组织的局部表达；LamRA Fig2 和 UniDD Fig3 提供更完整的方法组成。共同框名不等于所有分支共享同一参数实例。

本目录有 **4 份有效参考**。对应[分区指南](../guide.md)。`full_partition` 表示支持该分区的完整组织职责，不等于完整复现论文方法；`partial_element` 只支持所写明的局部元素，仍需补足其余职责。两类均可是有效参考，但不可混报完整覆盖。

全部 PNG 来自原始完整 PDF 的 400 dpi 渲染裁切；配套 PDF 使用原页内容流与裁切边界，保留原生文字/向量/嵌入图像。未改动原图文字、数字或颜色，未重绘。裁切排除了图外标题、正文和独立图注；必要的图内标签及图例保留。原始图页与每份最终 PNG 均已实际查看。

所有框坐标为 **原完整 PDF 页左上角起算的 `[left, top, right, bottom]`，单位 point（72 pt/in）**；页码从 1 起算。

| 编号 | 来源 | 对应方案 | 范围 | 原图文件 |
|---|---|---|---|---|
| D1-01 | SpatioLM · ICML 2026 · p1 | 方案一：输入接口—共享核心—复用出口 | `partial_element` | [PNG](D1_01_SpatioLM_fig1_shared.png) · [PDF](D1_01_SpatioLM_fig1_shared.pdf) |
| D1-02 | LamRA · CVPR 2025 · p1 | 方案二：多个调用入口共用一个服务核心 | `partial_element` | [PNG](D1_02_LamRA_fig1_service.png) · [PDF](D1_02_LamRA_fig1_service.pdf) |
| D1-03 | LamRA · CVPR 2025 · p3 | 方案一：输入接口—共享核心—复用出口 | `full_partition` | [PNG](D1_03_LamRA_fig2_framework.png) · [PDF](D1_03_LamRA_fig2_framework.pdf) |
| D1-04 | UniDD · CVPR 2025 · p4 | 方案三：形成条件与运行共享核心分层 | `full_partition` | [PNG](D1_04_UniDD_fig3_framework.png) · [PDF](D1_04_UniDD_fig3_framework.pdf) |

相同 `region_key` 代表同一原图区域，跨分区出现时只计一次独立区域。B1/B2 成对保留同一完整方法区域有助于读懂参照与本文角色，不是新增独立素材。

## D1-01 · SpatioLM

**适用情形：**需要在共享方法入口区区分数据背景、输入模态和模型组成时。

**指南方案：**方案一：输入接口—共享核心—复用出口。范围：`partial_element`。

**原图事实与语义：**左列上部为数据来源和规模，下部为视觉模块与语言模型、图像/视频/文本输入符号。

**可借鉴的组织方式：**区分资料背景与运行输入，把共享主体组成和输入形式组织在同一基础区。

**限制与补充材料：**内部连线和复用出口并未完整展开；仅作为组成与背景组织参考，不能据此补出参数共享、训练流程或所有应用相同配置。

- 论文：SpatioLM: Towards General Physical Spatial Intelligence in Vision-Language Models。
- 正式会议与年份：ICML 2026；[官方归属证据](https://proceedings.mlr.press/v306/wu26bi.html)。
- [官方原 PDF](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wu26bi/wu26bi.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1 left Data & Model region；`SpatioLM_fig1_shared`。
- 原页裁切框：`[54, 172, 225, 376]` pt；PNG `950 × 1134` 像素，400 dpi。
- 输出：[PNG](D1_01_SpatioLM_fig1_shared.png) · [原生裁切 PDF](D1_01_SpatioLM_fig1_shared.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；完整左列背景与模型区域保留，未将未展开关系补画。

## D1-02 · LamRA

**适用情形：**多个应用请求通过同一服务接口并返回对应产物时。

**指南方案：**方案二：多个调用入口共用一个服务核心。范围：`partial_element`。

**原图事实与语义：**多组图像、图文修改或文本请求共用候选池和LamRA服务，并返回相应图像或段落。

**可借鉴的组织方式：**共用服务只画一次，各请求与返回保持成对关系；同一资源与应用入口分开。

**限制与补充材料：**检索与重排序内部细节在此图高度概括；保留案例仅用于接口语义，不能把这些完整案例都搬进D1。不同功能的实际参数共享需读目标稿件。

- 论文：LamRA: Large Multimodal Model as Your Advanced Retrieval Assistant。
- 正式会议与年份：CVPR 2025；[官方归属证据](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.pdf)。
- 页码 / 图号 / 区域：第 1 页，Figure 1(b)；`LamRA-F1-query-service-results`。
- 原页裁切框：`[59, 298, 353, 436]` pt；PNG `1635 × 768` 像素，400 dpi。
- 输出：[PNG](D1_02_LamRA_fig1_service.png) · [原生裁切 PDF](D1_02_LamRA_fig1_service.pdf)。
- 来源类型：`existing_teaser`，已有 teaser 对应论文的完整 PDF 原区域。
- 状态：`valid`；视觉复核：原始整页与最终裁图均已查看；下方请求、候选池、服务、返回产物及(b)标签完整。

## D1-03 · LamRA

**适用情形：**需要展开输入角色、核心组件及可被调用的检索/排序功能时。

**指南方案：**方案一：输入接口—共享核心—复用出口。范围：`full_partition`。

**原图事实与语义：**上部LamRA-Ret将图像、指令、文本和总结提示送入LMM获得embedding并用对比学习训练；下部LamRA-Rank展示listwise和pointwise重排序。

**可借鉴的组织方式：**明确不同输入角色、共同主体、输出表示和可调用功能，在同一方法区组织训练条件与服务接口。

**限制与补充材料：**Ret与Rank是不同组件，不能据共同LMM名称认定同一参数实例；图内pre-training/instruction tuning属于训练说明，下部两方式不是串行阶段。

- 论文：LamRA: Large Multimodal Model as Your Advanced Retrieval Assistant。
- 正式会议与年份：CVPR 2025；[官方归属证据](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.pdf)。
- 页码 / 图号 / 区域：第 3 页，Figure 2；`LamRA_fig2_framework`。
- 原页裁切框：`[58, 72, 554, 338]` pt；PNG `2756 × 1478` 像素，400 dpi。
- 输出：[PNG](D1_03_LamRA_fig2_framework.png) · [原生裁切 PDF](D1_03_LamRA_fig2_framework.pdf)。
- 来源类型：`new_external`，本轮新取得的正文方法区域（论文此前已有 teaser）。
- 状态：`valid`；视觉复核：原始第3页与最终裁图均已查看；Fig2两行方法及输入角色、目标、训练条件完整。

## D1-04 · UniDD

**适用情形：**方法形成的产物成为运行条件，需区分离线形成与运行机制时。

**指南方案：**方案三：形成条件与运行共享核心分层。范围：`full_partition`。

**原图事实与语义：**Stage I从真实多任务数据获得代理模型、标签与上下文；Stage II用这些条件引导扩散；下方噪声到合成图的总链及放大图保持对应。

**可借鉴的组织方式：**把离线形成产物与运行条件分开，通过真实产物传递连接共享处理；放大局部解释共用核心内部机制。

**限制与补充材料：**各任务代理并非同一个参数实例；stage是方法形成/采样的职责划分，不是每个请求必须重新训练。下方refine和放大连线语义不同，不得混为普通时间箭头。

- 论文：Towards Universal Dataset Distillation via Task-Driven Diffusion。
- 正式会议与年份：CVPR 2025；[官方归属证据](https://openaccess.thecvf.com/content/CVPR2025/html/Qi_Towards_Universal_Dataset_Distillation_via_Task-Driven_Diffusion_CVPR_2025_paper.html)。
- [官方原 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Qi_Towards_Universal_Dataset_Distillation_via_Task-Driven_Diffusion_CVPR_2025_paper.pdf)。
- 页码 / 图号 / 区域：第 4 页，Figure 3；`UniDD_fig3_framework`。
- 原页裁切框：`[58, 70, 554, 300]` pt；PNG `2756 × 1279` 像素，400 dpi。
- 输出：[PNG](D1_04_UniDD_fig3_framework.png) · [原生裁切 PDF](D1_04_UniDD_fig3_framework.pdf)。
- 来源类型：`new_external`，本轮新取得的正文方法区域（论文此前已有 teaser）。
- 状态：`valid`；视觉复核：原始第4页与最终裁图均已查看；两阶段、条件传递、生成总链及局部解释图完整。

机器可读来源与坐标见 [records.json](records.json)。源数值、模块名称与实现事实仅属于原论文；后续使用组织形式时必须由目标 draft 提供自己的材料。
