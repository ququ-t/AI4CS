# 34 吞吐与时延曲线 · Throughput–latency curve

[图型入口](../guide.md) · [原始记录](records.json) · [全库覆盖](../../../report.md)

严格同型需要实验目的、数据含义和几何编码同时符合。相近图型、布局、附录均单列。下列条目按实际 PDF 位置计，整图、局部、不同格式不重复累计。

## 首页 · 严格 1 / 相近 0 / 布局 0

Oze 首页经 PDF 第 1 页核实。另有本地 DPara 预印本未见正式发表依据，FDBKeeper 首图按并发数分开画吞吐和时延，均未计入。

**严格同型**　[Oze: Decentralized Graph-based Concurrency Control for Long-running Update Transactions](https://doi.org/10.14778/3742728.3742730)  
PVLDB 2025 · PDF p.1 · Figure 1 · [原图](teaser/2025_PVLDB_Oze_F1.png) · [画法分析](teaser/2025_PVLDB_Oze_F1.md) · [来源 PDF](https://vldb.org/pvldb/vol18/p2321-nemoto.pdf)

**检索记录**

- "Figure 1" "throughput-latency" 2025 filetype:pdf
- site:vldb.org/pvldb "Figure 1" "latency" "throughput" tradeoff after:2024-01-01
- site:proceedings.mlsys.org "Figure 1" "throughput-latency" after:2024-01-01

## 正文 · 严格 1 / 相近 0 / 布局 0

OrbitCache 正文明确说明调发包速率、横轴取实收吞吐，符合负载扫描要求。

**严格同型**　[Pushing the Limits of In-Network Caching for Key-Value Stores](https://www.usenix.org/conference/nsdi25/presentation/kim)  
NSDI 2025 · PDF p.11 · Figure 10 · [原图](experiments/2025_NSDI_OrbitCache_F10.png) · [画法分析](experiments/2025_NSDI_OrbitCache_F10.md) · [来源 PDF](https://www.usenix.org/system/files/nsdi25-kim.pdf)

**检索记录**

- site:usenix.org/system/files 2025 "latency vs throughput" "Figure"
- site:vldb.org/pvldb "Figure 1" "latency" "throughput" tradeoff after:2024-01-01
- site:proceedings.mlsys.org "Figure 1" "throughput-latency" after:2024-01-01
