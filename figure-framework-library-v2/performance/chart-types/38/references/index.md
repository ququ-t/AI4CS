# 38 ROC 曲线 · ROC curve

[图型入口](../guide.md) · [原始记录](records.json) · [全库覆盖](../../../report.md)

严格同型需要实验目的、数据含义和几何编码同时符合。相近图型、布局、附录均单列。下列条目按实际 PDF 位置计，整图、局部、不同格式不重复累计。

**正文实例**　EMNLP 2025 · PDF 第 6 页 · Figure 2  
[首选原图](experiments/38_2025_RuleDiscovery_F2.png) · [绘制分析与来源](experiments/38_2025_RuleDiscovery_F2.md)  
用假阳性率和真阳性率构成两轴，每条线对应一个评分策略的阈值扫描。对角虚线提供随机判别参照，先核定正类再比较。

该实例已满足选图要求，首页记录供查阅。原有裁片和检索历史保留。

## 首页 · 严格 0 / 相近 0 / 布局 0

检索 CVPR、ICCV、PMLR、ACL 及 TACL。CVPR 稀有类首页是排序示意加汇总值，TACL 的 Figure 1 实际在第 7 页，两者均不计首页 ROC。补查 NeurIPS 相关 PDF，首页无对应曲线。

**检索记录**

- "Figure 1" "ROC curves" detection site:openaccess.thecvf.com filetype:pdf
- "Figure 1: ROC" detection site:aclanthology.org filetype:pdf
- "Figure 1" "ROC" low FPR site:openaccess.thecvf.com/content/ICCV2025/papers OR site:openaccess.thecvf.com/content/CVPR2024/papers filetype:pdf
- "Figure 1" "ROC" "true positive rate" site:proceedings.neurips.cc/paper_files filetype:pdf -supplemental
- "Figure 1." "ROC curve" face detection site:openaccess.thecvf.com -supplemental -supplementary filetype:pdf

## 正文 · 严格 1 / 相近 0 / 布局 0

EMNLP 2025 正文 Figure 2 明确横纵轴、正类及固定 TPR 比较。排除只有 AUROC 总分的候选。

**严格同型**　[Rule Discovery for Natural Language Inference Data Generation Using Out-of-Distribution Detection](https://aclanthology.org/2025.emnlp-main.1319/)  
EMNLP 2025 · PDF p.6 · Figure 2 · [原图](experiments/38_2025_RuleDiscovery_F2.png) · [画法分析](experiments/38_2025_RuleDiscovery_F2.md) · [来源 PDF](https://aclanthology.org/2025.emnlp-main.1319.pdf)

**检索记录**

- "ROC curves" FPR TPR detection site:aclanthology.org filetype:pdf
- "Figure 1: ROC" detection evaluation site:proceedings.mlr.press filetype:pdf
