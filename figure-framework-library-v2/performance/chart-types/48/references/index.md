# 48 屋顶线图 · Roofline plot

[图型入口](../guide.md) · [原始记录](records.json) · [全库覆盖](../../../report.md)

严格同型需要实验目的、数据含义和几何编码同时符合。相近图型、布局、附录均单列。下列条目按实际 PDF 位置计，整图、局部、不同格式不重复累计。

**正文实例**　ICS 2025 · PDF 第 8 页 · Figure 1  
[首选原图](experiments/2025_ICS_GPUModels_F1.png) · [绘制分析与来源](experiments/2025_ICS_GPUModels_F1.md)  
双对数轴上，带宽斜线与不同精度的计算上限水平线限定性能边界。点位由内核的算术强度与实测吞吐决定，硬件分别成图。

该实例已满足选图要求，首页记录供查阅。原有裁片和检索历史保留。

## 首页 · 严格 0 / 相近 0 / 布局 0

首页检索屋顶线与算术强度。早期 CVPR/ICCV 结果超时段，ICS 论文 Figure 1 在第 8 页。

**检索记录**

- "Figure 1" "roofline" site:openaccess.thecvf.com 2025
- "roofline" "arithmetic intensity" site:usenix.org/system/files after:2024-01-01
- "roofline model" site:proceedings.mlsys.org after:2024-01-01
- site:proceedings.neurips.cc "roofline" "arithmetic intensity" 2024 or 2025 TFLOPS
- site:openreview.net "roofline" figure TFLOPs ICLR H100 after:2024-01-01
- "Figure" "Roofline plot" after:2024-01-01 GPU "A100" memory
- "roofline analysis" "Figure" site:proceedings.mlsys.org "A100" GPU roofline plot
- "roofline plot" H100 arithmetic intensity GPU site:dl.acm.org 2025 figure
- "roofline analysis" "Figure" site:openaccess.thecvf.com after:2024-01-01 A100 GPU

## 正文 · 严格 1 / 相近 0 / 布局 0

ICS 作者正式排版版本带 ACM DOI 及会议页眉。Centimani 只用 roofline 作为模型名称，NeurIPS 的邻域注意力论文给公式而无对应图，未采用。

**严格同型**　[Taking GPU Programming Models to Task for Performance Portability](https://doi.org/10.1145/3721145.3730423)  
ICS 2025 · PDF p.8 · Figure 1 · [原图](experiments/2025_ICS_GPUModels_F1.png) · [画法分析](experiments/2025_ICS_GPUModels_F1.md) · [来源 PDF](https://www.cs.umd.edu/~bhatele/pubs/pdf/2025/ics2025.pdf)

**检索记录**

- "Figure" "roofline" site:proceedings.mlr.press ICML 2025 arithmetic intensity
- "roofline" "arithmetic intensity" site:usenix.org/system/files after:2024-01-01
- "roofline model" site:proceedings.mlsys.org after:2024-01-01
- site:proceedings.neurips.cc "roofline" "arithmetic intensity" 2024 or 2025 TFLOPS
- site:openreview.net "roofline" figure TFLOPs ICLR H100 after:2024-01-01
- "Figure" "Roofline plot" after:2024-01-01 GPU "A100" memory
- "roofline analysis" "Figure" site:proceedings.mlsys.org "A100" GPU roofline plot
- "roofline plot" H100 arithmetic intensity GPU site:dl.acm.org 2025 figure
- "roofline analysis" "Figure" site:openaccess.thecvf.com after:2024-01-01 A100 GPU
