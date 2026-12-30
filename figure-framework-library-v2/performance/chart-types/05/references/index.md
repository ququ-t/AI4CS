# 05 零心差值条 · Diverging delta bars

[图型入口](../guide.md) · [原始记录](records.json) · [全库覆盖](../../../report.md)

严格同型需要实验目的、数据含义和几何编码同时符合。相近图型、布局、附录均单列。下列条目按实际 PDF 位置计，整图、局部、不同格式不重复累计。

## 首页 · 严格 1 / 相近 1 / 布局 0

核查 NeurIPS 的 AMORLIP 首图只展示正差，其他材料多为实际水平，未计双向条。 补查 ACL、EMNLP 和 CVF 的性能增减、微调退化和迁移例外。ACL 2025 A Little Human Data 首页是差值曲线，ACL 2023 Token Dropping 各组为绝对值，未列入。CVPR 2026 IAD 首页保留正负整组条，已核对第 7 页表 4 的平均分与差值。

**相近图型**　[AMORLIP: Efficient Language-Image Pretraining via Amortization](https://papers.neurips.cc/paper_files/paper/2025/hash/445ff69ea52306c704fcd8a003b3d28b-Abstract-Conference.html)  
NeurIPS 2025 · PDF p.1 · Figure 1 · [原图](teaser/AMORLIP-p1.png) · [画法分析](teaser/AMORLIP-p1.md) · [来源 PDF](https://papers.neurips.cc/paper_files/paper/2025/file/445ff69ea52306c704fcd8a003b3d28b-Paper-Conference.pdf)

**严格同型**　[From Infusion to Assimilation Distillation for Medical Image Segmentation](https://openaccess.thecvf.com/content/CVPR2026/html/Hong_From_Infusion_to_Assimilation_Distillation_for_Medical_Image_Segmentation_CVPR_2026_paper.html)  
CVPR 2026 · PDF p.1 · Figure 1 · 完整双系列差值条 · [原图](teaser/05_2026_IAD_F1.png) · [画法分析](teaser/05_2026_IAD_F1.md) · [来源 PDF](https://openaccess.thecvf.com/content/CVPR2026/papers/Hong_From_Infusion_to_Assimilation_Distillation_for_Medical_Image_Segmentation_CVPR_2026_paper.pdf)

**检索记录**

- "Figure 1" absolute change accuracy gains drops negative baseline performance bar ACL filetype:pdf
- site:aclanthology.org/2025.acl-long "Figure 1" positive negative performance change baseline bars improvement drop
- site:aclanthology.org "Figure 1: Performance changes" LLM baseline absolute accuracy tasks drops
- site:aclanthology.org "Figure 1: Performance difference" relative improvement with vs without tasks changes accuracy
- site:openaccess.thecvf.com "Figure 1. Performance changes" relative drop gains compared to baseline accuracy
- site:aclanthology.org "Figure 1: Change in accuracy" prompting negative changes absolute difference 2025
- site:aclanthology.org "Figure 1: Accuracy change" tasks languages improvement relative degradation
- site:aclanthology.org "Figure 1: Performance gains" drops decrease relative to baseline red bars 2025 tasks
- site:aclanthology.org "Figure 1" "negative" "positive" "performance change" tasks gains drops 2025 baseline bars percentage points prompt
- site:aclanthology.org "Figure 1: Performance differences" LLM scores models 2025 change positive negative across datasets
- site:aclanthology.org "Figure 1: Difference in accuracy" results prompting models errors 2025 2026
- site:aclanthology.org "Figure 1: Relative performance" multilingual degradation 2025 2026 languages accuracy bar gains decreases
- site:aclanthology.org "Figure 1:" "Red bars" improvements negative changes decline accuracy LLM gains prompting relative decrease
- site:openaccess.thecvf.com "Figure 1." "negative transfer" relative performance improvement compared to single task bars 2025 2026 tasks
- site:aclanthology.org "Figure 1:" "Performance change" forgetting general capabilities fine-tuning versus base model 2025
- site:aclanthology.org "Figure 1:" "Performance gains" drop bars 2025 across tasks model prompt origin improvement regressions
- site:aclanthology.org "Figure 1:" "accuracy drops" model prompting gains comparison accuracy gains 2026 vertical bars improvement percentage points
- site:openaccess.thecvf.com "Figure 1." accuracy drop different models relative to baseline improvement "negative" 2025 model degradation delta generalization tasks
- site:openaccess.thecvf.com "Figure 1." "performance changes" baseline change accuracy gains drops 2025 zero shot compared datasets few shot
- site:aclanthology.org "Figure 1:" "Changes in performance" multilingual models relative to different language chat multilingual 2024 2025
- site:aclanthology.org "Figure 1:" "accuracy gains" percentage points ground truth models baseline gains drops percentage points red blue 2026
- site:aclanthology.org "Figure 1:" "performance gap" "negative values" 2025 2026 models accuracy differences

## 正文 · 严格 1 / 相近 0 / 布局 0

核查同文任务分解，零线两侧确有相反方向的实测变化。

**严格同型**　[AMORLIP: Efficient Language-Image Pretraining via Amortization](https://papers.neurips.cc/paper_files/paper/2025/hash/445ff69ea52306c704fcd8a003b3d28b-Abstract-Conference.html)  
NeurIPS 2025 · PDF p.7 · Figure 2 · [原图](experiments/AMORLIP-p7.png) · [画法分析](experiments/AMORLIP-p7.md) · [来源 PDF](https://papers.neurips.cc/paper_files/paper/2025/file/445ff69ea52306c704fcd8a003b3d28b-Paper-Conference.pdf)

**检索记录**

- "Figure" absolute change accuracy gains drops negative baseline performance bar ACL results filetype:pdf
- site:aclanthology.org/2025.acl-long "Figure 1" positive negative performance change baseline bars improvement drop
