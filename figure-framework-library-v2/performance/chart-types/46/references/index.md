# 46 并行时间线 · Gantt / trace timeline

[图型入口](../guide.md) · [原始记录](records.json) · [全库覆盖](../../../report.md)

严格同型需要实验目的、数据含义和几何编码同时符合。相近图型、布局、附录均单列。下列条目按实际 PDF 位置计，整图、局部、不同格式不重复累计。

**正文实例**　PVLDB 2024 · PDF 第 2 页 · Figure 1  
[首选原图](experiments/2024_PVLDB_GENTI_F1.png) · [绘制分析与来源](experiments/2024_PVLDB_GENTI_F1.md)  
每种方法用成对的 CPU 和 GPU 轨道，块端标起止时刻，同组上下重叠显示并行。各组时间尺度不同，跨组比较总时长须读数或重排。

该实例已满足选图要求，首页记录供查阅。原有裁片和检索历史保留。

## 首页 · 严格 0 / 相近 0 / 布局 0

按首页 execution timeline、GPU overlap 与实际轨迹筛查，未发现第一页有可核实时间轴、事件轨道及起止映射的合格图。

**检索记录**

- "Figure 1" "execution timeline" site:usenix.org/system/files 2025 GPU computation communication overlap
- site:usenix.org/system/files "GPU" "CUDA" traces "timeline" latency ms overlap 2025 timeline of
- site:proceedings.mlsys.org "timeline" GPU computation communication overlapping nsight "Figure" 2025
- "timeline" "Nsight Systems" "GPU" "ms" timeline kernel execution site:arxiv.org training timeline NSDI OSDI SOSP overlap 2025
- "execution timeline" "Nsight Systems" CUDA training site:usenix.org/system/files "ms" 2024 2025 2026
- site:proceedings.neurips.cc after:2024-01-01 "timeline" "Nsight" streams trace GPU "Figure" overlap training
- site:vldb.org/pvldb/ "Figure" Nsight systems "timeline" kernel execution timeline gpu after:2024-01-01

## 正文 · 严格 1 / 相近 1 / 布局 0

GENTI 实际测量了 CPU 与 GPU 各阶段，时间标注按方案分别设尺。Eroica 分轨示意缺时间刻度，列为相近。ATC 2025 GNN 明说简化自分析器，FlexInfer Figure 6 也是策略示意，未当实测轨迹。

**相近图型**　[Eroica: Online Performance Troubleshooting for Large-scale Model Training](https://www.usenix.org/conference/nsdi26/presentation/guan-yu)  
NSDI 2026 · PDF p.12 · Figure 16 · [原图](experiments/2026_NSDI_Eroica_F16.png) · [画法分析](experiments/2026_NSDI_Eroica_F16.md) · [来源 PDF](https://www.usenix.org/system/files/nsdi26-guan-yu.pdf)

**严格同型**　[GENTI: GPU-powered Walk-based Subgraph Extraction for Scalable Representation Learning on Dynamic Graphs](https://doi.org/10.14778/3665844.3665856)  
PVLDB 2024 · PDF p.2 · Figure 1 · [原图](experiments/2024_PVLDB_GENTI_F1.png) · [画法分析](experiments/2024_PVLDB_GENTI_F1.md) · [来源 PDF](https://www.vldb.org/pvldb/vol17/p2269-yu.pdf)

**检索记录**

- site:usenix.org/system/files "timeline" "Nsight" GPU OSDI 2025
- site:usenix.org/system/files "GPU" "CUDA" traces "timeline" latency ms overlap 2025 timeline of
- site:proceedings.mlsys.org "timeline" GPU computation communication overlapping nsight "Figure" 2025
- "timeline" "Nsight Systems" "GPU" "ms" timeline kernel execution site:arxiv.org training timeline NSDI OSDI SOSP overlap 2025
- "execution timeline" "Nsight Systems" CUDA training site:usenix.org/system/files "ms" 2024 2025 2026
- site:proceedings.neurips.cc after:2024-01-01 "timeline" "Nsight" streams trace GPU "Figure" overlap training
- site:vldb.org/pvldb/ "Figure" Nsight systems "timeline" kernel execution timeline gpu after:2024-01-01
