# A4 分区绘图参考索引

本区收录 3 份已核验参考。只借鉴组织、变量映射和比较关系，原论文的数据、结论、模型名称不成为目标 draft 的要求。`partial_element` 明确只覆盖局部图式；不表示整张照搬即可完成本区。

所有 PNG 由原始完整 PDF 的指定区域直接以 400 dpi 渲染；配套 PDF 保留原生内容流，未重绘、改字或重配色。坐标为完整 PDF 页左上起算的 point（72 pt/in）。图注不在裁图内时，本索引保留其已核实的必要条件。

| 参考 | 图式 | 覆盖范围 | 来源区域 |
| --- | --- | --- | --- |
| [A4-R01](#a4-r01) | 方案三：离散配置柱/点 | full_partition | TerabyteScale, Figure 1(b) |
| [A4-R02](#a4-r02) | 方案二：有序预算多系列曲线 | full_partition | HeadKV, Figure 3 |
| [A4-R03](#a4-r03) | 方案一：质量—代价关系；方案二有序配置轨迹 | full_partition | DART, Figure 4 |

## A4-R01

**离散工作负载的单系列直接数值柱**

![离散工作负载的单系列直接数值柱](A4-R01_TerabyteScale_fig1b.png)

- **适配分区/图式：** A4；方案三：离散配置柱/点。
- **覆盖边界：** `full_partition`。
- **论文及正式归属：** Terabyte-Scale Analytics in the Blink of an Eye；VLDB 2026。
- **官方证据：** [正式论文页面](https://vldb.org/2026/program.html)；[完整 PDF](https://www.vldb.org/pvldb/vol19/p141-sen.pdf)。
- **原图位置：** PDF 第 1 页，Figure 1(b)；统一区域键 `TerabyteScale_fig1b`；裁剪框 `[486, 200, 541, 299]` pt。
- **交付：** [400 dpi PNG](A4-R01_TerabyteScale_fig1b.png)；[原生裁剪 PDF](A4-R01_TerabyteScale_fig1b.pdf)。
- **来源类型/状态：** `existing_teaser`；`valid`，`visually_checked=true`。

**原图语义与可借组织**

在固定 5 台机器/40 GPU 设置下，比较两个 TPC-H 数据规模运行全部 22 条查询的最佳总用时。柱上数字是原论文秒数，并非后续 draft 的要求。

条件标签在下、共同基线柱高承载一个真实成本、柱顶直接读数；适合 A4 用一个简洁量化面板承接系统效率主张。

**变量与视觉编码**

- 统计对象：固定集群下一个数据规模的 22 条查询最佳总运行时间；不是单条查询或重复试验均值。
- 横轴：1 TB 与 3 TB 数据规模类别，不因两柱相邻就解释为线性变化轨迹。纵轴：Time (seconds)，越小越好；原图无数值刻度，柱顶直接给值。
- 颜色：同一青色表示同一系统，未额外编码。柱宽固定；面积不是第三变量。
- 归一化/区间/缺失：原始秒数，未画误差或置信区间；没有标示的缺失点，不能把未测规模填成零。

**适用材料与换用边界**

需要目标 draft 中与上述统计单位相匹配的真实记录、被比较配置和条件。只保留能检验本区主张的面板；没有样本级配对记录就不声称样本级配对，没有重复实验就不添加误差棒。

- 只有一个系统的最佳用时，不支持相对另一系统的加速倍数或稳定性结论。
- 原图纵轴没有刻度；借鉴到 draft 时需明确基线与数值尺度。TB 是数据规模，seconds 是运行时间。

**核验依据**

PDF p1 Figure 1 caption 明确 best total run time、all 22 queries、5 machines (40 GPUs)；已看完整页及400dpi裁图。


## A4-R02

**有序资源预算的多系列双面板曲线**

![有序资源预算的多系列双面板曲线](A4-R02_HeadKV_fig3.png)

- **适配分区/图式：** A4；方案二：有序预算多系列曲线。
- **覆盖边界：** `full_partition`。
- **论文及正式归属：** Not All Heads Matter: A Head-Level KV Cache Compression Method with Integrated Retrieval and Reasoning；ICLR 2025。
- **官方证据：** [正式论文页面](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f649556471416b35e60ae0de7c1e3619-Abstract-Conference.html)；[完整 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/f649556471416b35e60ae0de7c1e3619-Paper-Conference.pdf)。
- **原图位置：** PDF 第 7 页，Figure 3；统一区域键 `HeadKV_fig3`；裁剪框 `[107, 431, 505, 587]` pt。
- **交付：** [400 dpi PNG](A4-R02_HeadKV_fig3.png)；[原生裁剪 PDF](A4-R02_HeadKV_fig3.pdf)。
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


## A4-R03

**分任务的质量—时延权衡小多图**

![分任务的质量—时延权衡小多图](A4-R03_DART_fig4.png)

- **适配分区/图式：** A4；方案一：质量—代价关系；方案二有序配置轨迹。
- **覆盖边界：** `full_partition`。
- **论文及正式归属：** Stop Looking for “Important Tokens” in Multimodal Language Models: Duplication Matters More；EMNLP 2025。
- **官方证据：** [正式论文页面](https://aclanthology.org/2025.emnlp-main.505/)；[完整 PDF](https://aclanthology.org/2025.emnlp-main.505.pdf)。
- **原图位置：** PDF 第 5 页，Figure 4；统一区域键 `DART_fig4`；裁剪框 `[70, 71, 525, 182]` pt。
- **交付：** [400 dpi PNG](A4-R03_DART_fig4.png)；[原生裁剪 PDF](A4-R03_DART_fig4.pdf)。
- **来源类型/状态：** `existing_cache_external`；`valid`，`visually_checked=true`。

**原图语义与可借组织**

同一 LLaVA-Next-7B 上，在四个评测数据集分别比较不同 token 压缩配置的性能与时延。灰色横线及文字给原始模型性能/时延参照。

每任务独立坐标，方法保持统一颜色和点形，实测成本与质量组成权衡轨迹；让不可同量纲的多个任务指标留在各自面板。

**变量与视觉编码**

- 每点：某方法在一个压缩配置下，对指定数据集评测得到的一组成本与性能。不是每张图像的单次延迟。
- 横轴 Latency (seconds) 为秒，原图从左到右递减；纵轴 Performance 越高越好，四面板指标不可混用。POPE 是 F1 类分数，MME 是其任务评分，MMBench/VizWiz 为各自评价得分。
- 颜色及形状冗余区分方法：菱形、方形、圆、倒三角、星形；大小固定，不编码参数量或样本数。各系列点以虚线相连。
- 面板划分条件为数据集；灰虚线为 Vanilla 参照性能，文字为其时延。不同面板 x/y 范围不同；不得直接比较曲线面积。
- 归一化/误差/缺失：纵轴为本任务原分数，未合为归一百分数；未显示不确定性。未出现的配置不能视为零性能或失败。

**适用材料与换用边界**

需要目标 draft 中与上述统计单位相匹配的真实记录、被比较配置和条件。只保留能检验本区主张的面板；没有样本级配对记录就不声称样本级配对，没有重复实验就不添加误差棒。

- 来源图横轴反向，借用时必须明确更快方向；不能默认为越往右耗时越大。
- 图内仅写 latency seconds，具体计时协议需沿全文/实现核实；本索引不把它重命名为端到端单请求时延。
- 采样点的保留 token 数未逐点写出，不能从连线臆造压缩比例。

**核验依据**

PDF p5 Figure 4 caption；p6 Table 2 明确 Total Time/Prefilling Time 与 POPE F1，p6实验段说明跨多基准；已看完整页及400dpi裁图。

## 覆盖与未确认事项

气泡面积参考未纳入：现有 BiMTPD 的 caption 可说明点大小表示 FLOPs，但面积/半径映射仍未核实；未用该图充当核心面积编码。

所有未画出的误差、缺失值和归一化都不从图像反推；原图的内容限制已逐条标注。本索引不修改本区 guide.md，也不把旧指南的“待补”文字自动改成完成。
