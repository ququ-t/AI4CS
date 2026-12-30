# 13 Small multiples · Figure 1 · 四个资源视角

## 1. 原图与出处

- **Advancing Weight and Channel Sparsification with Enhanced Saliency** · WACV 2025 · [论文出处](https://openaccess.thecvf.com/content/WACV2025/html/Sun_Advancing_Weight_and_Channel_Sparsification_with_Enhanced_Saliency_WACV_2025_paper.html) · [公开 PDF](https://openaccess.thecvf.com/content/WACV2025/papers/Sun_Advancing_Weight_and_Channel_Sparsification_with_Enhanced_Saliency_WACV_2025_paper.pdf)
- 首页图 · PDF 第 1 页 · [Figure 1 · 四个资源视角 原图、图注及上下文](https://openaccess.thecvf.com/content/WACV2025/papers/Sun_Advancing_Weight_and_Channel_Sparsification_with_Enhanced_Saliency_WACV_2025_paper.pdf#page=1) · **严格匹配**
- [PNG 原图](13_2025_Sparsity_F1.png) · [PDF 裁片](13_2025_Sparsity_F1.pdf)。页面左上角为原点，裁片边界按左、上、右、下记录为 [46, 186, 553, 318] pt，宽高比 3.84∶1。PNG 以 400 dpi 渲染，原有位图细节受源文件限制。原图最终印刷字号未知。

![Sparsity_F1 Figure 1 · 四个资源视角](13_2025_Sparsity_F1.png)

## 2. 这张图检验什么

比较两类稀疏化路线在模型质量、训练成本和部署开销中的表现。各对面板共享任务，横轴刻意切换不同的资源定义。

## 3. 原图的数据与标记

ImageNet1K 上分为非结构化与结构化两组，每组方法图例各 8 项，含目标方法及 7 项参照，左右两组的参照名称不同。纵轴为 Top-1 百分数。四个横轴依次是 GFLOPs、相对训练开销、Titan V 上每秒图像数、相对训练开销，只有吞吐向右更好。方点实线表示主要方法，三角及虚线区分其他系列。正文表 1、2 说明骨干及训练设置。

## 4. 版面与阅读顺序

首页标题下方横贯两栏，紧接摘要。两大类各占一半，每类左右两幅小图，上方共用组标题，下面共用两行图例。图例边缘接近相邻轴，因此保留完整四图。

## 5. 用新实验复现这种表达

先按任务和约束分组，固定每组的实验配置键，再按计算、训练开销与吞吐拆面板。将方法形状映射单独保存，只连接确有参数扫描顺序的点。每组共用图例，单位及方向紧贴各轴。

以下步骤用于目标论文的规范画法。相近图或布局参考缺少的字段须回到新论文取得，不能从图形反推。

1. 先决定分面变量。若分面是指标，每面板有自己的量纲。若分面是模型，且比较的是同一指标，优先统一数轴范围及基线。
2. 选择一种主图元，如水平点图。左侧仅列一次方法名，建立所有面板共享的行中心。每幅图顶部写指标、单位和 ↑ 或 ↓。
3. 在各分面内独立完成坐标变换，使用相同的点径与方法编码。横轴方向要明确，不能仅为让本文点都在右侧而悄悄反转某个指标。
4. 对齐绘图区起止位置和上下边界。保留每幅图自己的必要刻度。图例只解释跨面板共享的含义，单位和特殊条件留在分面内。

## 6. 可以沿用的设计

切换横轴时保持质量指标身份，避免混用实测吞吐和估算的操作数。使用一组方法一个图例，保留局部不同的参照集合。

## 7. 使用限制与推荐分区

适合 B3 或 A4 宽条。原图各面板的纵轴范围不同，同样的高度差不代表相同增幅。训练轮数和稀疏分配若同时改变，应按配置比较，不作单参数归因。

新图在所属分区原有面积内重排，随整图从 X01–X10 中选定同一套色卡。按论文最终插入尺寸检查全部可见文字为 5–8 pt。原图的结果、模型标识和配色仅供识别其编码。[返回图型入口](../../guide.md)
