# V03 Pie or donut chart · FastMAC · Figure 1 右侧

## 1. 来源及位置

[FastMAC: Stochastic Spectral Sampling of Correspondence Graph](https://openaccess.thecvf.com/content/CVPR2024/html/Zhang_FastMAC_Stochastic_Spectral_Sampling_of_Correspondence_Graph_CVPR_2024_paper.html) · CVPR 2024 · [取图 PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Zhang_FastMAC_Stochastic_Spectral_Sampling_of_Correspondence_Graph_CVPR_2024_paper.pdf#page=1) · 论文首页第 1 页 · Figure 1 右侧 · **严格同型**。

[400 dpi 原图](FastMAC-p1.png) · [PDF 裁片](FastMAC-p1.pdf) · [独立局部](FastMAC-p1-detail.png) · [对应 PDF](FastMAC-p1-detail.pdf)。附图框 (364, 225, 546, 338) · [原图注文本](FastMAC-p1.caption.txt)。坐标从该版 PDF 左上角起，单位 pt，依次为左上与右下两点 `[49, 222, 546, 342]`。原图字号未知，不能凭截图判定。图号、页序与图注按链接版本，论文年份按发表归属。

## 2. 如何读这份证据

对比两套配置的主要开销构成。绝对时间差由相邻柱图支持，不能由两个等大圆的面积推断。

## 3. 原图的数据和视觉编码

同一测试集和特征条件，原路线与加速路线。每圆按该配置自身总运行时间分配阶段份额。颜色标阶段，扇区角度是份额，局部外移用于突出阶段，圆径不代表总耗时。 本图未以误差区间给出推断精度。标记数量不能代替重复测量次数，未在图内区分的主干、运行和重复设置不另计。

## 4. 版面与上下文

通栏左边为精度和时间关系，中间为阶段耗时条，右侧两个圆图并列，中央下方共用阶段图例。 原裁片宽高比约 4.14∶1，占页面宽度约 81%。以整幅图为上下文，附图不另计。

## 5. 迁移时怎样画

先核阶段互斥与总量，再按每套实测总耗时分别除。保持同阶段同色且同序，以 360° 乘占比得到扇角。小片外置标签，用引线对齐，保留邻图的总量说明。

按照[本型说明](../../guide.md)复核。选择固定起始方向和顺逆时针次序。每个扇区转角为 360°×pᵢ，按累计占比确定起止边界。外半径一致，环图再扣除同心等半径的内圆。 先按最长方法名、最大值和最小有符号读数预留字框。绘第一组后核对原始单位与实际端点，再复制结构并逐项重算。移动重叠标签时保留实际数据位置。

## 6. 可借鉴的处理

一个小环配一项主占比和总量即可。标签放不下时改为单行 100% 堆叠条。 保留上文所列的分组与对照身份。在原图预留区内先对齐读者要比较的两个位置，再让方法区与实验区共用配置短名。

## 7. 使用范围

A4、C1 或 (d)。存在重叠计时则换时间线。两个饼图只是构成局部，独立使用须补总量。 以上重排建议用于新稿。遵循[单色卡与成稿检查](../../../../performance-chart-guidance.md#library-svg)，所有可见文字按论文实际尺寸验收 5–8 pt，原图不改。
