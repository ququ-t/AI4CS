# 17 Bubble scatterplot · Figure 1(b) · 右图

## 1. 原图与出处

- **MambaOut: Do We Really Need Mamba for Vision?** · CVPR 2025 · [论文出处](https://openaccess.thecvf.com/content/CVPR2025/html/Yu_MambaOut_Do_We_Really_Need_Mamba_for_Vision_CVPR_2025_paper.html) · [公开 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Yu_MambaOut_Do_We_Really_Need_Mamba_for_Vision_CVPR_2025_paper.pdf)
- 首页图 · PDF 第 1 页 · [Figure 1(b) · 右图 原图、图注及上下文](https://openaccess.thecvf.com/content/CVPR2025/papers/Yu_MambaOut_Do_We_Really_Need_Mamba_for_Vision_CVPR_2025_paper.pdf#page=1) · **严格匹配**
- [PNG 原图](17_2025_MambaOut_F1b.png) · [PDF 裁片](17_2025_MambaOut_F1b.pdf) · [完整首页图](../../../../../raw-teaser-figure/B_method_comparison/2025_CVPR_MambaOut_fig1.png)。页面左上角为原点，裁片边界按左、上、右、下记录为 [317, 227, 554, 434] pt，宽高比 1.14∶1。PNG 以 400 dpi 渲染，原有位图细节受源文件限制。原图最终印刷字号未知。

![MambaOut_F1b Figure 1(b) · 右图](17_2025_MambaOut_F1b.png)

## 2. 这张图检验什么

在同一分类基准中共同展示推理运算量、识别表现与模型规模，避免把计算量误认为参数量。

## 3. 原图的数据与标记

横轴 MACs，十亿次乘加，向左更省。纵轴 ImageNet Top-1 百分数，向上更好。1 个数据集，4 个模型家族，含 3 个参照，共 12 个配置。图中紫色 MambaOut 为 4 点，浅黄 VMamba 与浅蓝 PlainMamba 各 3 点，粉色 Vision Mamba 为 2 点。左下角的多个小圆靠得很近，须按第 5 页表 1 的计算量和准确率配对辨认。填色区分家族，右下角给出 20M、40M、80M 参数量的面积标尺，虚线仅连接同家族规格。

## 4. 版面与阅读顺序

首页横幅的右半区与左侧两种结构对照相邻。图题、轴、字号和三圆图例均限于右侧，绘图区约占本区三分之二。原图链接保留两侧关系。

## 5. 用新实验复现这种表达

先按 MACs 和准确率落圆心，再从参数量和最大圆半径计算面积。右下角预留无点区域，图例三个标准圆采用与观测完全相同的公式。按最大圆先画，名称沿末端外移。

以下步骤用于目标论文的规范画法。相近图或布局参考缺少的字段须回到新论文取得，不能从图形反推。

1. 先画 16 中的基础散点位置，例如横轴时延、纵轴准确率。然后检查加入圆的面积会遮住多少相邻点。
2. 令面积正比于第三量，按 `r = R × √(v/M)` 算半径。实际绘图区预留最大半径，边界点不裁断。零值与缺测分开标记。
3. 先画大圆，再叠小圆，适当使用透明填充与清楚的圆心。不得为分开两个配置移动其数据坐标。可将名字放在外侧并以短引线相连。
4. 单独画带单位的大小图例，给出至少两个可比圆。若用颜色表示方法族，颜色图例要与大小图例分开。数据点超密时改为 13。

## 6. 可以沿用的设计

用第三量区分运算量接近的配置，方法族名直接贴在相应轨迹末端，无需第二个方法图例。

## 7. 使用限制与推荐分区

适合 B3、A4。原图的运算量不等于硬件实测时间，家族虚线不构成最优前沿。

新图在所属分区原有面积内重排，随整图从 X01–X10 中选定同一套色卡。按论文最终插入尺寸检查全部可见文字为 5–8 pt。原图的结果、模型标识和配色仅供识别其编码。[返回图型入口](../../guide.md)
