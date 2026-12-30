# (d) 通栏定量证据

**定量图入口**　[Performance 图型与实图](../../../../../performance/index.md) · [选型与淘汰](../../../../../performance/performance-chart-guidance.md#choose) · [7∶3 选组](../../../../../performance/performance-chart-guidance.md#usage-weights) · [5–8 pt 验收](../../../../../performance/performance-chart-guidance.md#physical)。本页方案保留分区任务及其上下文，局部实验形式按真实数据和可用空间重新选择。

[分区指南](../guide.md) · [分区原图](../references/index.md) · [整图模板](../../../frameworks/README.md) · [同源生成脚本](../../../frameworks/source/README.md)

## D_01_paired_plots

两组条件共享方法图例，可填入点图、柱图或有来源的区间。 画布为 502 × 100 pt。[PPTX](D_01_paired_plots.pptx) · [SVG](D_01_paired_plots.svg) · [PNG](D_01_paired_plots.png)

![(d) 并排实验图](D_01_paired_plots.png)

**并排版**　`d_title` 用粗体概括比较，`d_metric`、方法图例和横轴标签标明测量对象、单位与方向。**说明性文字（Explanatory Text）**用左右 `d_plot_i_facet` 说明各自条件，在相应点对或柱组旁标参照。**核心结论（Takeaway）**用加重的 `d_plot_i_delta` 或分面标题点出该条件下的发现。多个类别方向不一时分别指出，不能以最大差距概括全图。**纯图盲读**时，读者能否指着两侧同名类别说出变了什么条件、各自与谁比较、结果是否一致？

## D_02_bubble_rows

两个设置共用尺度、方法色与半径规则。数据区域留空，图例圆只标位置。 画布为 502 × 148 pt。[PPTX](D_02_bubble_rows.pptx) · [SVG](D_02_bubble_rows.svg) · [PNG](D_02_bubble_rows.png)

![(d) 双排气泡图](D_02_bubble_rows.png)

**气泡版**　上沿粗体标题给比较主题，方法和任务标签保持两排同序。**说明性文字（Explanatory Text）**在 `d_plot_i_facet` 写每排设置，在 `d_metric` 写圆心对应的指标、单位和方向，在 `d_size_variable` 及参考圆旁说明半径对应的量、单位与示例值。**核心结论（Takeaway）**在左侧设置名下用加重短语指出相对指定参照的变化或权衡。**纯图盲读**时，任选同列两组气泡，能否分清圆心高低与尺寸大小，指出哪项条件下发生了哪种变化？

## 如何替换

两版都只保留角色和坐标位置。图位数与真实独立对比组数分开计算。按[绘图工作流](../../../../../../figure-drawing-workflow/workflow.md)使用时，在已锁定的实验区内排入 4–5 组真实可比条件，不能为扩组增加宽、高或面积。共享色键按方法给出，不默认三个系列都存在。添加数轴刻度、数值口径和有明确参照的变化量后，移除不需要的槽位。图例初始圆只标位置，须依据实际尺度和图例值重绘。

### 将实际值映射到原生对象

[plot_geometry.mjs](plot_geometry.mjs) 是无数据、无外部依赖的 ES 模块，输出局部 pt，供论文自己的构建函数使用。每行是一个类别，每列是一个方法。每格给出 `{value}`，气泡另给 `secondary`，缺失格明确传 `null`。方法排序固定，图面不得把缺失画成零。

```js
import {axes, mapPlot, radius, gainPct} from './plot_geometry.mjs'
// 变量从本次稿件的已经核对过的记录取得。facetIndex 取 0 或 1。
const plan = mapPlot({
  frame: axes(layout, facetIndex), domain: [lower, upper],
  categories, methods, values, kind, step, k
})
if (plan.warnings.length) throw new Error(plan.warnings.join(' / '))
```

- `layout` 选 `paired` 或 `rows`，`kind` 选 `bar`、`point` 或 `bubble`。`step` 是组内中心间距，单位 pt。柱图必须包含零。可选 `pointRadius`、`barWidth`、`gap` 仅控制几何与遮挡检测。
- `ticks` 提供每个类别的位置，`grid` 返回四个刻度和相应 y 坐标，`marks` 逐项提供 `cx,cy,x,y,w,h`，点和气泡另有 `r`。按 `missing` 标明缺测。改变类别数时要重画刻度与类别名。图表左侧需给实际数字留白，必要时修改 `frame.left` 并同步更新轴线。
- 对半径编码，使用同一个正系数 `k`，图例也调用 `radius(secondary,k)`。以 `(cx,cy)` 读取主指标，在 `(x,y)` 放置等宽高的原生圆，另绘小圆心。用 `bar` 时用矩形表示相对零基准的长度。调用方按 `method` 映射颜色。独立组件相对页面加 (5,5)，默认整图的并排图加 (6,193)，使用自带局部绘图函数时不要重复叠加。
- `gainPct(value,baseline,'up')` 或 `'down'` 用于非负比例量，零分母返回 `null`。百分数的绝对差单独计算并写 pp。数轴范围不含观测、尺寸非法或行列不齐会报错。过近、可能裁切或零半径给出提醒，需调整间距、范围或统一缩放系数并复查。该模块不绘制置信区间，不解析论文，也不自动更新现成 PPTX。
