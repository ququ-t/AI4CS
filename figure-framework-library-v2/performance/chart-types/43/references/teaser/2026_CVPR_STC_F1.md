# 43 · Stacked bars ｜ STC · Figure 1

## 1　来源与裁切

- **严格匹配** · Homepage
- [Accelerating Streaming Video Large Language Models via Hierarchical Token Compression](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_Accelerating_Streaming_Video_Large_Language_Models_via_Hierarchical_Token_Compression_CVPR_2026_paper.html) · CVPR 2026。[论文 PDF 与原图注](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_Accelerating_Streaming_Video_Large_Language_Models_via_Hierarchical_Token_Compression_CVPR_2026_paper.pdf#page=1)
- PDF 第 1 页，Figure 1，全图。保留首页右栏该图的全部绘图区、图例及图内标签，图注与说明按原页定位。
- [本地 PNG](2026_CVPR_STC_F1.png) · 1413 × 992 px，从 PDF 按 420 dpi 渲染。原页左上为原点，裁切框为 `[314, 274, 556, 444]` pt，顺序为左、上、右、下。

![STC Figure 1](2026_CVPR_STC_F1.png)

## 2　性能问题与读图结论

判断同一任务从单张图到更长视频时，推理工作量的主要组成如何转移。两组模型都能看到编码份额随帧数变化。份额增加不足以给出阶段绝对耗时的倍数。

## 3　原图数据与视觉编码

2 组视觉语言模型，各有单图、32 帧与 64 帧视频三种输入，共 6 条。无单独指定的本文方法或基准，未按数据集分面。横轴为各自总计时窗口中的百分比，蓝、绿、橙依次为视觉编码、投影、语言模型预填充。单段按长度读份额，不表示越大越优。

## 4　原图空间组织

裁图宽高比约 1.42∶1。首页右侧与摘要相邻，图型独占 Figure 1。六条等长，三条一组，各组只标一次加粗模型名。图例横排在顶部，底部为共用 0–100 刻度，各段中间直标百分比，第一段加粗突出。

## 5　迁移绘制步骤

1. 核实每种输入的计时范围与阶段是否互斥，不能把并行时长相加。
2. 每行用阶段时长除该行合计，按同一顺序累积确定色块边界，全部横条从零起。行高由最大字号与留白决定，组间距大于行间距。
3. 只在能容纳完整数值的块中居中写份额，极窄块外移标签。比较速度时在右端补真实总量或另画绝对时间。

## 6　值得借鉴

贴左同一阶段有共同零基线。用两个模型内部相同的行序，降低在小面积内重复书写输入条件的开销。

## 7　适用边界与检查

适合 C1 定位开销和 A4 成本构成。按各行分别归一时，不能依据更短的段判定绝对时长更短，也不能从三个阶段推断全文生成成本。

迁移时仅用整图已选定的一套 X01–X10 色卡。按最终刊印宽度检查 5–8 pt 文字、刻度和图例，缩印后读不清时减少分面或外移说明。原图配色和数据只用于查阅。
