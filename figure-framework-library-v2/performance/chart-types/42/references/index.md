# 42 召回率随 K 变化的阶梯图 · Recall@K

[图型入口](../guide.md) · [原始记录](records.json) · [全库覆盖](../../../report.md)

严格同型需要实验目的、数据含义和几何编码同时符合。相近图型、布局、附录均单列。下列条目按实际 PDF 位置计，整图、局部、不同格式不重复累计。

**正文实例**　COLING 2020 · PDF 第 4 页 · Figure 1  
[首选原图](experiments/42_2020_WikiUMLS_F1.png) · [绘制分析与来源](experiments/42_2020_WikiUMLS_F1.md)  
候选深度按倍增顺序排布，离散点给出各方法的 Recall@K，原例每个查询只有一个真值。原图用线引导阅读，未测整数 K 不作插值，也不把折线当作实测阶梯。

该实例已满足选图要求，首页记录供查阅。原有裁片和检索历史保留。

## 首页 · 严格 0 / 相近 1 / 布局 0

EMNLP 2024 首页明确以 K 为横轴并有 Recall@k 系列。正文未充分说明该序列的召回分母，保留相近图型，不计严格匹配。另查 OpenReview，若干 PDF 访问受限。

**相近图型**　[COMPACT: Compressing Retrieved Documents Actively for Question Answering](https://aclanthology.org/2024.emnlp-main.1194/)  
EMNLP 2024 · PDF p.1 · Figure 1 · [原图](teaser/42_2024_CompAct_F1.png) · [画法分析](teaser/42_2024_CompAct_F1.md) · [来源 PDF](https://aclanthology.org/2024.emnlp-main.1194.pdf)

**检索记录**

- "Figure 1" "recall@k" different values retrieval depth k recall site:aclanthology.org filetype:pdf
- "Figure 1: Recall@K" retrieval top K site:openreview.net filetype:pdf

## 正文 · 严格 1 / 相近 0 / 布局 0

COLING 全文明确一条查询唯一匹配、全量与条件召回的区别。另查 EMNLP 2025 可视分析检索图，其误差线统计定义未能确认。

**严格同型**　[WikiUMLS: Aligning UMLS to Wikipedia via Cross-lingual Neural Ranking](https://aclanthology.org/2020.coling-main.523/)  
COLING 2020 · PDF p.4 · Figure 1 · [原图](experiments/42_2020_WikiUMLS_F1.png) · [画法分析](experiments/42_2020_WikiUMLS_F1.md) · [来源 PDF](https://aclanthology.org/2020.coling-main.523.pdf)

**检索记录**

- "Recall@K" "varying K" retrieval curves site:aclanthology.org filetype:pdf
- "Figure 1: Recall@K" retrieval site:aclanthology.org filetype:pdf
