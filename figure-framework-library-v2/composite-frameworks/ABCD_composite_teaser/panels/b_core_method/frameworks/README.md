# (b) 方法与回路

[分区指南](../guide.md) · [分区原图](../references/index.md) · [整图模板](../../../frameworks/README.md) · [同源生成脚本](../../../frameworks/source/README.md)

## B_01_core_flow

横向的输入、机制与输出，核心内部留有两步操作位，反馈可整组删除。 画布为 266 × 187 pt。[PPTX](B_01_core_flow.pptx) · [SVG](B_01_core_flow.svg) · [PNG](B_01_core_flow.png)

![(b) 核心机制与可选反馈](B_01_core_flow.png)

## B_01 的图内文字

- **标题与元素标签**　`b_title` 标方法主题。把两行 `b_input_text_*` 换成任务对象与实际依赖，在 `b_output_example` 标可见产物。元素用常规字重，避免重复 Inputs、Output。
- **说明性文字（Explanatory Text）**　两处 `b_step_text_*` 写动词和作用对象，向下的箭头旁仅在必要时补传递物。若比较新旧做法，可把对应步骤改为左右对齐的“原操作及限制”和“新操作及好处”，移除暗示先后执行的箭头。虚线旁的 `b_feedback_label` 说明何时返回何物。
- **核心结论（Takeaway）**　在 `b_core_name` 用加重短语概括关键变化，如“计算一次，多路复用”。只在图中确有该关系时采用。Method 不放公式，不重复实验图或实测数值。
- **纯图盲读**　只给填好的组件，能否指出改动落在哪一步、如何改变输出，以及虚线是运行返回还是训练更新？删去回路时只验主路径。

## 如何替换

在 `panel_b` 内先改 `b_core_name` 与 `b_step_text_*`，再放输入、结果与关系。任务材料汇到 `b_entry`，输出沿右侧实线。原稿没有从结果直接返回主体的反馈时，删去 `b_feedback_route`、`b_feedback_route_tip` 及 `b_feedback_label`，或依据实际来源重连。线身和箭尖可分别移动，不会自动跟随节点。

这是对历史上方输入、主体交互、短部署箭头与独立更新通道的横向重组。默认两个操作只示意空间，允许替换为一个有意义的关系图。用照片时，操作与局部放大的细引线保持无箭头。
