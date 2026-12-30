# V02 3D response surface · Figure 1 · (a)–(d)

## 1. 原图与出处

- **Bit-shrinking: Limiting Instantaneous Sharpness for Improving Post-training Quantization** · CVPR 2023 · [论文出处](https://openaccess.thecvf.com/content/CVPR2023/html/Lin_Bit-Shrinking_Limiting_Instantaneous_Sharpness_for_Improving_Post-Training_Quantization_CVPR_2023_paper.html) · [公开 PDF](https://openaccess.thecvf.com/content/CVPR2023/papers/Lin_Bit-Shrinking_Limiting_Instantaneous_Sharpness_for_Improving_Post-Training_Quantization_CVPR_2023_paper.pdf)
- 首页图 · PDF 第 1 页 · [Figure 1 · (a)–(d) 原图、图注及上下文](https://openaccess.thecvf.com/content/CVPR2023/papers/Lin_Bit-Shrinking_Limiting_Instantaneous_Sharpness_for_Improving_Post-Training_Quantization_CVPR_2023_paper.pdf#page=1) · **严格匹配**
- [PNG 原图](V02_2023_BitShrinking_F1.png) · [PDF 裁片](V02_2023_BitShrinking_F1.pdf) · [局部细读](V02_2023_BitShrinking_F1_detail.png)。页面左上角为原点，裁片边界按左、上、右、下记录为 [306, 241, 549, 466] pt，宽高比 1.08∶1。PNG 以 400 dpi 渲染，原有位图细节受源文件限制。原图最终印刷字号未知。

![BitShrinking_F1 Figure 1 · (a)–(d)](V02_2023_BitShrinking_F1.png)

## 2. 这张图检验什么

比较模型精度位数改变时局部训练损失面的谷底、起伏和宽度。视觉定位两方向共同变化下的低谷，不能据此读出测试精度。

## 3. 原图的数据与标记

CIFAR-100，1 个 ResNet-20，1 个全精度参照和 8、4、2 位三个配置。两个底轴为局部参数扰动系数，竖直高度为损失，较低为低损区域，冷暖色同时表示局部响应。图注指向所用可视化方法 [18]，各图色条量程不同。

## 4. 版面与阅读顺序

首页摘要对侧单栏，四幅同视角曲面构成 2×2，分图下方写位数与编号，独立窄色条在右。额外保留 (c) 的近读图。

## 5. 用新实验复现这种表达

固定两个扰动方向生成数值网格。逐格测量损失，连邻近有效样点，用相同视角比较。原图各子图有独立色条，若新图主张绝对高度差须统一高度和色标。只比较形状也要保留各自标尺。

以下步骤用于目标论文的规范画法。相近图或布局参考缺少的字段须回到新论文取得，不能从图形反推。

1. 水平两个轴放参数 x、y，竖轴放响应 z。固定三轴范围、刻度与单位。规则网格按相邻格连面，不规则数据可在有效域内建三角网。
2. 先画实测顶点，再连相邻面片。对缺测、禁用组合和采样域外区域留空。若画拟合面，叠加独立实测点并注明模型或插值方法。
3. 采用能区分近端与远端的视角，尽量用正交投影。若面片着色也表示 z，统一色条并抑制光照明暗造成的假差异。可在底面投影等高线。
4. 标出实测极值与关键平台，调整视角检查是否遮挡谷底。多方法使用相同视角与尺度，优先并列面板，避免不透明曲面互相覆盖。

## 6. 可以沿用的设计

相同视角和模型名称使位数成为主要分组因素，局部曲面可与相邻精度对比互补。

## 7. 使用限制与推荐分区

适合 C1 或 C3。原图没有逐点列出网格密度，不能由图估计精确数值。新稿需保留两向扰动定义，空间不足时以等高线替代。

新图在所属分区原有面积内重排，随整图从 X01–X10 中选定同一套色卡。按论文最终插入尺寸检查全部可见文字为 5–8 pt。原图的结果、模型标识和配色仅供识别其编码。[返回图型入口](../../guide.md)
