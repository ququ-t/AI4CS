# V01 纯数值矩阵／数值表格 · Numeric results table

[选图入口](../../index.md) · [原文定位](../../performance-chart-guidance.md#v01) · [六步选择](../../performance-chart-guidance.md#choose) · [图元换算](../../performance-chart-guidance.md#geometry) · [成稿检查](../../performance-chart-guidance.md#physical)

[原样示意](example.svg) · [工作模板](template.svg) · [真实论文与来源](references/index.md) · [示例图册第 9 页](../../../performance-chart-guidance-kit/performance-chart-guidance/performance-chart-examples.pdf#page=9)

**选用分组**　[按需使用](../../performance-chart-guidance.md#usage-weights)。单独按数据与版面需要使用，不参与 7∶3 分配。

**先核材料**　[展示多方法、多数据集结果](../../performance-chart-guidance.md#intent)。字段可用 method, metric, unit, value, direction。以原文对观测单位、缺测与比较口径的要求为准。

**可用分区**　[A4](../../../subfigure-frameworks/A_system_overview/A4_evidence/guide.md) · [B3](../../../subfigure-frameworks/B_method_comparison/B3_comparative_evidence/guide.md) · [C1](../../../subfigure-frameworks/C_problem_solution/C1_problem_diagnosis/guide.md) · [C3](../../../subfigure-frameworks/C_problem_solution/C3_improvement_evidence/guide.md) · [D2](../../../subfigure-frameworks/D_capability_expansion/D2_application_1/guide.md) · [D3](../../../subfigure-frameworks/D_capability_expansion/D3_application_2/guide.md) · [D4](../../../subfigure-frameworks/D_capability_expansion/D4_application_3/guide.md) · [(d)](../../../composite-frameworks/ABCD_composite_teaser/panels/d_experimental_evidence/guide.md)。通用。首页严格匹配 1，正文严格匹配 1。附录、相近图型和布局见各自记录。

**编辑方法**　复制模板，按[替换规则](../../performance-chart-guidance.md#library-svg)重新绑定全部图元并重算几何。原值仅作演示。单图在 207.0 × 92.0 pt 试排，原图册记录为 6.35–6.5 pt。新稿要重查所有缩放与实际渲染。模板采用 X01，全图换卡时同步替换文字、描边、填充和图例。

## 逐项说明

<a id="v01"></a>

### V01　纯数值矩阵／数值表格（Numeric results table）

`numeric_matrix`　建议版面 通用　方法资料 [R02](../../performance-chart-guidance.md#ref-02)

**性能重点与适用场景**　突出精确数值、同一条件下的方法比较与缺项。适合任务和方法都多、指标量纲不同或微小差异需要读到小数位的情况，也适合首页中形状狭长的结果区。

**所需数据**　需要方法 × 任务的完整结果、各列指标、单位和方向、显示精度、缺失含义。按真实配置保留模型与预算的层级表头。

**绘制步骤**

1. 让长方法名作行头，短任务名作列头。若任务名更长就转置。同一数据集下有多指标时将上层表头跨列，下层写指标及 ↑ 或 ↓。
2. 各数值列使用等宽数字并按小数点或右边界对齐。列内统一精度，列间单位各自注明。把未测、失败和不适用显式区分，避免用 0 填空。
3. 只在可比列内按真实精度判断最优和次优，依据图例用粗体、下划线或浅底标记，处理并列。上下分组用细线和间距，省略逐格重框。
4. 需要差值时在对应原值旁加 Δ 列或其下加 Δ 行，给单位和参照。指标方向不同的列不共享颜色映射，跨列平均必须有正式定义。

- **首页图**　少量列展示原值和差值，标题统一写条件。数字过密时先转置再选择聚焦的任务，说明完整结果位置。
- **正文实验图**　保留所有方法、预算、统计区间和脚注。单元格装不下区间时可使用并列的 29。
- **数值示例**　三个方法的 F1 分别为 78.2、80.1、81.3%，时延为 39、31、35 ms。F1 列突出 81.3，时延列突出 31，不将整行同时加粗表示最优。
- **核验与换图**　用最小与最大两列各核对一次方向。仅凭表格不易发现整体模式时转 07，有共同参照时转 08。此处说的是论文图中的数值表，Markdown 规则仍可按段落书写。
- **英文检索词**　`benchmark table` · `numerical results matrix` · `best second best`
- **认图依据**　数据格依靠对齐的数字和少量强调可独立读值，无连续色阶也能还原数值。

[返回本类](../../performance-chart-guidance.md#more) · [图型目录](../../performance-chart-guidance.md#directory) · [5–8 pt 检查](../../performance-chart-guidance.md#typesize)
