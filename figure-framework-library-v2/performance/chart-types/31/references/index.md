# 31 经验累积分布 · ECDF

[图型入口](../guide.md) · [原始记录](records.json) · [全库覆盖](../../../report.md)

严格同型需要实验目的、数据含义和几何编码同时符合。相近图型、布局、附录均单列。下列条目按实际 PDF 位置计，整图、局部、不同格式不重复累计。

**正文实例**　FAST 2026 · PDF 第 11 页 · Figure 9  
[首选原图](experiments/2026_FAST_HATS_F9.png) · [绘制分析与来源](experiments/2026_FAST_HATS_F9.md)  
三个负载共用方法图例和累计比例轴。横向按对数时延读阈值，纵向只放大累计分布高端，分母仍为全部有效时间窗观测。

该实例已满足选图要求，首页记录供查阅。原有裁片和检索历史保留。

## 首页 · 严格 0 / 相近 0 / 布局 0

扫描本地多页 PDF 首页及按 latency CDF 检索。NSDI 的响应时间分布在正文，未将 Figure 1 编号或论文首张 CDF 当首页。

**检索记录**

- "Figure 1" "CDF" latency 2025 filetype:pdf systems
- "Figure 1" "cumulative distribution" site:openaccess.thecvf.com/content/CVPR2025/papers/ "error"
- "Figure 1." "CDF" site:openaccess.thecvf.com/content/CVPR2026/papers/ error
- "Figure 1" "CDF" site:vldb.org/pvldb/vol18 "queries" latency
- "Figure 1" "CDF" site:vldb.org/pvldb/vol19 latency distribution

## 正文 · 严格 1 / 相近 1 / 布局 0

Ellsberg 的响应时间累计点以斜线相连，不能恢复逐观测右连续跳点，仅列相近。 FAST 2026 HATS Figure 9 以每秒上报的滑动平均时延绘制经验尾部分布，12 条原 PDF 数据路径均为水平、竖直阶梯。另检查 NSDI 2025 SCRR Figure 1(b)，其分组曲线看似阶梯但部分跳转为斜线，未纳入。

**严格同型**　[Holistic and Automated Task Scheduling for Distributed LSM-tree-based Storage](https://www.usenix.org/conference/fast26/presentation/ren)  
FAST 2026 · PDF p.11 · Figure 9 · [原图](experiments/2026_FAST_HATS_F9.png) · [画法分析](experiments/2026_FAST_HATS_F9.md) · [来源 PDF](https://www.usenix.org/system/files/fast26-ren.pdf)

**相近图型**　[Runtime Protocol Refinement Checking for Distributed Protocol Implementations](https://www.usenix.org/conference/nsdi25/presentation/ding)  
NSDI 2025 · PDF p.12 · Figure 3 · [原图](experiments/2025_NSDI_Ellsberg_F3.png) · [画法分析](experiments/2025_NSDI_Ellsberg_F3.md) · [来源 PDF](https://www.usenix.org/system/files/nsdi25-ding.pdf)

**检索记录**

- site:usenix.org/system/files "CDF" "latency" nsdi25
- "Figure 1" "cumulative distribution" site:openaccess.thecvf.com/content/CVPR2025/papers/ "error"
- "Figure 1." "CDF" site:openaccess.thecvf.com/content/CVPR2026/papers/ error
- "Figure 1" "CDF" site:vldb.org/pvldb/vol18 "queries" latency
- "Figure 1" "CDF" site:vldb.org/pvldb/vol19 latency distribution
- site:usenix.org/system/files "ECDF" empirical cumulative distribution 2025 latency requests
- site:usenix.org/system/files ECDF "empirical" 2024 OR 2025 performance  latency tail Figure stair-step
- "ECDF" empirical cumulative distribution performance optimizer "step" after:2024-01-01 site:proceedings.mlr.press
- "empirical cumulative distribution" ECDF "steps" 2024 site:proceedings.neurips.cc
- "ECDF" "step" latency empirical cumulative distribution performance requests site:arxiv.org 2025
- "empirical cumulative distribution" "stairs" system performance ECDF after:2024-01-01 site:vldb.org/pvldb/
- site:aclanthology.org "ECDF" "empirical cumulative distribution function" 2025 -findings
- site:openaccess.thecvf.com "ECDF" empirical cumulative 2025 errors
