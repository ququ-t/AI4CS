# C1 分区绘图参考索引

本区收录 3 份已核验参考。只借鉴组织、变量映射和比较关系，原论文的数据、结论、模型名称不成为目标 draft 的要求。`partial_element` 明确只覆盖局部图式；不表示整张照搬即可完成本区。

所有 PNG 由原始完整 PDF 的指定区域直接以 400 dpi 渲染；配套 PDF 保留原生内容流，未重绘、改字或重配色。坐标为完整 PDF 页左上起算的 point（72 pt/in）。图注不在裁图内时，本索引保留其已核实的必要条件。

| 参考 | 图式 | 覆盖范围 | 来源区域 |
| --- | --- | --- | --- |
| [C1-R01](#c1-r01) | C1-A：按位置成对诊断 | full_partition | MLPLearner, Figure 1(a) |
| [C1-R02](#c1-r02) | C1-D：位置×条件诊断热图 | partial_element | HeadKV, Figure 4 |
| [C1-R03](#c1-r03) | C1-C：样本分布诊断；C1-A配对诊断 | full_partition | BitDGDM, Figure 2 |

## C1-R01

**同层两类组件的正负诊断柱**

![同层两类组件的正负诊断柱](C1-R01_MLPLearner_fig1a.png)

- **适配分区/图式：** C1；C1-A：按位置成对诊断。
- **覆盖边界：** `full_partition`。
- **论文及正式归属：** MLP Can Be A Good Transformer Learner；CVPR 2024。
- **官方证据：** [正式论文页面](https://openaccess.thecvf.com/content/CVPR2024/html/Lin_MLP_Can_Be_A_Good_Transformer_Learner_CVPR_2024_paper.html)；[完整 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Lin_MLP_Can_Be_A_Good_Transformer_Learner_CVPR_2024_paper.pdf)。
- **原图位置：** PDF 第 1 页，Figure 1(a)；统一区域键 `MLPLearner_fig1a`；裁剪框 `[49, 254, 225, 382]` pt。
- **交付：** [400 dpi PNG](C1-R01_MLPLearner_fig1a.png)；[原生裁剪 PDF](C1-R01_MLPLearner_fig1a.pdf)。
- **来源类型/状态：** `existing_teaser`；`valid`，`visually_checked=true`。

**原图语义与可借组织**

预训练 DeiT-B 每个 block 内，对 attention 与后续 MLP 的特征熵代理量成对比较，显示不同层位置的诊断模式。

位置编号沿一个轴，组内两色对应两个被诊断对象，零线和正负方向保留，帮助指出哪些位置相似/不同。

**变量与视觉编码**

- 每柱是一个 block 的一个组件特征集合的汇总代理量；不是样本频数，原图虽题为Entropy distribution仍不是直方图。
- 横轴 Layer Index 0–11 为层位置类别；纵轴 Entropy quantity 为可正可负的代理量，无性能百分数单位。
- 正文§3.2：从一批输入图像获取中间特征，按通道求标准差并累加其对数，省略常数项。不能当离散概率的非负Shannon熵。
- 颜色：橙attention、蓝MLP；柱宽固定，无面积/形状第三变量。共同零线，线性数轴。
- 未给本图具体输入批量数、完整聚合采样设置、误差或归一化。不得把同层相近柱值推成可替代性的因果证明。

**适用材料与换用边界**

需要目标 draft 中与上述统计单位相匹配的真实记录、被比较配置和条件。只保留能检验本区主张的面板；没有样本级配对记录就不声称样本级配对，没有重复实验就不添加误差棒。

- 能支持同位置两组诊断的组织；熵代理量依赖特征尺度与采样口径，跨模型不能无条件比较。
- 正文给公式思路，但本次未重建数据；目标 draft 要另行提供自己可解释的诊断量、样本单位和汇总。

**核验依据**

PDF p1 Figure 1(a) caption、p3 §3.2 Eq.4–6明确Gaussian近似与通道log标准差求和；已看完整页及400dpi裁图。


## C1-R02

**位置×部件的重要性热图对照**

![位置×部件的重要性热图对照](C1-R02_HeadKV_fig4.png)

- **适配分区/图式：** C1；C1-D：位置×条件诊断热图。
- **覆盖边界：** `partial_element`。
- **论文及正式归属：** Not All Heads Matter: A Head-Level KV Cache Compression Method with Integrated Retrieval and Reasoning；ICLR 2025。
- **官方证据：** [正式论文页面](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f649556471416b35e60ae0de7c1e3619-Abstract-Conference.html)；[完整 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/f649556471416b35e60ae0de7c1e3619-Paper-Conference.pdf)。
- **原图位置：** PDF 第 8 页，Figure 4；统一区域键 `HeadKV_fig4`；裁剪框 `[108, 80, 505, 196]` pt。
- **交付：** [400 dpi PNG](C1-R02_HeadKV_fig4.png)；[原生裁剪 PDF](C1-R02_HeadKV_fig4.pdf)。
- **来源类型/状态：** `existing_cache_external`；`valid`，`visually_checked=true`。

**原图语义与可借组织**

同一Llama-3-8B-Instruct上，以三种打分设计显示每层每个head的重要性分布，诊断稀疏的原检索分数与更稠密的修改分数。

固定行列对象、三条件横向小多图，各面板保留自己的数值色标；便于定位空白/高值集中在哪些位置。

**变量与视觉编码**

- 每格：一个layer×一个head的重要性分数，不是一个测试样本。横轴Layers、纵轴Heads，均离散位置。
- 色标以紫→绿→黄从低到高；三图各自标尺，左约0–0.05，中最高刻度0.008，右最高刻度0.014，颜色不可跨图直接比较数值。
- 图标题区分Retrieval、Enhanced-Retrieval、Retrieval-Reasoning三种评分条件。格大小固定不编码数量。
- 正文§3.1定义从问答解码注意力估计分数；§3.2说明用于分配时对重要性分布做L1归一化。图4本身未明确声明色值处于哪一步，不将其擅自标成已归一概率或百分比。
- 深紫可表示实际低/零分，不是缺失；未显示误差。真实缺失需独立mask，不能沿用最低颜色。

**适用材料与换用边界**

需要目标 draft 中与上述统计单位相匹配的真实记录、被比较配置和条件。只保留能检验本区主张的面板；没有样本级配对记录就不声称样本级配对，没有重复实验就不添加误差棒。

- 三组统计打分规则不同且色标不共域；可借空间定位与条件并列，不可将黄格数量当总能力或因果证据。
- 图例归一化状态未独立确定，记录此边界；本条有效范围是位置热图组织和原图轴/色标，不是概率解释。

**核验依据**

PDF p8 Figure 4与紧邻分析、p4–5§3.1–3.2；已看完整页及修正后的400dpi裁图，三个色标全部保留。


## C1-R03

**数值分布、尾部阈值与逐层诊断配对**

![数值分布、尾部阈值与逐层诊断配对](C1-R03_BitDGDM_fig2.png)

- **适配分区/图式：** C1；C1-C：样本分布诊断；C1-A配对诊断。
- **覆盖边界：** `full_partition`。
- **论文及正式归属：** Outlier-Aware Post-Training Quantization for Discrete Graph Diffusion Models；ICML 2025。
- **官方证据：** [正式论文页面](https://proceedings.mlr.press/v267/gong25e.html)；[完整 PDF](https://raw.githubusercontent.com/mlresearch/v267/main/assets/gong25e/gong25e.pdf)。
- **原图位置：** PDF 第 4 页，Figure 2；统一区域键 `BitDGDM_fig2`；裁剪框 `[308, 63, 537, 223]` pt。
- **交付：** [400 dpi PNG](C1-R03_BitDGDM_fig2.png)；[原生裁剪 PDF](C1-R03_BitDGDM_fig2.pdf)。
- **来源类型/状态：** `new_external`；`valid`，`visually_checked=true`。

**原图语义与可借组织**

同一模型第3层的激活/权重数值分布用直方图呈现，尾部百分位标出异常区；右边用多层处理前后的峰度对照定位尾部异常及其变化。

左边放局部数值分布和异常阈值，上下按两类观测量分面；右边保留同类变量的多对象配对诊断。一个问题从具体分布延伸到跨位置覆盖。

**变量与视觉编码**

- 左侧每个统计样本是一项激活张量元素或权重元素，不是图像、患者、模型或实验运行。每柱是落入数值区间的元素数。
- 直方图横轴分别X/W原数值，纵轴Count采用对数刻度10^k；不是概率密度，也未让面积积分为1。两面板数值范围及计数规模不同。
- 柱色仅区分激活/权重面板，无第三变量；同面板箱宽固定。竖虚线和水平箭头标尾部分位边界：X每尾0.1%，W每尾0.5%。
- 右侧横轴层编号，纵轴无量纲普通峰度；每层两个颜色点表示包含/移除异常值，固定大小，短虚线连接配对点，不是误差。
- 无误差区间或样本数统计显著性声明；原文说明激活数值量级比权重多，禁止凭较高Count认定更糟。未观测数据不补零，对数图中的零计数需另行处理。

**适用材料与换用边界**

需要目标 draft 中与上述统计单位相匹配的真实记录、被比较配置和条件。只保留能检验本区主张的面板；没有样本级配对记录就不声称样本级配对，没有重复实验就不添加误差棒。

- 正文峰度公式已核实；具体直方图分箱边界和采样输入/批量未完整公开到此图，不据此重建原始分布。
- 图示处理降低峰度只能作为尾部结构诊断，不能自动推出下游质量提升或严格因果结论。
- 原图不同色域/单位已保留，目标 draft 需自带样本单位、分箱和阈值规则。

**核验依据**

PDF p4 Figure 2、§4.1–4.2明确数值分布、双尾分位、峰度公式与计数规模；已看完整页及400dpi裁图。

## 覆盖与未确认事项

本轮已补柱、分布直方图和热图。箱线图不是必须，未为了数量替代成未经核实的箱须/样本规则；局部失败图仍可后续补。

所有未画出的误差、缺失值和归一化都不从图像反推；原图的内容限制已逐条标注。本索引不修改本区 guide.md，也不把旧指南的“待补”文字自动改成完成。
