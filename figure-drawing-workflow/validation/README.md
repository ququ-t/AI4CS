# 工作流验证

在 `figure-drawing-workflow/` 目录执行下列命令。请保留同级的 [figure-framework-library-v2](../../figure-framework-library-v2/) 及其完整文件结构。绘图任务与验收步骤见[主流程](../workflow.md)。

## 离线测试

建议使用 Python 3.12，并在该解释器中准备好 NumPy 和 Pillow。下列命令中的 `python` 指向这个解释器。

```powershell
python -B -X utf8 -m unittest discover -s validation -p "test_*.py" -v
```

用例覆盖贡献与主框选择、绘图规范、视觉分组、字号、空白测量、审查证据和实验图型选型。测试在内存或临时目录中构造样例，无需论文原稿、Node.js 或 PowerPoint。

[实验图型测试](test_performance_selection.py)还会读取同级素材库的入口、图型指南、模板和参考图片，运行库中的查询与尺寸检查。多骨干网络用例采用 3 个骨干网络、3 个数据集、5 个方法的合成矩阵，在每个组合内相对固定基线计算 36 个差值，包含正值、零值和负值。它检查图型选择，不验证论文来源或实际实验结果。

## 原生绘图环境

[绘图助手](../scripts/pptx_helpers.py)调用 Node.js 和已有的 `@oai/artifact-tool`。工具会从随附的 Python 或 Node.js 安装位置定位依赖。自定义安装可设置环境变量 `FIGURE_RUNTIME_DEPENDENCIES`，指向包含 `node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs` 的依赖根目录。原生分组还需要 lxml。

```powershell
python -B -X utf8 scripts/pptx_helpers.py doctor
```

检查输出中的 `node`、`artifact_tool_exists` 和 `powershell`。此命令仅探测环境。实际分组与渲染需要 Windows、PowerShell 和已安装且能通过 COM 调用的 Microsoft PowerPoint。

## 可选的 PowerPoint 导出检查

在具备上述渲染条件的环境中，另准备 python-pptx、NumPy 和 Pillow。以下脚本用 python-pptx 生成合成图，再用 PowerPoint 从保存的文件导出预览。每轮使用全新的输出目录，保留同一轮的文件位置以供核对导出记录。

```powershell
$root = Join-Path ([System.IO.Path]::GetTempPath()) ("figure-tests-" + [guid]::NewGuid())
$contribution = Join-Path $root "contribution"
$icons = Join-Path $root "icons"

python -B -X utf8 validation/contribution_visual.py --out $contribution
python -B -X utf8 validation/check_contribution_export.py --out $contribution

python -B -X utf8 validation/visual_regression.py --out $icons
python -B -X utf8 validation/visual_regression.py --out $icons --verify
python -B -X utf8 validation/check_icon_first_export.py --out $icons
```

第一组核对贡献位置、字号和留白，包含应被拒收的反例。第二组核对图形、间距与无字图的证据。导出脚本可用 `--powershell` 指定 PowerShell 可执行文件。自动检查完成后，科学准确性、盲读、独立审查与用户确认仍需按主流程分别完成。

仓库不含历史论文副本、旧任务目录、旧导出物或旧验证报告。以上命令用于在当前环境复测，不代表已执行原生导出或已取得任何论文的验收结论。
