# AI4CS · Teaser Figure

一套用于论文首页图的绘制工作流和配套素材库。工作流从论文原文提取核心问题、技术变化与证据，指导绘图 Agent 设计可编辑的 PowerPoint 图形，并通过实际尺寸渲染和独立读图检查表达效果。

[主流程](figure-drawing-workflow/workflow.md) · [Agent 入口](figure-drawing-workflow/AGENTS.md) · [绘图规范](figure-drawing-workflow/references/drawing-rules.md) · [框架指南](figure-framework-library-v2/framework-guide.md) · [验证说明](figure-drawing-workflow/validation/README.md)

## 从哪里开始

| 目的 | 入口 |
|---|---|
| 为一篇新论文作图 | 先读[十一阶段工作流](figure-drawing-workflow/workflow.md)，完成[候选提取、证据核实与主线筛选](figure-drawing-workflow/workflow.md#contribution-selection)后再选版式 |
| 比较整体框架 | [系统总览、方案对照、问题解决、多场景复用](figure-framework-library-v2/framework-guide.md)及[可编辑的空白框架](figure-framework-library-v2/blank-frameworks/) |
| 选择局部画法 | [14 个分区、47 份具体方案](figure-framework-library-v2/subfigure-frameworks/frameworks-index.md)及[组合示例](figure-framework-library-v2/composite-frameworks/ABCD_composite_teaser/README.md) |
| 选择实验结果图 | [14 类意图、48 种主图与 4 种补充画法](figure-framework-library-v2/performance/index.md)，附[实例与原始出处](figure-framework-library-v2/performance/examples.md) |
| 核对配色、布局与审查 | [10 套色卡](figure-drawing-workflow/xhs_tonal_luxe_10cards_rgb.csv)、[图文与布局规则](figure-drawing-workflow/references/drawing-rules.md)、[独立 Reviewer 指令](figure-drawing-workflow/templates/review.template.md) |

## 本地使用

保留两个目录的同级结构，工作流和素材库会按相对路径互相引用。下载后用浏览器打开 `figure-framework-library-v2/index.html` 浏览本地画廊。用于新论文时，请在完成论文分析后再浏览具体模板。

```powershell
git clone https://github.com/ququ-t/AI4CS.git
Set-Location AI4CS

# 查看可用工具和初始化参数
python -B -X utf8 figure-drawing-workflow/scripts/pptx_helpers.py doctor
python -B -X utf8 figure-drawing-workflow/scripts/init_run.py --help
```

新任务从 [AGENTS.md](figure-drawing-workflow/AGENTS.md) 和 [workflow.md](figure-drawing-workflow/workflow.md) 开始。向绘图 Agent 提供论文、补充材料、版面尺寸和独立输出目录。`init_run.py` 只建立任务记录，论文判断、作图、实图检查和独立审查分别执行。自动检查通过后仍须核对论文证据和真实导出图。

环境以 Python 3.12 为测试基准。离线测试使用 NumPy 和 Pillow。原生绘图助手依赖 Node.js 和已有的 `@oai/artifact-tool` 运行环境。PowerPoint 分组及真实导出还需要 Windows、桌面版 PowerPoint 和 PowerShell。具体依赖、可选验证与路径配置见[验证说明](figure-drawing-workflow/validation/README.md)。

## 离线验证

```powershell
# 在仓库根目录运行
python -B -X utf8 figure-framework-library-v2/performance/verify.py
Set-Location figure-drawing-workflow
python -B -X utf8 -m unittest discover -s validation -p "test_*.py"
```

## 素材来源与使用范围

[主图清单](figure-framework-library-v2/manifest.jsonl)、分区索引及实验图目录保留论文来源、裁切信息和适用范围。参考图用于分析科研图形的组织方式。第三方图片、论文裁片及其内容的权利归相应权利人所有。请查阅原始来源和许可，使用时注明出处。示例中的数据不能用作新论文的实验结果。

仓库不含作者本机的论文草稿、历史运行目录、临时下载缓存、审查记录或登录凭据。历史来源中未随库分发的本地文件，请依据所附的论文链接或文献记录核对。
