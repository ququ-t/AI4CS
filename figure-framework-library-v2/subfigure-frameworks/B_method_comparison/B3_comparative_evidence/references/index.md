# B3 分区绘图参考索引

本区收录 4 份已核验参考。只借鉴组织、变量映射和比较关系，原论文的数据、结论、模型名称不成为目标 draft 的要求。`partial_element` 明确只覆盖局部图式；不表示整张照搬即可完成本区。

所有 PNG 由原始完整 PDF 的指定区域直接以 400 dpi 渲染；配套 PDF 保留原生内容流，未重绘、改字或重配色。坐标为完整 PDF 页左上起算的 point（72 pt/in）。图注不在裁图内时，本索引保留其已核实的必要条件。

| 参考 | 图式 | 覆盖范围 | 来源区域 |
| --- | --- | --- | --- |
| [B3-R01](#b3-r01) | 方案一：条件内并列柱（仅组织） | partial_element | REPA-E, Figure 2(b) |
| [B3-R02](#b3-r02) | 方案四：真实有序条件多系列曲线 | full_partition | HeadKV, Figure 3 |
| [B3-R03](#b3-r03) | 方案二：配对分类—数值点图 | partial_element | BitDGDM, Figure 2 right panels |
| [B3-R04](#b3-r04) | 方案五：原值配对与零参照差值（局部） | partial_element | StarNet, Figure 1 right chart |

## B3-R01

**两个固定条件中的成对方法柱**

![两个固定条件中的成对方法柱](B3-R01_REPA-E_fig2b.png)

- **适配分区/图式：** B3；方案一：条件内并列柱（仅组织）。
- **覆盖边界：** `partial_element`。
- **论文及正式归属：** REPA-E: Unlocking VAE for End-to-End Tuning with Latent Diffusion Transformers；ICCV 2025。
- **官方证据：** [正式论文页面](https://openaccess.thecvf.com/content/ICCV2025/html/Leng_REPA-E_Unlocking_VAE_for_End-to-End_Tuning_of_Latent_Diffusion_Transformers_ICCV_2025_paper.html)；[完整 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Leng_REPA-E_Unlocking_VAE_for_End-to-End_Tuning_of_Latent_Diffusion_Transformers_ICCV_2025_paper.pdf)。
- **原图位置：** PDF 第 2 页，Figure 2(b)；统一区域键 `REPA-E_fig2b`；裁剪框 `[333, 61, 540, 235]` pt。
- **交付：** [400 dpi PNG](B3-R01_REPA-E_fig2b.png)；[原生裁剪 PDF](B3-R01_REPA-E_fig2b.pdf)。
- **来源类型/状态：** `new_external`；`valid`，`visually_checked=true`。

**原图语义与可借组织**

在两种 VAE 条件下比较 REPA 与 REPA-E 于 400K 训练步的 gFID-50K，指标越低越好。

分类轴先给共同实验条件，组内两柱稳定对应两条方法路线，柱顶直接读数，图例贯穿条件。

**变量与视觉编码**

- 每柱：一个 VAE 条件×一种训练方法在固定 400K steps 的生成质量测量。
- 横轴：SD-VAE、IN-VAE 两个离散条件；纵轴 gFID-50K 为无量纲 FID 类指标，较低较好，不是百分数。
- 颜色：蓝 REPA、绿 REPA-E；柱宽固定无额外大小编码。
- 原图纵轴3到9，柱从3而非0开始，这是截断柱轴；只借鉴组内配对及条件组织，实际重画应按指南使用共同零基线或改点图。
- 归一化/误差/缺失：未归一成0–1，图中未画误差；没有重复样本数说明，不能把缺失读作0。

**适用材料与换用边界**

需要目标 draft 中与上述统计单位相匹配的真实记录、被比较配置和条件。只保留能检验本区主张的面板；没有样本级配对记录就不声称样本级配对，没有重复实验就不添加误差棒。

- 源图截断柱轴不符合 guide 推荐的零基线柱；有效参考范围是分类×路线配对组织，不照搬柱长比例。
- 不支持单样本配对、因果机制或所有训练预算的改善。

**核验依据**

PDF p2 Figure 2(b) 标题明确400K Steps，Figure 2 caption说明生成性能；已看完整页及400dpi裁图。


## B3-R02

**有序资源预算的多系列双面板曲线**

![有序资源预算的多系列双面板曲线](B3-R02_HeadKV_fig3.png)

- **适配分区/图式：** B3；方案四：真实有序条件多系列曲线。
- **覆盖边界：** `full_partition`。
- **论文及正式归属：** Not All Heads Matter: A Head-Level KV Cache Compression Method with Integrated Retrieval and Reasoning；ICLR 2025。
- **官方证据：** [正式论文页面](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f649556471416b35e60ae0de7c1e3619-Abstract-Conference.html)；[完整 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/f649556471416b35e60ae0de7c1e3619-Paper-Conference.pdf)。
- **原图位置：** PDF 第 7 页，Figure 3；统一区域键 `HeadKV_fig3`；裁剪框 `[107, 431, 505, 587]` pt。
- **交付：** [400 dpi PNG](B3-R02_HeadKV_fig3.png)；[原生裁剪 PDF](B3-R02_HeadKV_fig3.pdf)。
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


## B3-R03

**逐对象两状态配对点与差距连接**

![逐对象两状态配对点与差距连接](B3-R03_BitDGDM_fig2_right.png)

- **适配分区/图式：** B3；方案二：配对分类—数值点图。
- **覆盖边界：** `partial_element`。
- **论文及正式归属：** Outlier-Aware Post-Training Quantization for Discrete Graph Diffusion Models；ICML 2025。
- **官方证据：** [正式论文页面](https://proceedings.mlr.press/v267/gong25e.html)；[完整 PDF](https://raw.githubusercontent.com/mlresearch/v267/main/assets/gong25e/gong25e.pdf)。
- **原图位置：** PDF 第 4 页，Figure 2 right panels；统一区域键 `BitDGDM_fig2_right`；裁剪框 `[423, 63, 537, 223]` pt。
- **交付：** [400 dpi PNG](B3-R03_BitDGDM_fig2_right.png)；[原生裁剪 PDF](B3-R03_BitDGDM_fig2_right.pdf)。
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


## B3-R04

**同条件原值配对与显式差值**

![同条件原值配对与显式差值](B3-R04_StarNet_fig1_right.png)

- **适配分区/图式：** B3；方案五：原值配对与零参照差值（局部）。
- **覆盖边界：** `partial_element`。
- **论文及正式归属：** Rewrite the Stars；CVPR 2024。
- **官方证据：** [正式论文页面](https://openaccess.thecvf.com/content/CVPR2024/html/Ma_Rewrite_the_Stars_CVPR_2024_paper.html)；[完整 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Ma_Rewrite_the_Stars_CVPR_2024_paper.pdf)。
- **原图位置：** PDF 第 1 页，Figure 1 right chart；统一区域键 `StarNet_fig1_right`；裁剪框 `[376, 205, 548, 349]` pt。
- **交付：** [400 dpi PNG](B3-R04_StarNet_fig1_right.png)；[原生裁剪 PDF](B3-R04_StarNet_fig1_right.pdf)。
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

双分类矩阵点图未找到已核实的面积/颜色映射来源，本轮不凑数。并列柱原图有截断轴，仅作为组织局部参考；重新绘制遵循 guide 的零基线要求。

所有未画出的误差、缺失值和归一化都不从图像反推；原图的内容限制已逐条标注。本索引不修改本区 guide.md，也不把旧指南的“待补”文字自动改成完成。
