# Performance 实验图绘制指南与示例

请先读 [performance-chart-guidance.md](performance-chart-guidance.md)。只需要加入素材库的文字说明时，这一个文件即可独立使用。

## 按问题选图

1. 先查第一至四节的证据条件、A／B／C／D 分区、字号与绘制规则，然后查看目录中的类别和图型。
2. 在 [performance-chart-examples.pdf](performance-chart-examples.pdf) 按编号看排版。第 1–8 页各一类，第 9 页为 V01–V04，第 10 页为给定截图数据的三种重排。每页带中英文图名或布局说明。
3. [index.json](index.json) 内 `intents` 把 14 个表达目的映射到图型，`charts` 是 48 种主图，`variants` 是 4 种补充画法，`worked_examples` 是 3 个排版案例。`groups` 按类别给出摘要段的行号。`section_anchor` 可回查主文，`markdown_lines` 为包含首尾的行号，编辑主文后须重新定位。
4. `svg/` 中有 [01.svg](svg/01.svg) 至 [48.svg](svg/48.svg)、[V01.svg](svg/V01.svg) 至 [V04.svg](svg/V04.svg)，另有 [case-1.svg](svg/case-1.svg)、[case-2.svg](svg/case-2.svg)、[case-3.svg](svg/case-3.svg)。全部保留矢量图形和文本对象。单图内使用 Inter 字体，环境缺字时可能回退至其他字体，请复查排版。

## 数据与字号

- 01–48、V01–V04 为绘制示例，不代表真实论文结论。文字中的计算小例与 SVG 可能选用不同的示意值。三个排版案例按所给图中的舍入分数计算差值，保留两组不同的预算与参照。文件中不含论文截图采集结果。
- SVG 是静态可编辑图，替换文本不会联动重算几何位置。使用真实结果时请重绘轴、标记、颜色、区间、图例和标签。未来论文实例应保存论文题名、PDF 页序、图号、子图号、指标和匹配理由，详见指南第八节。
- **图内所有可见文字在论文最终尺寸下为 5–8 pt。** 单图按 207 × 92 pt 试排，三个重排案例按 342 × 96.52 pt 试排。按 100% 原尺寸查看或打印 PDF。`size-check.csv` 按图列出 SVG 文字对象数、源字号和经 Inkscape 导出的 PDF 字号。换字体、插入总图、缩放或重新导出后要重新检查最终稿。
- 依赖图例或标尺的图型应连同其标题、单位与图注使用。`index.json` 中列出的示例字段提示数据结构，完整要求以指南各图的“所需数据”和“绘制步骤”为准。
