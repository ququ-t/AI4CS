# C3 分区绘图参考索引

本区收录 4 份已核验参考。只借鉴组织、变量映射和比较关系，原论文的数据、结论、模型名称不成为目标 draft 的要求。`partial_element` 明确只覆盖局部图式；不表示整张照搬即可完成本区。

所有 PNG 由原始完整 PDF 的指定区域直接以 400 dpi 渲染；配套 PDF 保留原生内容流，未重绘、改字或重配色。坐标为完整 PDF 页左上起算的 point（72 pt/in）。图注不在裁图内时，本索引保留其已核实的必要条件。

| 参考 | 图式 | 覆盖范围 | 来源区域 |
| --- | --- | --- | --- |
| [C3-R01](#c3-r01) | C3-D：同对象案例邻接量化；C3-A条件内配对 | partial_element | REPA-E, Figure 2(a–b) |
| [C3-R02](#c3-r02) | C3-C：有序条件下改善曲线 | full_partition | HeadKV, Figure 3 |
| [C3-R03](#c3-r03) | C3-B：逐对象前后配对点 | partial_element | BitDGDM, Figure 2 right panels |
| [C3-R04](#c3-r04) | C3-B：条件配对差值 | partial_element | StarNet, Figure 1 right chart |

## C3-R01

**同对象局部状态对照，邻接总体量化**

![同对象局部状态对照，邻接总体量化](C3-R01_REPA-E_fig2.png)

- **适配分区/图式：** C3；C3-D：同对象案例邻接量化；C3-A条件内配对。
- **覆盖边界：** `partial_element`。
- **论文及正式归属：** REPA-E: Unlocking VAE for End-to-End Tuning with Latent Diffusion Transformers；ICCV 2025。
- **官方证据：** [正式论文页面](https://openaccess.thecvf.com/content/ICCV2025/html/Leng_REPA-E_Unlocking_VAE_for_End-to-End_Tuning_of_Latent_Diffusion_Transformers_ICCV_2025_paper.html)；[完整 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Leng_REPA-E_Unlocking_VAE_for_End-to-End_Tuning_of_Latent_Diffusion_Transformers_ICCV_2025_paper.pdf)。
- **原图位置：** PDF 第 2 页，Figure 2(a–b)；统一区域键 `REPA-E_fig2`；裁剪框 `[57, 61, 543, 235]` pt。
- **交付：** [400 dpi PNG](C3-R01_REPA-E_fig2.png)；[原生裁剪 PDF](C3-R01_REPA-E_fig2.pdf)。
- **来源类型/状态：** `new_external`；`valid`，`visually_checked=true`。

**原图语义与可借组织**

左侧每行同一输入图像，按两种 VAE 分组给出加入训练前后的三通道 PCA 潜空间投影；右侧给出固定 400K steps 的总体 gFID-50K 成对柱。

案例列与数值面板相邻，案例按对象行对齐、每种条件保留前/后两列；量化用于检验整体改善，图例和条件名称把两部分联系起来。

**变量与视觉编码**

- 案例样本单位为同一图像；左首列为 RGB 输入，随后两个 VAE 条件各有原状态/+REPA-E 两列，纵向四行是四个展示对象。
- PCA 颜色来自三维投影到 RGB，不是逐像素误差热图、真实输出色彩或同一数值色标；不能按颜色深浅读取质量分数。
- 右图每柱为一个 VAE×方法的总体 gFID-50K，越低越好；横轴条件、蓝/绿方法、固定宽柱，400K steps固定。
- 案例与总体柱不是逐样本对应测量，不能给每行案例分配右侧总分。
- 右图未显示误差与归一化，纵轴3到9被截断；draft重画改零基线或点图，不仿照柱高比例。

**适用材料与换用边界**

需要目标 draft 中与上述统计单位相匹配的真实记录、被比较配置和条件。只保留能检验本区主张的面板；没有样本级配对记录就不声称样本级配对，没有重复实验就不添加误差棒。

- 只能借案例/条件对应及邻接验证组织。PCA投影坐标基与跨列颜色可比规则本轮未独立核实，不将此源作为定量颜色编码依据。
- 总体指标不能单独证明每一案例的特定噪声/细节问题已解决；目标 draft 仍需与 C1 同对象、同条件的测量。

**核验依据**

PDF p2 Figure 2 caption 明确PCA→3 channels RGB及两种VAE；图内量化400K steps；已看完整页及400dpi裁图。


## C3-R02

**有序资源预算的多系列双面板曲线**

![有序资源预算的多系列双面板曲线](C3-R02_HeadKV_fig3.png)

- **适配分区/图式：** C3；C3-C：有序条件下改善曲线。
- **覆盖边界：** `full_partition`。
- **论文及正式归属：** Not All Heads Matter: A Head-Level KV Cache Compression Method with Integrated Retrieval and Reasoning；ICLR 2025。
- **官方证据：** [正式论文页面](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f649556471416b35e60ae0de7c1e3619-Abstract-Conference.html)；[完整 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/f649556471416b35e60ae0de7c1e3619-Paper-Conference.pdf)。
- **原图位置：** PDF 第 7 页，Figure 3；统一区域键 `HeadKV_fig3`；裁剪框 `[107, 431, 505, 587]` pt。
- **交付：** [400 dpi PNG](C3-R02_HeadKV_fig3.png)；[原生裁剪 PDF](C3-R02_HeadKV_fig3.pdf)。
- **来源类型/状态：** `existing_cache_external`；`valid`，`visually_checked=true`。

**原图语义与可借组织**

两个固定模型分别比较 KV 缓存预算改变时，多种缓存方案在 LongBench 六个数据集上的平均分；FullKV 水平虚线为完整缓存参考。

相同有序预算轴上对齐各方法实测点，模型作为两个内部小面板，共用方法颜色和一套图例。适合预算敏感性、稳定差距和成本约束下的效果比较。

**变量与视觉编码**

- 统计对象：一个模型×一个方法×一个 KV 预算配置在六个 LongBench 数据集上的汇总分；每个点不是一个独立受试样本。
- 横轴：KV size 64、128、256、512、1024（保留缓存 token 预算），线性真实间距。纵轴：Avg. Score，较高较好，保留原评分口径；不能把混合任务分数泛称单一准确率百分比。
- 五种点线颜色分别映射方法，圆点大小固定，黑色水平虚线为 FullKV 参考，连线仅连接同系列相邻预算。
- 条件：左右面板固定模型；caption 说明平均输入长度 8,683 tokens。横轴不是实际运行时间、显存字节或每个 head 最终相同配额。
- 归一化/区间/缺失：图中未画误差，未显示额外 min-max 归一；无数据处不补线或补零，不将 FullKV 虚线外推为所有预算的实测点。

**适用材料与换用边界**

需要目标 draft 中与上述统计单位相匹配的真实记录、被比较配置和条件。只保留能检验本区主张的面板；没有样本级配对记录就不声称样本级配对，没有重复实验就不添加误差棒。

- 纵轴未从零起但采用点线；不可把点的高度比解释为效果倍数。
- 两个面板的纵轴下界/刻度并非完全一致，跨面板比较需读数。
- 图中的整体得分差异本身不能证明任何局部机制的因果；只有目标 draft 的问题确为预算约束下质量退化时才与 C1 对应。

**核验依据**

PDF p7 Figure 3 caption、p5 §3.2 KV allocation、p7 Table 1 与预算结果段；已看完整页及400dpi裁图。


## C3-R03

**逐对象两状态配对点与差距连接**

![逐对象两状态配对点与差距连接](C3-R03_BitDGDM_fig2_right.png)

- **适配分区/图式：** C3；C3-B：逐对象前后配对点。
- **覆盖边界：** `partial_element`。
- **论文及正式归属：** Outlier-Aware Post-Training Quantization for Discrete Graph Diffusion Models；ICML 2025。
- **官方证据：** [正式论文页面](https://proceedings.mlr.press/v267/gong25e.html)；[完整 PDF](https://raw.githubusercontent.com/mlresearch/v267/main/assets/gong25e/gong25e.pdf)。
- **原图位置：** PDF 第 4 页，Figure 2 right panels；统一区域键 `BitDGDM_fig2_right`；裁剪框 `[423, 63, 537, 223]` pt。
- **交付：** [400 dpi PNG](C3-R03_BitDGDM_fig2_right.png)；[原生裁剪 PDF](C3-R03_BitDGDM_fig2_right.pdf)。
- **来源类型/状态：** `new_external`；`valid`，`visually_checked=true`。

**原图语义与可借组织**

同一层在保留异常值与移除两端少量异常值条件下，分别比较激活 X 和权重 W 的峰度。激活移除两尾各0.1%共0.2%，权重各0.5%共1%。

对象位置固定，两个状态用不同颜色端点，竖向短虚线连接同层的成对统计量；不同变量上下分面，使一个对象内的变化和对象间覆盖同时可读。

**变量与视觉编码**

- 统计对象：同一网络层在处理前后的一组张量数值分布；每个点是该层的峰度统计量，不是一条原始激活或独立实验运行。
- 横轴 Layer Index 为层编号，纵轴分别 X Kurtosis/W Kurtosis，无量纲；上下y范围不同。较低意味着本实验尾部特征减轻，不能概括为所有任务都更好。
- 颜色：上图绿/蓝和下图红/紫区分处理前后，点大小固定。竖向虚线是配对差距连接，不是误差棒/CI，也不是把不同层连接成时间轨迹。
- 移除比例是样本分位尾部比例；0.2%和1%是双尾合计，不能混淆为百分点评分改善。
- 公式：正文§4.1给κ=nΣ(x−均值)^4/[Σ(x−均值)^2]^2，为普通峰度而非减3后的超额峰度。未画误差，无缺失编码；横轴末尾省略号表示延续，不是数据缺失值。

**适用材料与换用边界**

需要目标 draft 中与上述统计单位相匹配的真实记录、被比较配置和条件。只保留能检验本区主张的面板；没有样本级配对记录就不声称样本级配对，没有重复实验就不添加误差棒。

- 这是针对性干预的中间诊断量；单独不足以代替最终质量、延迟或任务性能证据。作为 B3/C3 的配对点组织局部参考，scope=partial_element。
- 原图没有给逐层raw tensor或重复样本，不能重建CI或解释为统计显著。两面板不同移除比例不能当同一操作强度。

**核验依据**

PDF p4 Figure 2 caption及§4.1峰度公式/尾部分位解释；已看完整页及400dpi裁图，虚线确认连接两状态点。


## C3-R04

**同条件原值配对与显式差值**

![同条件原值配对与显式差值](C3-R04_StarNet_fig1_right.png)

- **适配分区/图式：** C3；C3-B：条件配对差值。
- **覆盖边界：** `partial_element`。
- **论文及正式归属：** Rewrite the Stars；CVPR 2024。
- **官方证据：** [正式论文页面](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_Rewrite_the_Stars_CVPR_2024_paper.html)；[完整 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Ma_Rewrite_the_Stars_CVPR_2024_paper.pdf)。
- **原图位置：** PDF 第 1 页，Figure 1 right chart；统一区域键 `StarNet_fig1_right`；裁剪框 `[376, 205, 548, 349]` pt。
- **交付：** [400 dpi PNG](C3-R04_StarNet_fig1_right.png)；[原生裁剪 PDF](C3-R04_StarNet_fig1_right.pdf)。
- **来源类型/状态：** `existing_teaser`；`valid`，`visually_checked=true`。

**原图语义与可借组织**

在各网络宽度下，固定 DemoNet 其他结构，比较 sum 与 star 两算子的 ImageNet-1k Top-1 准确率；红线显示 star减sum 的差距。

先按同一条件配对原值，再以明确差值系列表现在哪些条件改善更大；只借关系与差值定义，不把双轴叠加本身当唯一图式。

**变量与视觉编码**

- 每对柱：固定网络宽度的两个算子配置；不是同一测试样本的两次独立观测。
- 横轴 Network width 96到448，等间距32；蓝/浅橙柱分别sum/star，左轴Top-1 accuracy为百分数刻度。
- 红色三角点和虚线为star−sum差距，右轴0到7；这是百分点差，不是相对提升百分比。点大小固定，颜色/形状区分统计系列。
- 原值柱轴从40起被截断，右差值轴从0起；两轴不能混读。差值线连接有序宽度，未表示时间。
- 原图无误差/CI；配置缺失不可当0、不可根据连线补出未测宽度。

**适用材料与换用边界**

需要目标 draft 中与上述统计单位相匹配的真实记录、被比较配置和条件。只保留能检验本区主张的面板；没有样本级配对记录就不声称样本级配对，没有重复实验就不添加误差棒。

- 原图双轴和截断柱轴有误读风险，故仅partial_element参考。按guide重画建议分成对齐的原值点/柱与零参照差值面板。
- 未提供逐运行配对记录，不可宣称个体样本的配对显著性。

**核验依据**

PDF p1 Figure 1 caption及正文，p4 §3.4.1控制DemoNet配置；已看完整页及400dpi裁图。

## 覆盖与未确认事项

已覆盖有序改善曲线、配对点、原值/差值和案例邻接量化；部分来源仅支持中间诊断或配对组织，不能替代目标问题的最终验证。

所有未画出的误差、缺失值和归一化都不从图像反推；原图的内容限制已逐条标注。本索引不修改本区 guide.md，也不把旧指南的“待补”文字自动改成完成。
