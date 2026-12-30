# 14 Radar chart · Figure 1 · 完整八轴图

## 1. 原图与出处

- **ChAda-ViT: Channel Adaptive Attention for Joint Representation Learning of Heterogeneous Microscopy Images** · CVPR 2024 · [论文出处](https://openaccess.thecvf.com/content/CVPR2024/html/Bourriez_ChAda-ViT__Channel_Adaptive_Attention_for_Joint_Representation_Learning_of_CVPR_2024_paper.html) · [公开 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Bourriez_ChAda-ViT__Channel_Adaptive_Attention_for_Joint_Representation_Learning_of_CVPR_2024_paper.pdf)
- 首页图 · PDF 第 1 页 · [Figure 1 · 完整八轴图 原图、图注及上下文](https://openaccess.thecvf.com/content/CVPR2024/papers/Bourriez_ChAda-ViT__Channel_Adaptive_Attention_for_Joint_Representation_Learning_of_CVPR_2024_paper.pdf#page=1) · **严格匹配**
- [PNG 原图](14_2024_ChAdaViT_F1.png) · [PDF 裁片](14_2024_ChAdaViT_F1.pdf)。页面左上角为原点，裁片边界按左、上、右、下记录为 [304, 280, 551, 499] pt，宽高比 1.13∶1。PNG 以 400 dpi 渲染，原有位图细节受源文件限制。原图最终印刷字号未知。

![ChAdaViT_F1 Figure 1 · 完整八轴图](14_2024_ChAdaViT_F1.png)

## 2. 这张图检验什么

比较同一表示在多类下游读出协议中的相对表现。可以定位哪些维度排序反转，不能用面积判断综合优劣。

## 3. 原图的数据与标记

8 轴，3 套表示方案含 2 个参照。3 个分类基准各有线性读出及近邻读出，另有 2 个回归评价。原图径向可见标尺从中心 0 到外圈 90，每圈相差 10。分类轴为 Top-1，图注将回归轴的 R² 换算到 0–100。换算范围与图上实际显示的刻度范围需分别记录。轮廓与轴旁数字同色，向外更好。并非 8 个不同数据集。

## 4. 版面与阅读顺序

首页右栏，主图为单个雷达，轮廓占中央约三分之二宽，轴名外置，长名称折行。下沿统一放三个方法名。

## 5. 用新实验复现这种表达

将同一数据的两组读出放到相邻轴，按固定角距定位。每个维度仅标需比较的原值，沿径向交错排数，交汇处保持轮廓可见。确定回归量上下界后才生成半径。

以下步骤用于目标论文的规范画法。相近图或布局参考缺少的字段须回到新论文取得，不能从图形反推。

1. 选取语义相邻的轴序并对所有方法固定。若上下界为 L、U 且 U 大于 L，效益指标可用 `(v−L)/(U−L)`，代价指标可用 `(U−v)/(U−L)`。超界要标明并调整尺度。
2. k 条轴从同一中心出发，角度间隔为 360°/k。固定起始轴和旋转方向。每个归一值 q 在距中心 `q × R` 处落点，R 为外圈半径。
3. 各轴按同一规则画少数参照圈。在外围放短指标名，左右两侧分别向外对齐。按轴序连接同一方法，缺失维度断开并标注，不能补零形成假凹陷。
4. 用实线与虚线、不同点形区分方法。若使用填色，保持低透明度以免遮住另一条轮廓。重点短板旁可标原始值。

## 6. 可以沿用的设计

不填满轮廓，用原值配合透明内部，靠短轴标签与邻近维度形成对照。

## 7. 使用限制与推荐分区

适合 D2–D4 本场景多指标概览或 B3。原图注说明 R² 归一至 0–100，未提供负值处理细则，不能据此外推到负 R² 或自定分数范围。

新图在所属分区原有面积内重排，随整图从 X01–X10 中选定同一套色卡。按论文最终插入尺寸检查全部可见文字为 5–8 pt。原图的结果、模型标识和配色仅供识别其编码。[返回图型入口](../../guide.md)
