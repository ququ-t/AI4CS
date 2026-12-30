# (a) 成对问题单元

**定量图入口**　[Performance 图型与实图](../../../../../performance/index.md) · [选型与淘汰](../../../../../performance/performance-chart-guidance.md#choose) · [7∶3 选组](../../../../../performance/performance-chart-guidance.md#usage-weights) · [5–8 pt 验收](../../../../../performance/performance-chart-guidance.md#physical)。本页方案保留分区任务及其上下文，局部实验形式按真实数据和可用空间重新选择。

[分区指南](../guide.md) · [分区原图](../references/index.md) · [整图模板](../../../frameworks/README.md) · [同源生成脚本](../../../frameworks/source/README.md)

## A_01_two_cases

共用输入、处理和结果的阅读顺序，两处着色标记不同的失效位置。 画布为 120 × 187 pt。[PPTX](A_01_two_cases.pptx) · [SVG](A_01_two_cases.svg) · [PNG](A_01_two_cases.png)

![(a) 两个瓶颈实例](A_01_two_cases.png)

## A_01 的图内文字

- **标题与元素标签**　`a_title` 加粗点题。两个 `*_route` 写不同触发条件，`*_role_0` 和 `*_role_2` 用短名标输入和实际结果。
- **说明性文字（Explanatory Text）**　上例默认强调中间操作，在 `a_case_A_role_1` 写受阻的动作及对象。下例默认强调结果，在 `a_case_B_role_2` 写实际落点，将预期放在情境行供对照。移动强调点时让文字和引线一起跟随。
- **核心结论（Takeaway）**　两个 `*_phrase` 同宽加重，分别点出操作受阻或结果偏离为何妨碍任务。别把情境名重复一遍。
- **纯图盲读**　只看成图，沿两条短引线能否分别找到哪个动作受限、哪个结果偏离预期，并说明两者后果？只有一例时核对保留的那条关系。

## 如何替换

展开 `panel_a` 后按 `a_case_A_*` 和 `a_case_B_*` 定位对象。替换情境名、三个过程位、强调色节点及其无箭头定位线，结论填在 `*_phrase`。两个强调位置可以变动。只有一个真实瓶颈时，移除第二组与分隔，重新居中其余内容。

采用历史双失败实例的对齐方式及原生文字框属性。图中的通用流程节点为新建占位，填图时应用任务对象、结构或运行片段替换它们。
