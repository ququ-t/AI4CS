# 37 Confusion matrix · Figure 1 (left) · 严格匹配

## 1. 来源与裁切

- **Beyond Words: Augmenting Discriminative Richness via Diffusions in Unsupervised Prompt Learning** · CVPR 2025 · Homepage · [正式归属](https://openaccess.thecvf.com/content/CVPR2025/html/Ren_Beyond_Words_Augmenting_Discriminative_Richness_via_Diffusions_in_Unsupervised_Prompt_CVPR_2025_paper.html) · [所用 PDF 第 1 页](https://openaccess.thecvf.com/content/CVPR2025/papers/Ren_Beyond_Words_Augmenting_Discriminative_Richness_via_Diffusions_in_Unsupervised_Prompt_CVPR_2025_paper.pdf#page=1)
- 会议官方 PDF，PDF 物理第 1 页，Figure 1 (left)。[目标图](37_2025_BeyondWords_F1L.png)，529 × 596 px，宽高比约 0.89。从整页按 400 dpi 渲染，裁切为 [323, 257, 418, 364]，坐标以页面左上为原点，依次为左、上、右、下，单位 pt。
- [原图注](37_2025_BeyondWords_F1L_caption.png) · [完整图](37_2025_BeyondWords_F1L_full.png)，范围 [323, 257, 556, 368]。完整图与局部共计一份。 · [保留页内矢量层的裁切 PDF](37_2025_BeyondWords_F1L.pdf)

## 2. 性能问题与正文依据

首页列出真实类别被文本分类器分到另一类别的现象，并在右侧用具体实例解释混淆。矩阵提供问题证据，右侧机制示意本身不能用来推算改善幅度。

## 3. 对象与视觉编码

一个分类器、一份多类数据，原图展示 10×10 格的局部视图。纵向为真值，横向为预测，0–1 色条和一位小数表达混淆强度。对角命中高、非对角误判低为优。图注未说明所选类别的分母，部分行和不足 1，不能按完整行分布重算召回。

## 4. 布局与阅读顺序

整个首页图在摘要右侧。矩阵约占图左侧四成，仅截矩阵区域，紧贴右侧且与邻图文字交错的 0–1 色条须对照完整图。仅关键行列具名，右半把错分的对象、文本条件和可用视觉信息串联起来。

## 5. 迁移到目标数据时怎样画

1. 按统一顺序累计全类别计数并决定归一方向。若截子矩阵须保留原分母并注明省略范围。

2. 格子等宽，标明两个轴的身份，用同一连续色域。缩小后只标关键数值，行列关键名称移到格外。

3. 在相邻面板用相同类别名匹配实例，避免把示意柱当第二次测量。

## 6. 可迁移的设计

让总体错分和单例诊断紧邻，读者可以按轴上的同名词核查实例来源，无需从密集格中逐个搜索。

## 7. 使用边界

适合 C1 或 A4 的局部误差诊断。原图若干标签贴近格边，迁移时加留白。该图仅证明原分类存在混淆，C3 需补同口径评价。

保留原图作为来源。新图沿用整张 teaser 在 X01–X10 中选定的一套色卡。按论文最终尺寸检查全部图内文字在 5–8 pt，拥挤时先删次要分面或移出细节。

源图字号未知。保留原始裁片，不能用截图像素推算成稿字号。
