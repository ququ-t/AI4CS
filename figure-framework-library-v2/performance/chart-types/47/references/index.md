# 47 火焰图 · CPU flame graph

[图型入口](../guide.md) · [原始记录](records.json) · [全库覆盖](../../../report.md)

严格同型需要实验目的、数据含义和几何编码同时符合。相近图型、布局、附录均单列。下列条目按实际 PDF 位置计，整图、局部、不同格式不重复累计。

**正文实例**　OSDI 2024 · PDF 第 5 页 · Figure 2  
[首选原图](experiments/2024_OSDI_HongMeng_F2.png) · [绘制分析与来源](experiments/2024_OSDI_HongMeng_F2.md)  
由下向上追踪调用深度，框宽对应累计 CPU 权重。局部框和引线标出热点，横向位置不表示程序执行时间。

该实例已满足选图要求，首页记录供查阅。原有裁片和检索历史保留。

## 首页 · 严格 0 / 相近 0 / 布局 0

按 CPU flame graph 和调用栈搜索，多篇仅提到 perf。HongMeng 的实图在第 5 页，未找到第一页真实采样栈。

**检索记录**

- "Figure 1" "flame graph" OSDI OR SOSP OR ATC 2025
- "CPU flame graph" "Figure" site:vldb.org after:2024-01-01
- "Flame graph" "Figure" performance profiling stacked site:usenix.org/system/files after:2024-01-01
- site:arxiv.org "Figure" "CPU Flame graph" function 2025 after:2024-01-01
- site:arxiv.org "flamegraph" "Figure" cpu flamegraphs perf after:2024-01-01

## 正文 · 严格 1 / 相近 0 / 布局 0

HongMeng Figure 2 呈现 CPU 调用栈热点。Opening Up Kernel-Bypass TCP Stacks 仅提取样用途，QDSR 的统计柱不纳入。

**严格同型**　[Microkernel Goes General: Performance and Compatibility in the HongMeng Production Microkernel](https://www.usenix.org/conference/osdi24/presentation/chen-haibo)  
OSDI 2024 · PDF p.5 · Figure 2 · [原图](experiments/2024_OSDI_HongMeng_F2.png) · [画法分析](experiments/2024_OSDI_HongMeng_F2.md) · [来源 PDF](https://www.usenix.org/system/files/osdi24-chen-haibo.pdf)

**检索记录**

- site:usenix.org/system/files "flame graph" 2024 OR 2025
- "CPU flame graph" "Figure" site:vldb.org after:2024-01-01
- "Flame graph" "Figure" performance profiling stacked site:usenix.org/system/files after:2024-01-01
- site:arxiv.org "Figure" "CPU Flame graph" function 2025 after:2024-01-01
- site:arxiv.org "flamegraph" "Figure" cpu flamegraphs perf after:2024-01-01
