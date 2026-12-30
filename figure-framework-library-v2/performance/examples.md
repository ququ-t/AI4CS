# 30 种相对少用图型的论文实例

[选图索引](index.md) · [组间权重](performance-chart-guidance.md#usage-weights) · [原始检索与出处](report.md)

每种选一份严格匹配的正文实验图。点击原图读视觉结构，点击分析核对论文、图注、测量口径和迁移限制。页码按来源 PDF 计。局部与上下文共计一例。此页仅推荐真实论文图，工具包中的 `example.svg` 仍是绘制示意。

12 优先选择以一倍最优耗时为起点的原始比值轴，24 优先选择同一指标跨任务对齐的学习曲线。两者的另一份正文图保留在原索引，分别供查阅变换后的比值轴和多指标分面。

## [02 克利夫兰点图](chart-types/02/guide.md)

**正文实例**　NeurIPS (NIPS) 1996 · PDF 第 5 页 · Figure 1 (ALL)  
[首选原图](chart-types/02/references/experiments/02_1996_Comparison_F1.png) · [同图上下文](chart-types/02/references/experiments/02_1996_Comparison_F1_full.png) · [绘制分析与来源](chart-types/02/references/experiments/02_1996_Comparison_F1.md)  
一行对应一个方法，等大点在共用数轴上标出相对变化。竖直零线同时保留改善和退步，长名称只占行头。

## [03 哑铃图](chart-types/03/guide.md)

**正文实例**　ICML 2025 · PDF 第 4 页 · Figure 2 右侧上下两图  
[首选原图](chart-types/03/references/experiments/BitDGDM-p4-detail.png) · [同图上下文](chart-types/03/references/experiments/BitDGDM-p4.png) · [绘制分析与来源](chart-types/03/references/experiments/BitDGDM-p4.md)  
看右列两图。每层的两个端点由短竖线连接，表示同一层处理前后的峰度。两类对象各用自己的量程，连线只在配对内部出现。

## [04 子弹图](chart-types/04/guide.md)

**正文实例**　Quantitative Imaging in Medicine and Surgery 2026 · PDF 第 13 页 · Figure 6  
[首选原图](chart-types/04/references/experiments/MetaLearning-p13.png) · [绘制分析与来源](chart-types/04/references/experiments/MetaLearning-p13.md)  
主条从零伸到实测误差，共用目标线贯穿所有方法。读条端到目标的距离即可比较是否达标，灰色余段仅作背景。

## [06 斜率图](chart-types/06/guide.md)

**正文实例**　Frontiers in Psychology 2021 · PDF 第 8 页 · Figure 5B (top), A as axis context  
[首选原图](chart-types/06/references/experiments/06_2021_Learning_F5B.png) · [绘制分析与来源](chart-types/06/references/experiments/06_2021_Learning_F5B.md)  
看 B 上排，A 保留共享刻度。每条线只连同一参与者在两个条件下的正确率，斜率显示升降，交叉显示相对次序变化。

## [09 气泡矩阵](chart-types/09/guide.md)

**正文实例**　Nature Communications 2023 · PDF 第 3 页 · Fig. 2b  
[首选原图](chart-types/09/references/experiments/Atlas-p3-detail.png) · [同图上下文](chart-types/09/references/experiments/Atlas-p3.png) · [绘制分析与来源](chart-types/09/references/experiments/Atlas-p3.md)  
看右上 b。方法行和指标列决定圆心，圆大小表示缩放得分，颜色表示排名，两份图例分开。原图的零分仍有最小点径，新稿按面积正比规则重算。

## [12 性能剖面图](chart-types/12/guide.md)

**正文实例**　Mathematical Programming 2002 · PDF 第 7 页 · Fig. 4.1  
[首选原图](chart-types/12/references/experiments/Profiles-p7.png) · [绘制分析与来源](chart-types/12/references/experiments/Profiles-p7.md)  
各任务耗时除以该任务最快成功耗时，横轴从一倍开始。四条阶梯用相同尺度显示各方法在给定倍数内覆盖的任务比例。

## [15 平行坐标图](chart-types/15/guide.md)

**正文实例**　Nature Communications 2025 · PDF 第 5 页 · Figure 3a · 七轴配置轨迹  
[首选原图](chart-types/15/references/experiments/15_2025_Portfolio_F3a.png) · [同图上下文](chart-types/15/references/experiments/15_2025_Portfolio_F3a_full.png) · [绘制分析与来源](chart-types/15/references/experiments/15_2025_Portfolio_F3a.md)  
七根竖轴各有量程，优向统一朝上。同一条折线串起一个配置在所有指标上的值，背景解集衬托重点方案的取舍。

## [18 有序连线散点图](chart-types/18/guide.md)

**正文实例**　NAACL 2025 · PDF 第 4 页 · Figure 3 · 同策略档位轨迹  
[首选原图](chart-types/18/references/experiments/18_2025_TAF_F3.png) · [绘制分析与来源](chart-types/18/references/experiments/18_2025_TAF_F3.md)  
四列任务共用图例，上下两排分别读两种效果。点由实测时延和效果定位，只有同一策略内真实有序的参数档位才相连。

## [19 开关矩阵与结果条](chart-types/19/guide.md)

**正文实例**　Nature Communications 2025 · PDF 第 10 页 · Figure 6A · 输入开关与测得的 ROC AUC  
[首选原图](chart-types/19/references/experiments/19_2025_DataCombination_F6A.png) · [同图上下文](chart-types/19/references/experiments/19_2025_DataCombination_F6A_full.png) · [绘制分析与来源](chart-types/19/references/experiments/19_2025_DataCombination_F6A.md)  
下方开关矩阵每列是一种组件组合，与上方同列得分逐一对齐。只借鉴列对应，原图柱轴有截断，新稿应从零起柱或改用点位。

## [20 瀑布图](chart-types/20/guide.md)

**正文实例**　PVLDB 2018 · PDF 第 2 页 · Figure 2 · Q10 顺序优化  
[首选原图](chart-types/20/references/experiments/20_2018_Quickstep_F2.png) · [绘制分析与来源](chart-types/20/references/experiments/20_2018_Quickstep_F2.md)  
起点和终点从零计总时长。中间浮柱逐步衔接依次启用优化后的总耗时，未按此顺序进行的独立消融不能累加。

## [24 带区间的学习曲线](chart-types/24/guide.md)

**正文实例**　NeurIPS 2025 · PDF 第 8 页 · Figure 1 · 八任务学习曲线  
[首选原图](chart-types/24/references/experiments/24_2025_VDRL_F1.png) · [同图局部](chart-types/24/references/experiments/24_2025_VDRL_F1_detail.png) · [绘制分析与来源](chart-types/24/references/experiments/24_2025_VDRL_F1.md)  
八个任务按训练步数对齐。每个进度的中心线和阴影分别表示四个种子的平均回报和标准差，带宽不能当成置信区间。

## [25 蜂群图](chart-types/25/guide.md)

**正文实例**　LREC-COLING 2024 · PDF 第 5 页 · Figure 3  
[首选原图](chart-types/25/references/experiments/25_2024_Populations_F3.png) · [绘制分析与来源](chart-types/25/references/experiments/25_2024_Populations_F3.md)  
每个地方群体对应一个点，按区域分列。纵向读标准化指标，横向散开用于避让。零线给出全局参照，点间水平距离没有数值意义。

## [26 箱线图](chart-types/26/guide.md)

**正文实例**　PVLDB 18(11) 2025 · PDF 第 12 页 · Figure 6(b)  
[首选原图](chart-types/26/references/experiments/26_2025_Otaki_F6b_full.png) · [同图局部](chart-types/26/references/experiments/26_2025_Otaki_F6b.png) · [绘制分析与来源](chart-types/26/references/experiments/26_2025_Otaki_F6b.md)  
看完整图顶端图例和中间的 (b)。五档操作配比各放三种配置，箱体和中线分别给出四分位范围和中位数。原图须端取第 2 和第 98 百分位，新图需写清自己的定义。

## [27 小提琴图](chart-types/27/guide.md)

**正文实例**　COLING 2025 · PDF 第 6 页 · Figure 1 (top left)  
[首选原图](chart-types/27/references/experiments/27_2025_Reflections_F1_full.png) · [同图局部](chart-types/27/references/experiments/27_2025_Reflections_F1.png) · [绘制分析与来源](chart-types/27/references/experiments/27_2025_Reflections_F1.md)  
看左上分面。虚线分开模型组，镜像轮廓的宽度表示局部密度，内部短线和粗段保留中位数与四分位范围。平滑尾端不等于实际评分极值。

## [28 雨云图](chart-types/28/guide.md)

**正文实例**　INLG 2026 · PDF 第 6 页 · Figure 2  
[首选原图](chart-types/28/references/experiments/28_2026_Narratives_F2.png) · [绘制分析与来源](chart-types/28/references/experiments/28_2026_Narratives_F2.md)  
各行上侧的半密度、箱线和原始观测标记共用准确率横轴，可同时看分布形状、中心与离散程度。只在同一观测口径下对齐。

## [30 配对估计图](chart-types/30/guide.md)

**正文实例**　Frontiers in Psychology 2021 · PDF 第 8 页 · Figure 5A  
[首选原图](chart-types/30/references/experiments/30_2021_Learning_F5A.png) · [同图上下文](chart-types/30/references/experiments/30_2021_Learning_F5A_full.png) · [绘制分析与来源](chart-types/30/references/experiments/30_2021_Learning_F5A.md)  
看 A 的上下两层。上层连接每个对象的一对结果，下层用独立差值轴显示均差、区间、重采样分布和零线。只读个体变化可选 06。

## [31 经验累积分布](chart-types/31/guide.md)

**正文实例**　FAST 2026 · PDF 第 11 页 · Figure 9  
[首选原图](chart-types/31/references/experiments/2026_FAST_HATS_F9.png) · [绘制分析与来源](chart-types/31/references/experiments/2026_FAST_HATS_F9.md)  
三个负载共用方法图例和累计比例轴。横向按对数时延读阈值，纵向只放大累计分布高端，分母仍为全部有效时间窗观测。

## [32 经验互补累积分布](chart-types/32/guide.md)

**正文实例**　NSDI 2025 · PDF 第 12 页 · Figure 10  
[首选原图](chart-types/32/references/experiments/2025_NSDI_NDD_F10.png) · [绘制分析与来源](chart-types/32/references/experiments/2025_NSDI_NDD_F10.md)  
横向读更新时间，纵向用对数刻度读超阈比例。辅助线从同一尾部概率落到两条曲线和时间轴，适合比较罕见慢事件。

## [33 分位数曲线](chart-types/33/guide.md)

**正文实例**　USENIX ATC 2024 · PDF 第 12 页 · Figure 13  
[首选原图](chart-types/33/references/experiments/2024_USENIXATC_ScalaCache_F13-percentiles.png) · [绘制分析与来源](chart-types/33/references/experiments/2024_USENIXATC_ScalaCache_F13-percentiles.md)  
看右侧两图。横轴是等距排放的离散分位标签，纵轴是毫秒时延。每条线随分位次序连接同一配置，左边的归一化柱另有量纲。

## [35 强扩展曲线](chart-types/35/guide.md)

**正文实例**　Procedia Computer Science 2025 · PDF 第 4 页 · Figure 1  
[首选原图](chart-types/35/references/experiments/2025_ProcediaComputerScience_Leonardo_F1.png) · [绘制分析与来源](chart-types/35/references/experiments/2025_ProcediaComputerScience_Leonardo_F1.md)  
看左图。固定总工作量，横向按倍增的节点数排布，纵向为相对单节点的加速比。实测点与理想虚线的间隔显示扩展损失。

## [36 服务目标达标率曲线](chart-types/36/guide.md)

**正文实例**　MLSys 2025 · PDF 第 9 页 · Figure 7  
[首选原图](chart-types/36/references/experiments/2025_MLSys_SOLA_F7.png) · [绘制分析与来源](chart-types/36/references/experiments/2025_MLSys_SOLA_F7.md)  
横轴是每秒请求数，纵轴是联合达标比例。上下两排分别使用紧、松门限，列分工作负载，方法图例只占一行。

## [38 ROC 曲线](chart-types/38/guide.md)

**正文实例**　EMNLP 2025 · PDF 第 6 页 · Figure 2  
[首选原图](chart-types/38/references/experiments/38_2025_RuleDiscovery_F2.png) · [绘制分析与来源](chart-types/38/references/experiments/38_2025_RuleDiscovery_F2.md)  
用假阳性率和真阳性率构成两轴，每条线对应一个评分策略的阈值扫描。对角虚线提供随机判别参照，先核定正类再比较。

## [41 风险–覆盖率曲线](chart-types/41/guide.md)

**正文实例**　ICML 2019 · PDF 第 7 页 · Figure 2(a)  
[首选原图](chart-types/41/references/experiments/41_2019_SelectiveNet_F2a.png) · [同图上下文](chart-types/41/references/experiments/41_2019_SelectiveNet_F2a_full.png) · [绘制分析与来源](chart-types/41/references/experiments/41_2019_SelectiveNet_F2a.md)  
同一覆盖率下对比两种策略在保留样本上的错误率。点标明实际评价的覆盖档位，分母只含被接受的预测。

## [42 召回率随 K 变化的阶梯图](chart-types/42/guide.md)

**正文实例**　COLING 2020 · PDF 第 4 页 · Figure 1  
[首选原图](chart-types/42/references/experiments/42_2020_WikiUMLS_F1.png) · [绘制分析与来源](chart-types/42/references/experiments/42_2020_WikiUMLS_F1.md)  
候选深度按倍增顺序排布，离散点给出各方法的 Recall@K，原例每个查询只有一个真值。原图用线引导阅读，未测整数 K 不作插值，也不把折线当作实测阶梯。

## [44 马赛克图](chart-types/44/guide.md)

**正文实例**　Frontiers in Oncology 2025 · PDF 第 4 页 · Figure 1  
[首选原图](chart-types/44/references/experiments/44_2025_Smolar_F1.png) · [绘制分析与来源](chart-types/44/references/experiments/44_2025_Smolar_F1.md)  
两列宽度按各组样本量分配，列内高度表示本组构成。因此每块面积是其占全体的比例，格内百分数可用原始计数复核。

## [45 桑基图](chart-types/45/guide.md)

**正文实例**　EMNLP 2025 · PDF 第 9 页 · Figure 3  
[首选原图](chart-types/45/references/experiments/2025_EMNLP_CrossLingual_F3.png) · [绘制分析与来源](chart-types/45/references/experiments/2025_EMNLP_CrossLingual_F3.md)  
从左侧来源读到右侧目标，带宽表示本次分配量，颜色区分类别。图中每个目标只展示前四个来源，不能按全量守恒反推遗漏流量。

## [46 并行时间线](chart-types/46/guide.md)

**正文实例**　PVLDB 2024 · PDF 第 2 页 · Figure 1  
[首选原图](chart-types/46/references/experiments/2024_PVLDB_GENTI_F1.png) · [绘制分析与来源](chart-types/46/references/experiments/2024_PVLDB_GENTI_F1.md)  
每种方法用成对的 CPU 和 GPU 轨道，块端标起止时刻，同组上下重叠显示并行。各组时间尺度不同，跨组比较总时长须读数或重排。

## [47 火焰图](chart-types/47/guide.md)

**正文实例**　OSDI 2024 · PDF 第 5 页 · Figure 2  
[首选原图](chart-types/47/references/experiments/2024_OSDI_HongMeng_F2.png) · [绘制分析与来源](chart-types/47/references/experiments/2024_OSDI_HongMeng_F2.md)  
由下向上追踪调用深度，框宽对应累计 CPU 权重。局部框和引线标出热点，横向位置不表示程序执行时间。

## [48 屋顶线图](chart-types/48/guide.md)

**正文实例**　ICS 2025 · PDF 第 8 页 · Figure 1  
[首选原图](chart-types/48/references/experiments/2025_ICS_GPUModels_F1.png) · [绘制分析与来源](chart-types/48/references/experiments/2025_ICS_GPUModels_F1.md)  
双对数轴上，带宽斜线与不同精度的计算上限水平线限定性能边界。点位由内核的算术强度与实测吞吐决定，硬件分别成图。

## [V04 加权网络图](chart-types/V04/guide.md)

**正文实例**　Frontiers in Artificial Intelligence 2024 · PDF 第 6 页 · Figure 3  
[首选原图](chart-types/V04/references/experiments/2024_FrontAI_EHR_F3.png) · [绘制分析与来源](chart-types/V04/references/experiments/2024_FrontAI_EHR_F3.md)  
节点分角色，弯曲箭头给出发送方向，边宽和数字表达各方向消息总量。原图未说明节点按半径还是面积缩放，只借鉴已核实的边权。
