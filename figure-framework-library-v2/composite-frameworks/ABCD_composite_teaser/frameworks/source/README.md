# 重新生成通用框架

直接编辑 PPTX 或 SVG 无需此步骤。完整重建依赖原项目的两份历史 PPTX，发布版未附带这些原件。只需校验已收录文件时可直接跳至[检查已收录的文件](#检查已收录的文件)。需要批量调整几何时，先复制到本次运行目录。历史源文件与素材库按只读使用。

## 生成过程

1. [build_scenes.mjs](build_scenes.mjs) 在同一套 pt 坐标内构建四个区及整图，使用 Node 与 `@oai/artifact-tool` 生成原生候选 PPTX 和场景描述。中间的 `drafts` 还没有回填历史扇环，不能交付。
2. [rebuild.py](rebuild.py) 读取本项目归档的两份原生 PPTX，按对象名提取几何和适用的文本框属性。模板文字、填充色、位置与语义重新生成。保留分组，移除编辑锁。由已保存的 PPTX 读取路径、对象名及文本，结合场景风格生成分组 SVG。该导出仅覆盖此生成器所用的形状、折线路径与单行文本，不是任意 PPTX 转 SVG 工具。
3. 原型 p 取自 [PEAR v5](../../references/pear_v5.png) 的标题、瓶颈短语、输入卡、主体和九个扇环。原型 d 取自 [DPara wide v5](../../references/dpara_wide_v5.png) 的十六个扇环、分界及网格。具体 PPTX 路径和新旧对象对照见 [manifest.json](../../manifest.json) 的 `historical_prototypes` 和 `source_shapes`。没有复制原文字、判断、图片或数据工作簿。
4. 需要为论文绘制新数据时，调用 [plot_geometry.mjs](../../panels/d_experimental_evidence/frameworks/plot_geometry.mjs)，按[输入格式](../../panels/d_experimental_evidence/frameworks/README.md)把返回值交给自己的原生对象构建代码。纯模板重建不需要实验数据。

## 本项目 PowerShell 用法

从 AI4CS 根目录执行。需要带 lxml 的 Python 3、Node 和本机 Codex 运行时中的 `@oai/artifact-tool`。若 Node 来自其他环境，请把 `$env:RUNTIME_NODE_MODULES` 设为包含该包的 node_modules 目录，并按本机实际位置指定 Python。PPTX 和 SVG 的生成不启动 PowerPoint。实际 PNG 使用 Windows 桌面 PowerPoint 和项目的现有导出工具。

```powershell
$entry = 'figure-framework-library-v2/composite-frameworks/ABCD_composite_teaser'
$nodeBin = Split-Path (Get-Command node).Source
$deps = Split-Path (Split-Path $nodeBin)
$py = Join-Path $deps 'python/python.exe'
$out = Join-Path 'codex_workplace' ('abcd-rebuild-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
& $py -B -X utf8 "$entry/frameworks/source/rebuild.py" --history 'figure1-teaser_figure' --out $out
if ($LASTEXITCODE -ne 0) { throw 'Vector build failed' }
$entries = (Get-Content -Raw -Encoding utf8 "$out/build.json" | ConvertFrom-Json).templates
foreach ($entryInfo in $entries) {
    $name = $entryInfo.id
    $file = Join-Path "$out/vectors" ($entryInfo.folder + '/' + $name + '.pptx')
    $width = [int]($entryInfo.wh_pt[0] * 5)
    $small = [int]($entryInfo.wh_pt[0] * 1.5)
    & $py -B -X utf8 'figure-drawing-workflow/scripts/render_pptx.py' --pptx $file --out-dir "$out/render/$name" --artifact-id $name --version rebuild --width-px $width --paper-width-px $small --timeout 180
    if ($LASTEXITCODE -ne 0) { throw "Render failed for $name" }
}
```

输出位于新目录的 `vectors`、`render` 与 `build.json`。脚本拒绝覆写非空构建目录，导出工具为每个输入保留回执。独立页面各多 5 pt 边距。已有 PPTX 的压缩包时间、生成环境或 ID 可能令同样构图的哈希不同，发布时按本次回执逐一核对。

## 复查

- 打开保存的 PPTX，确认仅一页且有原生组、文本、轮廓和路径。复制一份修改主体标题、一个能力符号及该格颜色，另存后重开，确认没有联动修改其余状态。部分 PowerPoint 接口会直接列出大组内的所有叶对象，按稳定对象名访问。
- 对比真实导出与 SVG，按目标栏宽核查文字、圆环边界、引线和图表基线。SVG 中的每个对象用 `id` 定位。复制两个相同模板到一个 SVG 文档前给副本 ID 加前缀。字体依赖 Arial 或兼容替代字体，在不同阅读器中行基线和虚线相位可略有差异。
- 核实没有旧方法名、数值或状态。此处的原生轴和图元没有 Excel 绑定。正式图要另做科学与数值核验。若两份历史 PPTX 或所需对象改名，需恢复对应原型或显式更新映射，不能静默采用其他版本。

## 检查已收录的文件

在项目根目录用 Python 3 运行以下只读命令。

```powershell
python -B -X utf8 figure-framework-library-v2/composite-frameworks/ABCD_composite_teaser/frameworks/source/check_library.py
```

[check_library.py](check_library.py) 仅用 Python 标准库。它检查已发布模板和预览的指纹、单页结构、PPTX 与 SVG 的文字和 ID、能力占位及参考图。若另有完整历史工程，可追加参数 `--project <原项目根目录>` 校验原始文件。该命令不会重新渲染，也不替代目视核对或论文审查。
