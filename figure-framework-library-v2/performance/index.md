# Performance 实验图素材库

[返回素材库](../index.html) · [整体框架](../framework-guide.md) · [分区方案](../subfigure-frameworks/frameworks-index.md) · [共享指南全文](performance-chart-guidance.md) · [论文来源与覆盖](report.md) · [机器索引](index.json)

主图需要回答“哪种配置、在什么条件下、相对谁、哪一项改变了多少”时，从这里选择。48 种主图、4 种补充画法和 3 个组合案例可跨分区调用。图型编号沿用 kit，和 A/B/C/D 分类、复合模板 (a)–(d)、各分区自己的方案序号分别使用。

**开始绘制前**　读[六步选图](performance-chart-guidance.md#choose)，写清主张，列出[实测值和可比集合](performance-chart-guidance.md#decision)。条件充分时用同一数据提出至少三种不同编码或组合。逐个打开图型页中的原文、示意、工作模板和真实论文实例，记录淘汰理由。符合定义的正文图可直接作为实例。最后核对[原空间与 4–5 组可比条件](performance-chart-guidance.md#budget)、[一图一套色卡](../framework-guide.md#color-card)及[全部文字 5–8 pt](performance-chart-guidance.md#physical)。数据门槛优先，勿预设柱图或哑铃。

**怎样读文件**　每个编号跳到独立说明。目录下 `example.svg` 保留 kit 原色，`template.svg` 是可编辑的 X01 试排副本，仍带演示标签。复制后按原数据重算位置和标尺。真实论文在 `references/index.md`，分开列出首页、正文、匹配等级及原图与分析。零命中仍可查检索词和原因。另看[三种等预算组合](combinations/README.md)、[整本示例 PDF](../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf)、[原始字号记录](../performance-chart-guidance-kit/performance-chart-guidance/size-check.csv)。

<a id="usage-groups"></a>

## 适配后按组选择

**[30 种图型首选论文图](examples.md)**　每种一例，可直接打开真实 PNG、上下文与绘制分析。正文与首页都能作为实图依据。下列分组是选图偏好，完整规则见[组间选择](performance-chart-guidance.md#usage-weights)。

**相对常用 · 19 种 · 70%**　01、05、07、08、10、11、13、14、16、17、21、22、23、29、34、37、39、40、43。

**相对少用 · 30 种 · 30%**　02、03、04、06、09、12、15、18、19、20、24、25、26、27、28、30、31、32、33、35、36、38、41、42、44、45、46、47、48、V04。

**按需使用 · 3 种 · 独立选择**　V01、V02、V03。

先保留能完整表达主张、数据匹配且排得下的图型。两组都有合格项才按 7∶3 选组，组内取最合适的图型。只有一组时直接选该组。V04 归相对少用组，V01–V03 按使用需要单独考虑。

```sh
python query.py --group less_common
python query.py --data absolute --slot B3
python query.py --eligible 02,01 --pick
python query.py --eligible 02,01 --pick --seed 41 --json
```

普通查询只列候选。`--eligible` 接受已核对的编号，按适配度由高到低排列。`--pick` 在这些编号与其他筛选条件的交集中选择一个，同组按输入顺序取首个。`--seed` 仅在需要复现时指定。`--group common / less_common / supplement` 可分组查看。结构化字段见 [index.json](index.json) 中的 `selection_policy`、各图型的 `usage_group` 和 `recommended_examples`。

<a id="purposes"></a>

## 从主张找到图型

1. **比较不同方法的性能**　比较实际高度与比例用 [01 分组柱](performance-chart-guidance.md#perf-01)。分数接近、方法名长或主要看排序用 [02 点图](performance-chart-guidance.md#perf-02)。有硬性目标并要显示余量时用 [04 子弹图](performance-chart-guidance.md#perf-04)。只有两个方法也不必固定使用哑铃。  
   图型与案例　[01](chart-types/01/guide.md) · [02](chart-types/02/guide.md) · [04](chart-types/04/guide.md)

2. **比较多维综合表现**　各项需保留原始单位用 [13 并列指标小图](performance-chart-guidance.md#perf-13)。少量方法有可信的统一归一规则，可用 [14 雷达图](performance-chart-guidance.md#perf-14) 看轮廓。配置多且要追踪同一条配置在多个维度的取舍时用 [15 平行坐标](performance-chart-guidance.md#perf-15)。  
   图型与案例　[13](chart-types/13/guide.md) · [14](chart-types/14/guide.md) · [15](chart-types/15/guide.md)

3. **展示性能与成本的权衡**　先画 [16 散点](performance-chart-guidance.md#perf-16) 展示同一配置下的成本和质量，符合支配定义时加前沿。第三个连续量确实有解释作用时用 [17 气泡散点](performance-chart-guidance.md#perf-17)，同一配置族按预算移动用 [18 有序连线散点](performance-chart-guidance.md#perf-18)。  
   图型与案例　[16](chart-types/16/guide.md) · [17](chart-types/17/guide.md) · [18](chart-types/18/guide.md)

4. **展示参数敏感性**　单个有序参数用 [21 折线或阶梯](performance-chart-guidance.md#perf-21)，两个离散参数用 [22 网格](performance-chart-guidance.md#perf-22)。横轴是训练进度且关心到达目标的速度时，改用 [24 学习曲线](performance-chart-guidance.md#perf-24)，不要把独立超参数实验连成一次训练。  
   图型与案例　[21](chart-types/21/guide.md) · [22](chart-types/22/guide.md) · [24](chart-types/24/guide.md)

5. **展示消融实验**　同一完整模型分别去掉一个部件时，用 [05 差值条](performance-chart-guidance.md#perf-05) 或 [01 柱状图](performance-chart-guidance.md#perf-01)。同时变化多个开关时用 [19 开关矩阵](performance-chart-guidance.md#perf-19)。按固定顺序逐步加入、且每一步都真实测量时才用 [20 瀑布图](performance-chart-guidance.md#perf-20)。  
   图型与案例　[05](chart-types/05/guide.md) · [01](chart-types/01/guide.md) · [19](chart-types/19/guide.md) · [20](chart-types/20/guide.md)

6. **展示变化前后**　两端原值和差距同样重要时用 [03 哑铃图](performance-chart-guidance.md#perf-03)。多个个体的变化方向和名次交叉用 [06 斜率图](performance-chart-guidance.md#perf-06)。每个样本均已配对且希望展示总体变化的精度时用 [30 配对估计图](performance-chart-guidance.md#perf-30)。  
   图型与案例　[03](chart-types/03/guide.md) · [06](chart-types/06/guide.md) · [30](chart-types/30/guide.md)

7. **展示数值分布**　需要看到每次运行用 [25 蜂群](performance-chart-guidance.md#perf-25)。方法多且关注中位数和四分位距用 [26 箱线](performance-chart-guidance.md#perf-26)。分布形状有意义用 [27 小提琴](performance-chart-guidance.md#perf-27)，还要核验个体点用 [28 雨云](performance-chart-guidance.md#perf-28)。只有点估计与区间时用 [29 点区间图](performance-chart-guidance.md#perf-29)。  
   图型与案例　[25](chart-types/25/guide.md) · [26](chart-types/26/guide.md) · [27](chart-types/27/guide.md) · [28](chart-types/28/guide.md) · [29](chart-types/29/guide.md)

8. **展示长尾性能**　固定阈值看合格比例用 [31 ECDF](performance-chart-guidance.md#perf-31)，看超标概率用 [32 CCDF](performance-chart-guidance.md#perf-32)。固定百分位比较实际量用 [33 分位数曲线](performance-chart-guidance.md#perf-33)。跨负载看服务质量用 [34 吞吐与时延](performance-chart-guidance.md#perf-34) 或 [36 达标率](performance-chart-guidance.md#perf-36)，固定工作量比较设备收益用 [35 强扩展](performance-chart-guidance.md#perf-35)。  
   图型与案例　[31](chart-types/31/guide.md) · [32](chart-types/32/guide.md) · [33](chart-types/33/guide.md) · [34](chart-types/34/guide.md) · [36](chart-types/36/guide.md) · [35](chart-types/35/guide.md)

9. **展示多方法、多数据集结果**　看每格原值用 [07 数值热力图](performance-chart-guidance.md#perf-07) 或 [V01 数值表](performance-chart-guidance.md#v01)。看相对基线的变化用 [08 差值热力图](performance-chart-guidance.md#perf-08)。重点是正值量级用 [09 气泡矩阵](performance-chart-guidance.md#perf-09)。任务很多时按问题从 [10 输赢比例](performance-chart-guidance.md#perf-10)、[11 逐实例散点](performance-chart-guidance.md#perf-11)、[12 接近最佳的覆盖率](performance-chart-guidance.md#perf-12) 中选。  
   图型与案例　[07](chart-types/07/guide.md) · [V01](chart-types/V01/guide.md) · [08](chart-types/08/guide.md) · [09](chart-types/09/guide.md) · [10](chart-types/10/guide.md) · [11](chart-types/11/guide.md) · [12](chart-types/12/guide.md)

10. **展示组成比例**　多种方法的开销构成用 [43 堆叠条](performance-chart-guidance.md#perf-43)，保留总量或归一至 100% 按问题确定。一个总量的少数部分可用 [V03 饼图或环图](performance-chart-guidance.md#v03)。两个分类维度的联合占比用 [44 马赛克图](performance-chart-guidance.md#perf-44)。  
   图型与案例　[43](chart-types/43/guide.md) · [V03](chart-types/V03/guide.md) · [44](chart-types/44/guide.md)

11. **展示资源流动**　分流、汇合与损失量能逐边核实时用 [45 桑基图](performance-chart-guidance.md#perf-45)。若关注通信拓扑、回路或繁忙链路，用 [V04 网络图](performance-chart-guidance.md#v04)。只有节点总量时无法还原路径。  
   图型与案例　[45](chart-types/45/guide.md) · [V04](chart-types/V04/guide.md)

12. **展示计算过程及并行关系**　有时间戳，用 [46 时间线](performance-chart-guidance.md#perf-46) 解释重叠与等待。手头是采样调用栈时，用 [47 火焰图](performance-chart-guidance.md#perf-47) 回答热点问题。要解释算力和带宽限制，用 [48 屋顶线图](performance-chart-guidance.md#perf-48)。后两种图不能还原并行时序。  
   图型与案例　[46](chart-types/46/guide.md) · [47](chart-types/47/guide.md) · [48](chart-types/48/guide.md)

13. **展示空间分布或双变量响应**　对于空间坐标或两个连续参数，寻找等值区域用 [23 等高线](performance-chart-guidance.md#perf-23)。峰谷形状本身是重点时用 [V02 三维曲面](performance-chart-guidance.md#v02)。若网格稀疏、只认可实测位置，选 [22 双参数热力图](performance-chart-guidance.md#perf-22)。  
   图型与案例　[23](chart-types/23/guide.md) · [V02](chart-types/V02/guide.md) · [22](chart-types/22/guide.md)

14. **展示分类性能**　固定阈值看错分方向用 [37 混淆矩阵](performance-chart-guidance.md#perf-37)。在控制误报下看检出能力用 [38 ROC](performance-chart-guidance.md#perf-38)，在控制召回下看预测正例的可信程度用 [39 PR](performance-chart-guidance.md#perf-39)。置信度和实际频率是否一致用 [40 校准曲线](performance-chart-guidance.md#perf-40)，允许拒答用 [41 风险与覆盖率](performance-chart-guidance.md#perf-41)，按检索深度比较召回用 [42 Recall@K](performance-chart-guidance.md#perf-42)。  
   图型与案例　[37](chart-types/37/guide.md) · [38](chart-types/38/guide.md) · [39](chart-types/39/guide.md) · [40](chart-types/40/guide.md) · [41](chart-types/41/guide.md) · [42](chart-types/42/guide.md)

<a id="slots"></a>

## 按分区与空间筛选

**[A4](../subfigure-frameworks/A_system_overview/A4_evidence/guide.md)**　把 A2 的完整配置和 A3 的输出类型带入底部通栏。横向对齐各条件，多主干分行。同一系统的结果原值可看 01、07、13，质量与成本看 16–18，负载与强扩展查 34–36。阶段开销能解释代价，不能单独证明系统整体效果。

**[B3](../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md)**　共同接住 B1 与 B2，先锁定目标、输入、协议、预算和逐行的参照配置。通栏中原值可试 01、02、07，成对变化查 03、05、08，偏好、逐任务胜负与接近最优的范围查 10–12。只在需要解释结构作用且有控制实验时加 19 或 29。

**[C1](../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md)**　有测量时定位问题发生在哪类对象、哪个条件或资源环节。窄栏按行对齐异常与参照，用 07 或 37 定位错误，25–28 查分布，31–33 查尾部，43、46–48 查资源成因线索。保留问题分母给 C3。仅有定性实例时不补统计图。

**[C3](../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md)**　在同一右栏合并改善状态与验证。沿用 C1 的对象、阈值与分母，先核对 C2 改了什么。上下对齐实例与窄图，端点对照看 03，直接差距看 05，目标错误看 37，超标或达标看 32、36。归因另查 19、29、30 所需的控制和样本。

**[D2](../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md)**　右上应用在输出旁留局部短图，注明本次调用的条件、指标与分母。少量方法可看 02，门槛看 04，参照变化看 05，检索深度看 42。与 D3 可共享 D1 的配置名，不共用未经核对的分母或结果。

**[D3](../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md)**　右下应用单独对应 D1 的调用方式和本地结果。与 D2 同形时可对齐图例或行头。优先考虑 02、04、05 等短图，多个条件可查 07，分类与检索查 37–42。两个应用可以用同一图型，但不可用上一项的测量替本项作证。

**[D4](../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md)**　底部宽区仍是第三项独立应用。把该应用的输入、作用、输出与本地证据并置。条件矩阵看 07–09，互补指标看 13，资源权衡看 16–18。只有真实过程记录才查 46。不要混入 D2、D3 的分数凑成全图总榜。

**[(a)](../composite-frameworks/ABCD_composite_teaser/panels/a_bottlenecks/guide.md)**　仅在需要定位实测瓶颈时借用 C1 的短图。在左栏把对象、失败条件与读数相邻放置，07、32、37、43 可分别查异常格、长尾、错误和占比。主比较交给 (d)。

**[(d)](../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)**　先核对 (a) 的具体困难和 (b) 的受测版本，(c) 的支持符号不替代分数。在底部固定横带按条件或主干分面。多基准查 07–09、13、V01，差值查 05、08，代价查 16–18，开关查 19，训练过程查 24。旧组件提供容器，不能预定赢家。历史 DPara 的半径正比仅适用于明确要求的复现，09、17 新稿默认面积正比。

<a id="lookup"></a>

## 按数据、版面和素材位置检索

在本目录运行 [query.py](query.py)，只需要 Python 标准库。编号、中文名、英文名、别名、原文检索词、示例字段和用途均可查。默认列出满足条件的候选，给出数据门槛、说明和模板路径。加 `--json` 获取字段、四步画法、真实原图和分析路径。索引路径从本目录起算，单份 records.json 的简短路径从其所在目录起算。

```text
python query.py 08
python query.py "Cleveland"
python query.py --intent 9 --slot B3 --datasets multi --backbones multi --ratio 3
python query.py --data tradeoff --metrics multi --source both
python query.py --data ablation --source experiments
python query.py --data tail --slot A4
python query.py --data matrix --fields method,dataset,metric,score,unit
python query.py --source teaser --match related --json
```

- `--intent 1…14` 对应上方序号。每条目的 `intent_ids` 保留 kit 原始映射。交叉选型时可以按下列 `--data` 补查，避免漏掉不同目的下同样可用的表达。
- `--metrics`、`--datasets`、`--backbones` 用 `single` 或 `multi`。判定单位是一幅候选图内部的比较。多任务可来自同一数据集。单一指标的区间、重复种子和输入条件不算多个指标。多主干只有在数据口径清楚、分行或分面后仍能比较时才合用。单图不支持多主干时，先分别筛选，再用 [13](chart-types/13/guide.md) 组织同构分面。
- `--ratio` 为保留给数据和标注的宽高比。粗筛以 0.85 以下为窄区、1.8 以上为宽区，中间为近方形，亦可直接给 `--shape compact / square / wide`。这些是检索建议，不改变整图。等比例坐标、圆形或方阵进入宽带时，留方形子区并共享图例，不能拉伸。
- `--source teaser / experiments / both / appendix` 按实际页内位置过滤，默认只看严格匹配。可改用 `--match related / layout / any`。附录独立过滤。首页未命中情况保留在[104 项来源记录](progress.csv)。
- `--fields` 只做示例字段齐备检查。先把数据列映射到索引字段，允许从有来源的真实列计算派生量，仍须人工核对单位、统计前提和缺失类型。不要把词面匹配当作证据通过。

### 数据组织标签

- `category`　绝对性能 绝对水平 方法比较 资源开销　[01](chart-types/01/guide.md) · [02](chart-types/02/guide.md) · [04](chart-types/04/guide.md)
- `paired`　相对提升 差距 配对　[03](chart-types/03/guide.md) · [05](chart-types/05/guide.md) · [06](chart-types/06/guide.md) · [08](chart-types/08/guide.md) · [10](chart-types/10/guide.md) · [11](chart-types/11/guide.md) · [30](chart-types/30/guide.md)
- `threshold`　阈值 服务目标　[04](chart-types/04/guide.md) · [36](chart-types/36/guide.md)
- `delta`　改善 贡献 消融 差值　[05](chart-types/05/guide.md) · [08](chart-types/08/guide.md) · [19](chart-types/19/guide.md) · [20](chart-types/20/guide.md) · [29](chart-types/29/guide.md)
- `matrix`　多数据集 多方法 逐格读数　[07](chart-types/07/guide.md) · [08](chart-types/08/guide.md) · [09](chart-types/09/guide.md) · [V01](chart-types/V01/guide.md)
- `tasks`　多任务 胜率 覆盖　[10](chart-types/10/guide.md) · [11](chart-types/11/guide.md) · [12](chart-types/12/guide.md)
- `metrics`　多指标 综合表现　[13](chart-types/13/guide.md) · [14](chart-types/14/guide.md) · [15](chart-types/15/guide.md)
- `tradeoff`　资源开销 性能权衡 质量与成本 效率　[16](chart-types/16/guide.md) · [17](chart-types/17/guide.md) · [18](chart-types/18/guide.md)
- `switches`　组合开关 消融　[19](chart-types/19/guide.md)
- `stages`　累加 逐步加入　[20](chart-types/20/guide.md)
- `parameter`　敏感性　[21](chart-types/21/guide.md) · [22](chart-types/22/guide.md) · [23](chart-types/23/guide.md) · [V02](chart-types/V02/guide.md)
- `grid`　参数网格 双变量　[22](chart-types/22/guide.md) · [23](chart-types/23/guide.md) · [V02](chart-types/V02/guide.md)
- `training`　训练 收敛　[24](chart-types/24/guide.md)
- `runs`　重复实验 统计分布 不确定性　[25](chart-types/25/guide.md) · [26](chart-types/26/guide.md) · [27](chart-types/27/guide.md) · [28](chart-types/28/guide.md) · [29](chart-types/29/guide.md) · [30](chart-types/30/guide.md)
- `requests`　分布 长尾延迟 请求 延时　[31](chart-types/31/guide.md) · [32](chart-types/32/guide.md) · [33](chart-types/33/guide.md)
- `load`　负载 扩展性 性能权衡　[34](chart-types/34/guide.md) · [35](chart-types/35/guide.md) · [36](chart-types/36/guide.md)
- `classification`　分类　[37](chart-types/37/guide.md) · [38](chart-types/38/guide.md) · [39](chart-types/39/guide.md) · [40](chart-types/40/guide.md) · [41](chart-types/41/guide.md)
- `retrieval`　检索　[42](chart-types/42/guide.md)
- `parts`　份额 构成 资源开销　[43](chart-types/43/guide.md) · [44](chart-types/44/guide.md) · [V03](chart-types/V03/guide.md)
- `flow`　资源流向 通信 开销　[45](chart-types/45/guide.md) · [V04](chart-types/V04/guide.md)
- `profile`　系统 瓶颈 资源开销　[46](chart-types/46/guide.md) · [47](chart-types/47/guide.md) · [48](chart-types/48/guide.md)
- `absolute`　多方法多数据集比较 绝对性能　[01](chart-types/01/guide.md) · [02](chart-types/02/guide.md) · [07](chart-types/07/guide.md) · [13](chart-types/13/guide.md) · [V01](chart-types/V01/guide.md)
- `ablation`　消融实验　[01](chart-types/01/guide.md) · [05](chart-types/05/guide.md) · [19](chart-types/19/guide.md) · [20](chart-types/20/guide.md)
- `sensitivity`　参数敏感性 训练动态　[21](chart-types/21/guide.md) · [22](chart-types/22/guide.md) · [23](chart-types/23/guide.md) · [24](chart-types/24/guide.md) · [V02](chart-types/V02/guide.md)
- `tail`　尾时延 长尾延迟　[31](chart-types/31/guide.md) · [32](chart-types/32/guide.md) · [33](chart-types/33/guide.md) · [34](chart-types/34/guide.md) · [36](chart-types/36/guide.md)
- `cost`　性能与成本权衡　[16](chart-types/16/guide.md) · [17](chart-types/17/guide.md) · [18](chart-types/18/guide.md)
- `relative`　相对基准变动　[05](chart-types/05/guide.md) · [08](chart-types/08/guide.md) · [11](chart-types/11/guide.md)
- `distribution`　统计分布　[25](chart-types/25/guide.md) · [26](chart-types/26/guide.md) · [27](chart-types/27/guide.md) · [28](chart-types/28/guide.md) · [31](chart-types/31/guide.md) · [32](chart-types/32/guide.md) · [33](chart-types/33/guide.md)

<a id="types"></a>

## 按图型编号与中英文名浏览

### [方法对照与配对变化](performance-chart-guidance.md#group-01)

- [01 分组柱状图](chart-types/01/guide.md) · 相对常用 · Grouped bars　每个类别内有几根从相同零点出发的并排柱。
- [02 克利夫兰点图](chart-types/02/guide.md) · 相对少用 · Cleveland dot plot　每个名称对应数轴上的一个位置，点到轴端的长度不编码数值。
- [03 哑铃图](chart-types/03/guide.md) · 相对少用 · Dumbbell plot　每一行有两个不同身份的端点和一条连接它们的短线。
- [04 子弹图](chart-types/04/guide.md) · 相对少用 · Bullet graph　一根主条上叠加横截主条的参照刻线，可含分档底带。
- [05 零心差值条](chart-types/05/guide.md) · 相对常用 · Diverging delta bars　条从同一条零线向相反方向展开，数值是相对参照的变化。
- [06 斜率图](chart-types/06/guide.md) · 相对少用 · Slopegraph　两列状态共用纵轴，线跟踪对象，交叉表示相对次序变化。

### [跨数据集，保留差异和覆盖面](performance-chart-guidance.md#group-02)

- [07 数值热力图](chart-types/07/guide.md) · 相对常用 · Annotated heatmap　两条类别轴构成规则方格，格内有数字，颜色代表得分。
- [08 差值热力图](chart-types/08/guide.md) · 相对常用 · Diverging heatmap　行列定位实验条件，中性中心表示零差，正负区使用不同色相。
- [09 气泡矩阵](chart-types/09/guide.md) · 相对少用 · Bubble matrix　圆心严格落在类别网格交点，大小承载第三个变量。
- [10 胜／平／负占比图](chart-types/10/guide.md) · 相对常用 · Win–tie–loss bars　一条对应一个对手，三段表示同一批比较的三类互斥结果。
- [11 对角线对照散点图](chart-types/11/guide.md) · 相对常用 · Parity plot　横纵轴是同一量的两次测量，存在 y = x 参考线。
- [12 性能剖面图](chart-types/12/guide.md) · 相对少用 · Performance profile　横轴从相对最优的 1 倍起，纵轴为任务覆盖率，曲线单调上升。

### [多指标与成本权衡](performance-chart-guidance.md#group-03)

- [13 并列指标小图](chart-types/13/guide.md) · 相对常用 · Small multiples　多幅同构小图通过共同的行、列、轴或图例关联。
- [14 雷达图](chart-types/14/guide.md) · 相对常用 · Radar chart　每根辐射轴是一项连续能力，点的半径表示数值。区别于按圈层表示方法、扇区打勾的能力环。
- [15 平行坐标图](chart-types/15/guide.md) · 相对少用 · Parallel coordinates　每个指标各有一条竖轴，每条横跨多轴的线绑定一个配置。
- [16 帕累托前沿散点图](chart-types/16/guide.md) · 相对常用 · Pareto frontier　横纵轴分别为两个目标，突出没有其他观测点同时占优的边界。
- [17 气泡散点图](chart-types/17/guide.md) · 相对常用 · Bubble scatterplot　两个数值轴决定圆心，第三个数值决定气泡面积。
- [18 有序连线散点图](chart-types/18/guide.md) · 相对少用 · Connected scatterplot　两个连续量确定位置，第三个有序变量决定连线顺序。

### [消融、敏感性与收敛](performance-chart-guidance.md#group-04)

- [19 开关矩阵与结果条](chart-types/19/guide.md) · 相对少用 · Ablation matrix + bars　一侧开关点阵与另一侧实测条逐行对齐。上方仅表示集合计数的 UpSet 图只能借鉴布局。
- [20 瀑布图](chart-types/20/guide.md) · 相对少用 · Waterfall chart　首尾从零起，中间各条连接连续两次总值。
- [21 参数响应折线图](chart-types/21/guide.md) · 相对常用 · Sensitivity curve　横轴为实际取值，点是控制其他条件后的响应，曲线连接同一方法。
- [22 双参数热力图](chart-types/22/guide.md) · 相对常用 · Parameter grid　两个轴都是可控制的实验参数，色块表示响应。
- [23 等高线图](chart-types/23/guide.md) · 相对常用 · Contour plot　等值线连接相同响应水平，轴是连续参数。
- [24 带区间的学习曲线](chart-types/24/guide.md) · 相对少用 · Learning curve + band　横轴为训练进度，中心线与上下带来自同一进度的重复测量。

### [重复实验与不确定性](performance-chart-guidance.md#group-05)

- [25 蜂群图](chart-types/25/guide.md) · 相对少用 · Beeswarm plot　同组点沿非数值方向避让，每个实际观测占一个点。
- [26 箱线图](chart-types/26/guide.md) · 相对少用 · Box plot　箱体编码四分位距，箱内横线编码中位数，箱外有须和可能的离群点。
- [27 小提琴图](chart-types/27/guide.md) · 相对少用 · Violin plot　同一条数值轴两侧有镜像平滑轮廓，最宽处表示密度高。
- [28 雨云图](chart-types/28/guide.md) · 相对少用 · Raincloud plot　单侧密度、摘要标记和原始点沿同一数轴平行排列。
- [29 点区间图／森林图](chart-types/29/guide.md) · 相对常用 · Dot and whisker plot　每行有一个点估计和对应上下界，通常共用一条无差异参考线。
- [30 配对估计图](chart-types/30/guide.md) · 相对少用 · Paired estimation plot　一侧有逐对原值连线，另一侧为配对效应及其区间，有时带自助分布。

### [长尾、负载与扩展性](performance-chart-guidance.md#group-06)

- [31 经验累积分布](chart-types/31/guide.md) · 相对少用 · ECDF　横轴为阈值，纵轴为小于等于该阈值的累计比例，阶梯向上。
- [32 经验互补累积分布](chart-types/32/guide.md) · 相对少用 · CCDF　从较高比例逐步下降，纵轴标出超出概率，尾段常使用对数轴。
- [33 分位数曲线](chart-types/33/guide.md) · 相对少用 · Quantile curve　横轴为分位等级，纵轴为时延等实际量，沿给定分位读取性能。
- [34 吞吐与时延曲线](chart-types/34/guide.md) · 相对常用 · Throughput–latency curve　横轴为实测吞吐，纵轴为时延，每个点代表不同负载下的一次测量。
- [35 强扩展曲线](chart-types/35/guide.md) · 相对少用 · Strong scaling　设备数量对加速倍数，理想与实测同时出现，工作总量固定。
- [36 服务目标达标率曲线](chart-types/36/guide.md) · 相对少用 · SLO attainment curve　横轴为外部负载，纵轴为符合条件的占比，常配指定的目标水平线。

### [分类、检索与选择性预测](performance-chart-guidance.md#group-07)

- [37 混淆矩阵](chart-types/37/guide.md) · 相对常用 · Confusion matrix　行列分别是真值和预测类别，非对角格具有明确的错分方向。
- [38 ROC 曲线](chart-types/38/guide.md) · 相对少用 · ROC curve　横轴假阳性率，纵轴真阳性率，常有左下到右上的参考对角线。
- [39 精确率–召回率曲线](chart-types/39/guide.md) · 相对常用 · Precision–recall curve　横轴召回，纵轴精确率，曲线由判定阈值或检索截断变化产生。
- [40 可靠性图／校准曲线](chart-types/40/guide.md) · 相对常用 · Reliability diagram　两轴分别是预测概率和观测频率，理想对角线旁是逐箱统计点。
- [41 风险–覆盖率曲线](chart-types/41/guide.md) · 相对少用 · Risk–coverage curve　横轴为实际接纳份额，纵轴为接纳集合内部的损失或错误率。
- [42 召回率随 K 变化的阶梯图](chart-types/42/guide.md) · 相对少用 · Recall@K　横轴是候选深度 K，纵轴是按明确定义统计的召回，阶梯或离散点随 K 展开。

### [系统开销、资源流向与时间](performance-chart-guidance.md#group-08)

- [43 分段堆叠条](chart-types/43/guide.md) · 相对常用 · Stacked bars　同一条内有相邻的组成段，段长合计表示总量或 100%。
- [44 马赛克图](chart-types/44/guide.md) · 相对少用 · Mosaic plot　分组列宽随组大小改变，列内分割高度表达条件比例。
- [45 桑基图](chart-types/45/guide.md) · 相对少用 · Sankey diagram　带子从来源分支并在去向合并，带宽有统一的数量尺度。
- [46 并行时间线](chart-types/46/guide.md) · 相对少用 · Gantt / trace timeline　多条资源轨道共用时间轴，块左端和右端分别对应真实起止时刻。
- [47 火焰图](chart-types/47/guide.md) · 相对少用 · CPU flame graph　层叠矩形体现调用深度，宽度对应累计样本权重，横向没有连续时间刻度。
- [48 屋顶线图](chart-types/48/guide.md) · 相对少用 · Roofline plot　通常是双对数轴，斜向带宽线接水平算力线，实测算子落在同一坐标系内。

### [补充画法](performance-chart-guidance.md#more)

- [V01 纯数值矩阵／数值表格](chart-types/V01/guide.md) · 按需使用 · Numeric results table　数据格依靠对齐的数字和少量强调可独立读值，无连续色阶也能还原数值。
- [V02 三维曲面图](chart-types/V02/guide.md) · 按需使用 · 3D response surface　两个参数定义水平位置，高度表达第三个连续响应，局部面片连接有依据的邻点。
- [V03 饼图／环图](chart-types/V03/guide.md) · 按需使用 · Pie or donut chart　一个圆周按同一总量的份额分成扇区，中心可留白标注总量。
- [V04 加权网络图](chart-types/V04/guide.md) · 相对少用 · Weighted network　节点代表实体，边的方向与粗细对应实际通信，允许回路与多对多。

## 调用与维护

[检索进度 JSON](progress.json) · [全量选图索引](index.json) · [调用测试](acceptance.md) · [计算标注](performance-chart-guidance.md#compare-values) · [模板字号与插入宽度](size-check.csv) · [逐型原图数量](report.md) · [导入包说明](../performance-chart-guidance-kit/performance-chart-guidance/README.md)

保留原 kit 作为导入校验源。图型文件夹中的 `references/records.json` 分方向存检索词、未纳入原因和实物清单。`source_status=gap` 仅记录某个来源未命中。`status=optional` 且 `example_ready=True` 表示正文案例已满足使用要求，无须继续查首页。补充素材前先核对已有图号、子图和推荐理由。更新后同步图型页、索引和统计，重新运行校验。
