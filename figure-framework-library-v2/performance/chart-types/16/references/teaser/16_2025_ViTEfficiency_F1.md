# 16 Pareto frontier · Figure 1 · 全点集及两条前沿

## 1. 原图与出处

- **Which Transformer to Favor: A Comparative Analysis of Efficiency in Vision Transformers** · WACV 2025 · [论文出处](https://openaccess.thecvf.com/content/WACV2025/html/Nauen_Which_Transformer_to_Favor_A_Comparative_Analysis_of_Efficiency_in_WACV_2025_paper.html) · [公开 PDF](https://openaccess.thecvf.com/content/WACV2025/papers/Nauen_Which_Transformer_to_Favor_A_Comparative_Analysis_of_Efficiency_in_WACV_2025_paper.pdf)
- 首页图 · PDF 第 1 页 · [Figure 1 · 全点集及两条前沿 原图、图注及上下文](https://openaccess.thecvf.com/content/WACV2025/papers/Nauen_Which_Transformer_to_Favor_A_Comparative_Analysis_of_Efficiency_in_WACV_2025_paper.pdf#page=1) · **严格匹配**
- [PNG 原图](16_2025_ViTEfficiency_F1.png) · [PDF 裁片](16_2025_ViTEfficiency_F1.pdf)。页面左上角为原点，裁片边界按左、上、右、下记录为 [302, 282, 547, 514] pt，宽高比 1.06∶1。PNG 以 400 dpi 渲染，原有位图细节受源文件限制。原图最终印刷字号未知。

![ViTEfficiency_F1 Figure 1 · 全点集及两条前沿](16_2025_ViTEfficiency_F1.png)

## 2. 这张图检验什么

在准确率与吞吐均希望更高的情况下识别非支配模型，并比较全体与高分辨率子集的可达边界。

## 3. 原图的数据与标记

1 个 ImageNet-1k 验证集，图例列出 40 个模型或家族，每点为一次模型规格与分辨率组合，A、B、C 指向 3 个基准配置。横轴为每秒图像数，纵轴为验证准确率小数，越右上越好。点形与颜色表示架构，大小分 224、384 像素两档。黑点和点线标全体前沿，长虚线是高分辨率前沿。

## 4. 版面与阅读顺序

首页摘要右侧独立单栏。上方约六成高度给绘图区，右下角放分辨率图例，底部四列家族图例按符号排列。

## 5. 用新实验复现这种表达

按协议分全体和高分辨率两组。横轴是收益量，应逐点检查是否有吞吐更高、精度不低的其他配置，及相同吞吐下更高精度点。先绘候选，再覆小黑点与阶梯边，不遮没原始类别。

以下步骤用于目标论文的规范画法。相近图或布局参考缺少的字段须回到新论文取得，不能从图形反推。

1. 例如横轴放时延 ms，越左越好，纵轴放质量分，越高越好。标出方向和必要的预算竖线。对不同硬件或不同协议分面。
2. 先画全部有效点，用点形区分模型族。若点 a 成本不高于 b、质量不低于 b，且至少一项严格更好，则 b 被支配。对原始精度数据逐点检查。
3. 对所有未被支配的点加描边或独立符号。相同成本只保留最高质量进入前沿，完全相同的坐标要保留多个方法身份。其余观测点减淡但不消失。
4. 若需画前沿，把前沿点按成本排序。可画淡引导线，或用预算阶梯表示已有配置能达到的最好值。不得暗示两个实测点间每个位置都可实现。

## 6. 可以沿用的设计

无需把所有模型标签塞入图中。不同约束用不同线型，重要基线保留短编号。

## 7. 使用限制与推荐分区

适合 B3、A4。§4.3 与第 6 页说明采用合适批大小测吞吐，不能改写成固定单请求时延。两级点径是类别提示，不按连续面积量解释。

新图在所属分区原有面积内重排，随整图从 X01–X10 中选定同一套色卡。按论文最终插入尺寸检查全部可见文字为 5–8 pt。原图的结果、模型标识和配色仅供识别其编码。[返回图型入口](../../guide.md)
