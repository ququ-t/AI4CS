# 33 分位数曲线 · Quantile curve

[图型入口](../guide.md) · [原始记录](records.json) · [全库覆盖](../../../report.md)

严格同型需要实验目的、数据含义和几何编码同时符合。相近图型、布局、附录均单列。下列条目按实际 PDF 位置计，整图、局部、不同格式不重复累计。

**正文实例**　USENIX ATC 2024 · PDF 第 12 页 · Figure 13  
[首选原图](experiments/2024_USENIXATC_ScalaCache_F13-percentiles.png) · [绘制分析与来源](experiments/2024_USENIXATC_ScalaCache_F13-percentiles.md)  
看右侧两图。横轴是等距排放的离散分位标签，纵轴是毫秒时延。每条线随分位次序连接同一配置，左边的归一化柱另有量纲。

该实例已满足选图要求，首页记录供查阅。原有裁片和检索历史保留。

## 首页 · 严格 0 / 相近 0 / 布局 0

检索 latency percentiles 与尾部，未发现确认位于 PDF 第一页的分位轴图。Augur 的 Figure 5 纵轴是 CDF，不能倒置归类。

**检索记录**

- "Figure 1" "Latency percentile" 2025 filetype:pdf tail latency
- site:usenix.org/system/files "Latency percentiles" after:2024-01-01
- site:usenix.org/system/files "percentile" tail latency 99.99th after:2024-01-01
- site:usenix.org/system/files/fast25- "percentile" "latency" P99.99 percentiles latency vs percentile
- "latency distribution" "percentiles" site:vldb.org/pvldb/vol18 P99 latency
- "percentiles" "99.99" "Latency (us)" site:usenix.org/system/files latency percentile 2024 "x-axis"
- site:usenix.org/system/files "latency" "percentiles" x-axis latency distribution 2025 99.9

## 正文 · 严格 1 / 相近 0 / 布局 0

ScalaCache 有分位横轴与 ms 纵轴。ZMS 第 12 页仅为分位表格，排除。

**严格同型**　[ScalaCache: Scalable User-Space Page Cache Management with Software-Hardware Coordination](https://www.usenix.org/conference/atc24/presentation/peng)  
USENIX ATC 2024 · PDF p.12 · Figure 13 · [原图](experiments/2024_USENIXATC_ScalaCache_F13-percentiles.png) · [画法分析](experiments/2024_USENIXATC_ScalaCache_F13-percentiles.md) · [来源 PDF](https://www.usenix.org/system/files/atc24-peng.pdf)

**检索记录**

- site:usenix.org/system/files "Percentile" "99.9" tail latency percentile "Figure" nsdi25
- site:usenix.org/system/files "Latency percentiles" after:2024-01-01
- site:usenix.org/system/files "percentile" tail latency 99.99th after:2024-01-01
- site:usenix.org/system/files/fast25- "percentile" "latency" P99.99 percentiles latency vs percentile
- "latency distribution" "percentiles" site:vldb.org/pvldb/vol18 P99 latency
- "percentiles" "99.99" "Latency (us)" site:usenix.org/system/files latency percentile 2024 "x-axis"
- site:usenix.org/system/files "latency" "percentiles" x-axis latency distribution 2025 99.9
