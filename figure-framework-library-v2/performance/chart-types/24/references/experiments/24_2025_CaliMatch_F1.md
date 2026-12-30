# 24 Learning curve + band · Figure 1 · 四项过程指标

## 1. 原图与出处

- **CaliMatch: Adaptive Calibration for Improving Safe Semi-supervised Learning** · ICCV 2025 · [论文出处](https://openaccess.thecvf.com/content/ICCV2025/html/Bae_CaliMatch_Adaptive_Calibration_for_Improving_Safe_Semi-supervised_Learning_ICCV_2025_paper.html) · [公开 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Bae_CaliMatch_Adaptive_Calibration_for_Improving_Safe_Semi-supervised_Learning_ICCV_2025_paper.pdf)
- 正文实验图 · PDF 第 6 页 · [Figure 1 · 四项过程指标 原图、图注及上下文](https://openaccess.thecvf.com/content/ICCV2025/papers/Bae_CaliMatch_Adaptive_Calibration_for_Improving_Safe_Semi-supervised_Learning_ICCV_2025_paper.pdf#page=6) · **严格匹配**
- [PNG 原图](24_2025_CaliMatch_F1.png) · [PDF 裁片](24_2025_CaliMatch_F1.pdf)。页面左上角为原点，裁片边界按左、上、右、下记录为 [112, 275, 513, 508] pt，宽高比 1.72∶1。PNG 以 400 dpi 渲染，原有位图细节受源文件限制。原图最终印刷字号未知。

![CaliMatch_F1 Figure 1 · 四项过程指标](24_2025_CaliMatch_F1.png)

## 2. 这张图检验什么

探查同一训练过程中，伪标签质量与不同样本组的高置信比例如何共同演化。各指标的有利方向取决于样本组。

## 3. 原图的数据与标记

一个 CIFAR-100 设置、8 个方法系列含 7 个参照。横轴均为 epoch。左上是高置信已知类别伪标签质量，右上是已知组高置信比例。下排分别是高置信未标样本中未知组占比，以及高置信且 OOD 分数低的未知组样本比例，单位均为百分数。5 次运行取平均，阴影为标准差。这两类未知组样本占比与已知组的高置信比例有不同分母，须分别解释。

## 4. 版面与阅读顺序

正文通栏中间 2×2，小图上方两行共享方法图例，纵向左列和右列均注明百分比。短小图题用样本组和分母区分。

## 5. 用新实验复现这种表达

同一横轴位置使用共同训练轮次。按有效组内分母计算每次运行的比例，再按轮次求 5 次运行的均值和标准差。按四组分面，轴范围逐格明示。标注比例时同时注明分母。

以下步骤用于目标论文的规范画法。相近图或布局参考缺少的字段须回到新论文取得，不能从图形反推。

1. 按主张选横轴。比较硬件或调度效率用实际时间，比较样本效率用累计样本数。先核对步长、批大小和评估频率。
2. 对齐可比进度点，必要时只用共同观测点，或注明插值方法与区间。早停、失败及后段缺测不得默认用最后一个值填充。记录每个位置有效运行数。
3. 在每个位置计算中心量和对应上下界，例如均值与标准差，或中位数与分位区间。先画半透明上下界带，再在上方画中心线。区间类型在图例或 caption 中明示。
4. 画出目标水平和已测达到目标的检查点。若主张“平均多久达标”，应逐运行求首次达标时刻并说明未达标者，不能用均值曲线穿线的时间代替。

## 6. 可以沿用的设计

把质量与选择比例并排，同色跨四格追踪，从而分辨高质量与低覆盖的组合。

## 7. 使用限制与推荐分区

适合 C3 或 B3。严禁把全部比例都按越高越好解释。原图阴影多时正式新图可改为关键点带区间或更多分面，保留统计口径。

新图在所属分区原有面积内重排，随整图从 X01–X10 中选定同一套色卡。按论文最终插入尺寸检查全部可见文字为 5–8 pt。原图的结果、模型标识和配色仅供识别其编码。[返回图型入口](../../guide.md)
