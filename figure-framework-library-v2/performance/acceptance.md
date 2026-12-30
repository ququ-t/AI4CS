# Performance 素材库交付与验收

[素材库首页](../index.html) · [按用途选图](index.md) · [逐图型统计及论文来源](report.md) · [检索进度](progress.csv) · [完整数据](index.json)

## 正文实例与选择偏好

[原 30 种图型](examples.md)各选一份已核实的正文实例，保留原文件、图号、页码和所有其他参考。26、27 从完整图进入，03、09 从目标局部进入。相对常用组 19 种，相对少用组 30 种含 V04，V01–V03 按需单独使用。见[完整权重规则](performance-chart-guidance.md#usage-weights)。

离线检查覆盖 30 份首选图与出处对应、19 / 30 / 3 分组、两组候选数不等时的十个等概率区间、组内顺序、单组选择、补充图型及空候选。对同一合格集合用相同种子可以重现结果。下面五个场景保留所有匹配候选，实际决定时才使用 `--eligible` 和 `--pick`。

## 改动范围与原文保留

从素材库首页的 Performance 入口进入[选图索引](index.md)。先确定主张和适用分区，再按目的、数据结构和空间筛选。阅读候选的具体做法，核对真实图、证据范围与缺失条件，最后复制工作模板。仅有首页参考的需求可用 `--source teaser`，要求两类严格参考同时存在可用 `--source both`。没有严格首页图时，可读正文图的统计编码，并单独核查首页空间是否容纳得下。

- [完整 Guidance](performance-chart-guidance.md) 开头 160,771 字节与[导入原文](../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-guidance.md)逐字节相同，SHA-256 为 `913bbc16672880068b3ea6153c824eced57e4f4318619b6a9cbb77e715a6b0de`。原文的示例值、操作步骤、替代条件、检索词、方法资料均保留。项目补充从[第十节](performance-chart-guidance.md#project)开始。独立图型页保留对应段落，跨章节引用改指共享文档的同一锚点。
- 在[整体指南](../framework-guide.md)、[分区索引](../subfigure-frameworks/frameworks-index.md)及对应分区入口补充调用条件。A4 评价整套系统，B3 在一致条件下比较路线，C1 定位瓶颈，C3 核对同一问题的变化，D2、D3、D4 分别核对各自应用的证据。D2、D3 的实例方案已取消预设分组柱。另接入[复合模板](../composite-frameworks/ABCD_composite_teaser/guide.md)的 (a) 量化诊断和 (d) 实验区。两种编号体系分开。
- 本次仅更新素材库。按用户要求暂缓 Workflow 修改。对照开始时的文件摘要，原工作流目录中 144 个文件和导入目录中 60 个文件均未改写。色卡只读，正式绘图[整图只选 X01–X10 中的一套](../framework-guide.md#color-card)。没有为具体论文生成新主图。

## 文件、计数与可恢复性

- 8 大类下 01–48 和补充 V01–V04 各有独立 `chart-types/<编号>/`。例如 [16 指南](chart-types/16/guide.md)同时指向[原样示意](chart-types/16/example.svg)、[工作模板](chart-types/16/template.svg)和[论文图索引](chart-types/16/references/index.md)。[三种组合](combinations/README.md)另存，合计 55 份原样 SVG。全部与导入包逐字节比对。原示例 PDF 在本机渲染时部分中文标签显示异常，保留原文件，可对读 Markdown 与分图 SVG。
- 52 份工作模板保留可编辑文本和独立图元，均按 X01 试排并渲染检查。须按目标数据重算标记、量程、排序、区间和增益，演示数据不自动更新。组合模板不会增加真实案例数量。
- 已分别检索 52 个首页方向和 52 个正文方向。**首页 22 种有 25 例，正文 52 种有 57 例**。另外有 16 条相近、1 条布局和 1 条附录记录。合计 100 条分析，来自 89 个不同的论文 PDF 地址。共 151 份 PNG、89 份裁切 PDF，包括局部与上下文。文件数不能代替案例数。
- 按来源分别计数，74 个方向有严格同型，另外 30 项首页检索结果作为历史记录保留。每一种均已有严格正文案例。[进度记录](progress.json)中 `source_status` 反映原始来源覆盖，`example_ready` 反映实际可用性。部分稀有图型来自较早文献、跨学科期刊和其他会议。相近图、布局和附录继续分开统计。
- 链接复查时，89 个论文全文地址均能返回 PDF。89 个归属链接中 80 个直接返回成功，9 个 DOI 的出版商页面对自动访问返回 403。这 9 个另核对了 Crossref 登记题名和可用全文，并在相关分析中补充登记信息链接。Quickstep 的登记题名为短题名，完整副标题按论文记录。外站可用性可能变化。

## 从入口实测候选

以下命令在本目录使用 Python 3.9 或更高版本执行。先从首页进入选图索引，再按[数据条件](performance-chart-guidance.md#decision)核对。每组检索都检查了候选图型页、真实裁片与分析文件、原始示意及模板。候选集合是供比较的起点，最终取舍取决于可用字段。

| 需求与检索参数 | 实测返回 | 如何排版及排除不适用项 | 对照实例 |
|---|---|---|---|
| B3 多方法、多数据集、多主干，`--data absolute --slot B3 --datasets multi --backbones multi --ratio 3` | 01、02、07、13、V01 | 主干分面，方法共用行头。值接近时用点位或带数值的矩阵。量纲不同分列，不能靠截断柱轴放大差距。 | [07 数值热力图](chart-types/07/references/experiments/Answerability-p6.md) |
| A4 性能与成本，`--data tradeoff --slot A4` | 16、17、18 | 同一配置形成一个点。仅在两目标方向明确时标出前沿。无第三个非负量时撤去气泡面积，无真实顺序时不连线。 | [16 前沿](chart-types/16/references/experiments/16_2025_CaMVo_F1L.md) · [17 气泡](chart-types/17/references/experiments/17_2020_GSM_F7.md) |
| 复合 (d) 敏感性，`--data sensitivity --slot "(d)"` | 21、22、23、24、V02 | 单有序参数先试折线，双参数网格先试热图。缺乏采样与插值依据时不连成曲面。只有训练过程和真实区间同时存在才选 24。 | [21 参数响应](chart-types/21/references/experiments/21_2025_LongBenchV2_F4.md) · [22 双参数](chart-types/22/references/experiments/22_2021_NASHPObench_F3.md) |
| C3 消融，`--data ablation --slot C3` | 01、05、19、20 | 有共同参照可按零线读得失，有开关配置可逐行对齐结果。只有沿同一路径逐步累积的增量才用瀑布图。19 缺严格首页图。 | [05 首页差值](chart-types/05/references/teaser/05_2026_IAD_F1.md) · [19 正文配置](chart-types/19/references/experiments/19_2025_DataCombination_F6A.md) |
| A4 长尾延迟，`--data tail --slot A4` | 31、32、33、34、36 | 逐请求观测可读累计或超阈比例。仅有分位点时保留原分位点。若要比较负载影响才引入吞吐轴，达标率还需统一门限和分母。31、32、33、36 缺严格首页图。 | [31 ECDF](chart-types/31/references/experiments/2026_FAST_HATS_F9.md) · [33 分位数](chart-types/33/references/experiments/2024_USENIXATC_ScalaCache_F13-percentiles.md) |

```sh
python query.py --data tradeoff --slot A4
python query.py --source both --intent 3
python query.py --data matrix --fields method,dataset,metric,score,unit
python verify.py
python verify.py --id 01 --width-pt 207
python verify.py --id 01 --width-pt 207 --scale 0.5
```

第二条只返回 16、17。第三条只返回 07。最后一条是刻意触发的反例，预期退出码为 1。

## 字号与质量检查

- [模板字号与可用宽度表](size-check.csv)按模板实际文本计算。基准 207 × 92 pt 下，52 份工作模板可见文字合计范围 5.6–7.3 pt。表中等比宽度下限向上、上限向下保留两位小数，适用于字号与比例均未修改的模板。01 在 207 pt 宽时为 5.9–6.35 pt，通过。再整体缩小一半后为 2.95–3.175 pt，正确提示重新排版。
- [离线验收脚本](verify.py)核对导入原文、14 种目的、图型条目、字段和步骤、55 份归档示意、52 份模板、检索方向、实际页码分类、素材路径、PNG 重复及五组调用。交付前另用图像解码器打开全部 PNG、渲染全部裁切 PDF，并检查新增和调整文档的本地链接与锚点。
- 脚本仅适用于本库当前的 SVG 结构。新增变换、外部样式、嵌套文字等需另做渲染核查。检查成稿时仍需计入全部缩放，在最终 PPTX 或论文 PDF 复核[所有可见文字 5–8 pt](performance-chart-guidance.md#physical)、图例遮挡、边界和真实数据来源。此次没有目标稿件，未对未来成稿作出字号或数据保证。
