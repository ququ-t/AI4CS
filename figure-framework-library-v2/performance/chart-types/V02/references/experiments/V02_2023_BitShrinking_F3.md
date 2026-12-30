# V02 3D response surface · Figure 3 · (a) 与 (b)

## 1. 原图与出处

- **Bit-shrinking: Limiting Instantaneous Sharpness for Improving Post-training Quantization** · CVPR 2023 · [论文出处](https://openaccess.thecvf.com/content/CVPR2023/html/Lin_Bit-Shrinking_Limiting_Instantaneous_Sharpness_for_Improving_Post-Training_Quantization_CVPR_2023_paper.html) · [公开 PDF](https://openaccess.thecvf.com/content/CVPR2023/papers/Lin_Bit-Shrinking_Limiting_Instantaneous_Sharpness_for_Improving_Post-Training_Quantization_CVPR_2023_paper.pdf)
- 正文实验图 · PDF 第 6 页 · [Figure 3 · (a) 与 (b) 原图、图注及上下文](https://openaccess.thecvf.com/content/CVPR2023/papers/Lin_Bit-Shrinking_Limiting_Instantaneous_Sharpness_for_Improving_Post-Training_Quantization_CVPR_2023_paper.pdf#page=6) · **严格匹配**
- [PNG 原图](V02_2023_BitShrinking_F3.png) · [PDF 裁片](V02_2023_BitShrinking_F3.pdf) · [局部细读](V02_2023_BitShrinking_F3_detail.png)。页面左上角为原点，裁片边界按左、上、右、下记录为 [304, 66, 550, 185] pt，宽高比 2.07∶1。PNG 以 400 dpi 渲染，原有位图细节受源文件限制。原图最终印刷字号未知。

![BitShrinking_F3 Figure 3 · (a) 与 (b)](V02_2023_BitShrinking_F3.png)

## 2. 这张图检验什么

在同一个目标位数下比较两种量化路线的局部损失响应。相同视角有助于定位变化位置，不能仅凭表面平滑宣称相关指标一定改善。

## 3. 原图的数据与标记

两幅为 2 位直接量化与逐步缩位路线，1 条参照、1 条目标路线。底面两个连续方向是参数扰动，竖轴及旁侧色条表示损失。低值显示局部谷底。正文第 6–7 页说明实验和作用，图注没有逐项写明数据集与骨干，不把相邻性能表中所有配置算作两张曲面的来源。

## 4. 版面与阅读顺序

正文右栏顶部并排等宽，视角近似，每幅一条竖色标，底部标签承担路线和目标位数。保留 (a) 单幅供检查坐标。

## 5. 用新实验复现这种表达

以同一评价协议采集两种配置在扰动网格上的损失。顶点由实测值确定，栅格不可跨无效区。并排后同步视角，比较色值前先核两色条上下界。配置名在同一底线上，保留足够的前后轴距离。

以下步骤用于目标论文的规范画法。相近图或布局参考缺少的字段须回到新论文取得，不能从图形反推。

1. 水平两个轴放参数 x、y，竖轴放响应 z。固定三轴范围、刻度与单位。规则网格按相邻格连面，不规则数据可在有效域内建三角网。
2. 先画实测顶点，再连相邻面片。对缺测、禁用组合和采样域外区域留空。若画拟合面，叠加独立实测点并注明模型或插值方法。
3. 采用能区分近端与远端的视角，尽量用正交投影。若面片着色也表示 z，统一色条并抑制光照明暗造成的假差异。可在底面投影等高线。
4. 标出实测极值与关键平台，调整视角检查是否遮挡谷底。多方法使用相同视角与尺度，优先并列面板，避免不透明曲面互相覆盖。

## 6. 可以沿用的设计

两张曲面并排可以避免相互遮挡。直接标记路线和位数，省去方法图例。

## 7. 使用限制与推荐分区

适合 B3、C3 的结构响应证据。源图两个局部色标不完全一致，不能按同色等值对照。没有目标实验真实网格时不编造拟合面。

新图在所属分区原有面积内重排，随整图从 X01–X10 中选定同一套色卡。按论文最终插入尺寸检查全部可见文字为 5–8 pt。原图的结果、模型标识和配色仅供识别其编码。[返回图型入口](../../guide.md)
