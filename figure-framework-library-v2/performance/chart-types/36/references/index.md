# 36 服务目标达标率曲线 · SLO attainment curve

[图型入口](../guide.md) · [原始记录](records.json) · [全库覆盖](../../../report.md)

严格同型需要实验目的、数据含义和几何编码同时符合。相近图型、布局、附录均单列。下列条目按实际 PDF 位置计，整图、局部、不同格式不重复累计。

**正文实例**　MLSys 2025 · PDF 第 9 页 · Figure 7  
[首选原图](experiments/2025_MLSys_SOLA_F7.png) · [绘制分析与来源](experiments/2025_MLSys_SOLA_F7.md)  
横轴是每秒请求数，纵轴是联合达标比例。上下两排分别使用紧、松门限，列分工作负载，方法图例只占一行。

该实例已满足选图要求，首页记录供查阅。原有裁片和检索历史保留。

## 首页 · 严格 0 / 相近 1 / 布局 0

SOLA 第 1 页在一个请求速率下给出两项延迟分布和联合达标比例。仅保留作相近参考。DistServe 的正式 PDF 有封页，Figure 1 在第 2 页且纵轴为时延。

**相近图型**　[SOLA: Optimizing SLO Attainment for Large Language Model Serving with State-Aware Scheduling](https://proceedings.mlsys.org/paper_files/paper/2025/hash/bc82dbfbfa43232be85b8d9838f49c3e-Abstract-Conference.html)  
MLSys 2025 · PDF p.1 · Figure 1 · [原图](teaser/2025_MLSys_SOLA_F1.png) · [画法分析](teaser/2025_MLSys_SOLA_F1.md) · [来源 PDF](https://proceedings.mlsys.org/paper_files/paper/2025/file/bc82dbfbfa43232be85b8d9838f49c3e-Paper-Conference.pdf)

**检索记录**

- "Figure 1" "SLO Attainment" request rate 2025 filetype:pdf
- site:proceedings.mlsys.org "Figure 1" "SLO attainment" query rate request rate after:2024-01-01
- site:proceedings.mlsys.org "Figure 1" "SLO attainment" load after:2024-01-01
- "Figure 1" "SLO Attainment" "Request Rate" site:vldb.org/pvldb/vol19 OR site:openreview.net 2025 2026
- "Figure 1" "SLO Attainment" system "RPS" serving site:proceedings.neurips.cc 2025

## 正文 · 严格 1 / 相近 0 / 布局 0

SOLA 第 9 页报告随请求率变化的达标比例，依赖表 3 中逐条件双门限。

**严格同型**　[SOLA: Optimizing SLO Attainment for Large Language Model Serving with State-Aware Scheduling](https://proceedings.mlsys.org/paper_files/paper/2025/hash/bc82dbfbfa43232be85b8d9838f49c3e-Abstract-Conference.html)  
MLSys 2025 · PDF p.9 · Figure 7 · [原图](experiments/2025_MLSys_SOLA_F7.png) · [画法分析](experiments/2025_MLSys_SOLA_F7.md) · [来源 PDF](https://proceedings.mlsys.org/paper_files/paper/2025/file/bc82dbfbfa43232be85b8d9838f49c3e-Paper-Conference.pdf)

**检索记录**

- site:usenix.org/system/files "SLO Attainment" request rate OSDI 2025
- site:proceedings.mlsys.org "Figure 1" "SLO attainment" query rate request rate after:2024-01-01
- site:proceedings.mlsys.org "Figure 1" "SLO attainment" load after:2024-01-01
- "Figure 1" "SLO Attainment" "Request Rate" site:vldb.org/pvldb/vol19 OR site:openreview.net 2025 2026
- "Figure 1" "SLO Attainment" system "RPS" serving site:proceedings.neurips.cc 2025
