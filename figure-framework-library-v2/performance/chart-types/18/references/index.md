# 18 有序连线散点图 · Connected scatterplot

[图型入口](../guide.md) · [原始记录](records.json) · [全库覆盖](../../../report.md)

严格同型需要实验目的、数据含义和几何编码同时符合。相近图型、布局、附录均单列。下列条目按实际 PDF 位置计，整图、局部、不同格式不重复累计。

**正文实例**　NAACL 2025 · PDF 第 4 页 · Figure 3 · 同策略档位轨迹  
[首选原图](experiments/18_2025_TAF_F3.png) · [绘制分析与来源](experiments/18_2025_TAF_F3.md)  
四列任务共用图例，上下两排分别读两种效果。点由实测时延和效果定位，只有同一策略内真实有序的参数档位才相连。

该实例已满足选图要求，首页记录供查阅。原有裁片和检索历史保留。

## 首页 · 严格 0 / 相近 1 / 布局 0

核对 NAACL 首页质量与等待量轨迹及正文的档位定义。模型族不同、参数顺序不明的折线不收。 补查 ACL、CVF 早退阈值和剪枝率对运行代价的影响，未找到在首页可辨每条系列有序控制量、且两轴均为实测值的其他例图。 另可交叉查阅 34 的 PVLDB 2025 Oze 首页图 1。该图沿请求率扫描连接两项测量，第 11 页说明引用图 9(c) 并筛除长事务中止率达 1% 的档位。图面未逐点标明控制量与缺档，按吞吐时延专项收录，不在此重复计入。

**相近图型**　[Anticipating Future with Large Language Model for Simultaneous Machine Translation](https://aclanthology.org/2025.naacl-long.286/)  
NAACL 2025 · PDF p.1 · Figure 1 · 英中方向 · [原图](teaser/18_2025_TAF_F1.png) · [画法分析](teaser/18_2025_TAF_F1.md) · [来源 PDF](https://aclanthology.org/2025.naacl-long.286.pdf)

**检索记录**

- "Figure 1" "different beam sizes" bleu speed latency trade off model throughput ACL trade-off
- "Figure 1" "Average Lagging" BLEU "latency" site:aclanthology.org pdf simultaneous translation "Figure 1" quality latency curves
- "Figure 1" "speed-accuracy" "threshold" trade-off early exit curve site:openaccess.thecvf.com
- site:openaccess.thecvf.com "different thresholds" "Figure 1." early exit speed accuracy curves trade-off networks "top-1" multiple points models
- site:aclanthology.org "Figure 1:" "trade-off" "early exit" "threshold" accuracy speed-up "Figure 1:" 2024
- site:openaccess.thecvf.com "Figure 1" "different pruning ratios" inference speed accuracy trade-off results speed accuracy "Top-1" model ratios
- site:openaccess.thecvf.com "Figure 1." "Each point" accuracy trade-off "varying" "threshold" latency inference efficiency network thresholds

## 正文 · 严格 1 / 相近 0 / 布局 0

核读同时翻译论文第 4–6 页的策略参数与多方向结果。仅借鉴有真实有序控制量的轨迹。

**严格同型**　[Anticipating Future with Large Language Model for Simultaneous Machine Translation](https://aclanthology.org/2025.naacl-long.286/)  
NAACL 2025 · PDF p.4 · Figure 3 · 同策略档位轨迹 · [原图](experiments/18_2025_TAF_F3.png) · [画法分析](experiments/18_2025_TAF_F3.md) · [来源 PDF](https://aclanthology.org/2025.naacl-long.286.pdf)

**检索记录**

- site:aclanthology.org quality latency tradeoff different wait k BLEU Average lagging simultaneous translation results Figure 2025
- "Figure 1" "Average Lagging" BLEU "latency" site:aclanthology.org pdf simultaneous translation "Figure 1" quality latency curves
