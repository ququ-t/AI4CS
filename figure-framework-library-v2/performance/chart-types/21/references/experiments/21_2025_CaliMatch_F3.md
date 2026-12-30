# 21 Sensitivity curve · Figure 3 · 阈值响应

## 1. 原图与出处

- **CaliMatch: Adaptive Calibration for Improving Safe Semi-supervised Learning** · ICCV 2025 · [论文出处](https://openaccess.thecvf.com/content/ICCV2025/html/Bae_CaliMatch_Adaptive_Calibration_for_Improving_Safe_Semi-supervised_Learning_ICCV_2025_paper.html) · [公开 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Bae_CaliMatch_Adaptive_Calibration_for_Improving_Safe_Semi-supervised_Learning_ICCV_2025_paper.pdf)
- 正文实验图 · PDF 第 7 页 · [Figure 3 · 阈值响应 原图、图注及上下文](https://openaccess.thecvf.com/content/ICCV2025/papers/Bae_CaliMatch_Adaptive_Calibration_for_Improving_Safe_Semi-supervised_Learning_ICCV_2025_paper.pdf#page=7) · **严格匹配**
- [PNG 原图](21_2025_CaliMatch_F3.png) · [PDF 裁片](21_2025_CaliMatch_F3.pdf)。页面左上角为原点，裁片边界按左、上、右、下记录为 [125, 256, 487, 363] pt，宽高比 3.38∶1。PNG 以 400 dpi 渲染，原有位图细节受源文件限制。原图最终印刷字号未知。

![CaliMatch_F3 Figure 3 · 阈值响应](21_2025_CaliMatch_F3.png)

## 2. 这张图检验什么

查看过滤阈值变严时质量与可用样本数之间的取舍。由同一阈值在三项结果上的变化判断最佳工作区，而非只选某个质量峰。

## 3. 原图的数据与标记

CIFAR-10 上两个方法，横轴阈值 τ₁，0.5、0.6、0.7、0.8 四档。蓝和红各一法。实线为 5 次运行均值，阴影为标准差。左轴是多类准确率百分数，中轴为筛后样本中未知类别检测 F1，右轴为已知类别数据中通过阈值的比例。后两者为比例值，质量向上好，选择比例反映覆盖。

## 4. 版面与阅读顺序

正文通栏中部，三个同宽小图，标题各占一行，每格按剩余空位选择图例位置，点有相同水平间距。

## 5. 用新实验复现这种表达

保留阈值真实顺序，以相同阈值列分别生成均值与上下界，按指标独立定轴域。点的直径小于相邻档位距离，带先于实线。缩到首页时可将三份方法图例移到一个共享位置。

以下步骤用于目标论文的规范画法。相近图或布局参考缺少的字段须回到新论文取得，不能从图形反推。

1. 横轴按数值距离排参数，纵轴画目标指标。参数按倍数增长且全为正时可用对数横轴，刻度显示原值。零值不能直接放在对数轴。
2. 用明显标记给出每个实际测量点，再按参数顺序用直线段连接。离散档位只有在状态确实保持至下一档时才用阶梯线，并说明跳变发生在哪一边。
3. 多方法共享轴，改变颜色和线型。标出默认工作点与最佳实测点。若某段没有测量，不能用平滑曲线虚构峰值或穿过缺口。
4. 若要标“稳定区间”，先给出允许下降的阈值，画对应水平参考线，并指出符合标准的已测档位。未测点的稳定性需单独验证。

## 6. 可以沿用的设计

用一次扫描解释三个互补指标，阈值在小图间保持同一水平序列，避免双纵轴交叉。

## 7. 使用限制与推荐分区

适合 C3 或 B3。有阴影也不能当作学习曲线，横轴是选择阈值。若不同阈值产生不同评测子集，需要说明各自分母。

新图在所属分区原有面积内重排，随整图从 X01–X10 中选定同一套色卡。按论文最终插入尺寸检查全部可见文字为 5–8 pt。原图的结果、模型标识和配色仅供识别其编码。[返回图型入口](../../guide.md)
