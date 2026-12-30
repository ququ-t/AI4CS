<#
Native saved-PPTX export. Called by render_pptx.py with structured subprocess args.
No Save/SaveAs, grouping, input repair, editing, dependency installation or TeX.
Opens only the named PPTX, read-only and without a window. A presentation already
open in the user's PowerPoint is rejected rather than reused or closed.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$InputPptx,
    [Parameter(Mandatory=$true)][string]$OutputDir,
    [Parameter(Mandatory=$true)][string]$ReportPath,
    [Parameter(Mandatory=$true)][string]$ResultPath,
    [int]$WidthPx = 0,
    [double]$Dpi = 600,
    [int]$PaperWidthPx = 0,
    [switch]$ExportPdf
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version 2.0
[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
$OutputEncoding = [Console]::OutputEncoding

function Write-RenderStage([string]$Stage) { [Console]::Error.WriteLine('renderer-stage: ' + $Stage) }

function Release-ComObject($Value) {
    if ($null -ne $Value -and [Runtime.InteropServices.Marshal]::IsComObject($Value)) {
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($Value)
    }
}

function Read-Shape($Shape, [string]$ShapePath, [int]$Depth = 0) {
    if ($Depth -gt 40) { throw "Shape hierarchy exceeds supported report depth at $ShapePath" }
    $record = [ordered]@{
        name = [string]$Shape.Name
        type = [int]$Shape.Type
        path = $ShapePath
        left = [double]$Shape.Left
        top = [double]$Shape.Top
        width = [double]$Shape.Width
        height = [double]$Shape.Height
        rotation = [double]$Shape.Rotation
    }
    $frame = $null; $range = $null; $font = $null
    try {
        if ([int]$Shape.HasTextFrame -eq -1) {
            $frame = $Shape.TextFrame2
            if ([int]$frame.HasText -eq -1) {
                $range = $frame.TextRange
                $record.text = [string]$range.Text
                $record.font = $null
                $record.fontSize = $null
                $record.boundWidth = $null
                $record.boundHeight = $null
                try {
                    $font = $range.Font
                    $fontName = [string]$font.Name
                    $fontSize = [double]$font.Size
                    if ($fontName) { $record.font = $fontName }
                    if ($fontSize -gt 0) { $record.fontSize = $fontSize }
                    $record.boundWidth = [double]$range.BoundWidth
                    $record.boundHeight = [double]$range.BoundHeight
                    $record.marginLeft = [double]$frame.MarginLeft
                    $record.marginRight = [double]$frame.MarginRight
                    $record.marginTop = [double]$frame.MarginTop
                    $record.marginBottom = [double]$frame.MarginBottom
                    $record.wordWrap = [int]$frame.WordWrap
                    $record.autoSize = [int]$frame.AutoSize
                    if (-not $fontName -or $fontSize -le 0) {
                        $record.text_metrics_note = 'Mixed or unavailable font properties; inspect rendered text and native runs manually.'
                    }
                } catch {
                    $record.text_metrics_error = $_.Exception.Message
                }
            }
        }
    } catch {
        $record.text_inspection_error = $_.Exception.Message
    } finally {
        Release-ComObject $font
        Release-ComObject $range
        Release-ComObject $frame
    }
    $children = New-Object 'System.Collections.Generic.List[object]'
    if ([int]$Shape.Type -eq 6) {
        $groupItems = $null
        try {
            $groupItems = $Shape.GroupItems
            for ($index = 1; $index -le $groupItems.Count; $index++) {
                $child = $null
                try {
                    $child = $groupItems.Item($index)
                    $children.Add((Read-Shape $child ($ShapePath + '/group/' + $index) ($Depth + 1)))
                } finally { Release-ComObject $child }
            }
        } finally { Release-ComObject $groupItems }
    } elseif ([int]$Shape.Type -eq 19) {
        # Native table-cell text is not present in the table shape's TextFrame.
        $table = $null
        try {
            $table = $Shape.Table
            $rows = $null; $columns = $null
            try {
                $rows = $table.Rows; $columns = $table.Columns
                $rowCount = [int]$rows.Count; $columnCount = [int]$columns.Count
            } finally { Release-ComObject $rows; Release-ComObject $columns }
            for ($row = 1; $row -le $rowCount; $row++) {
                for ($column = 1; $column -le $columnCount; $column++) {
                    $cell = $null; $cellShape = $null
                    try {
                        $cell = $table.Cell($row, $column)
                        $cellShape = $cell.Shape
                        $children.Add((Read-Shape $cellShape ($ShapePath + '/cell/' + $row + '/' + $column) ($Depth + 1)))
                    } finally { Release-ComObject $cellShape; Release-ComObject $cell }
                }
            }
        } finally { Release-ComObject $table }
    }
    if ($children.Count -gt 0) { $record.children = @($children.ToArray()) }
    return [pscustomobject]$record
}

$app = $null; $presentations = $null; $deck = $null
$createdApplication = $false; $openedByThisScript = $false
$oldAlerts = $null; $failure = $null
try {
    $InputPptx = [IO.Path]::GetFullPath($InputPptx)
    $OutputDir = [IO.Path]::GetFullPath($OutputDir)
    $ReportPath = [IO.Path]::GetFullPath($ReportPath)
    $ResultPath = [IO.Path]::GetFullPath($ResultPath)
    if (-not (Test-Path -LiteralPath $InputPptx -PathType Leaf)) { throw "Saved input PPTX not found: $InputPptx" }
    if ([IO.Path]::GetExtension($InputPptx).ToLowerInvariant() -ne '.pptx') { throw 'Input must be an already-saved .pptx file.' }
    if ($WidthPx -lt 0 -or $PaperWidthPx -lt 0 -or $Dpi -le 0 -or [double]::IsNaN($Dpi) -or [double]::IsInfinity($Dpi)) {
        throw 'Width/DPI values must be positive; zero WidthPx selects DPI mode.'
    }
    foreach ($path in @($ReportPath, $ResultPath)) {
        if ($path -eq $InputPptx) { throw 'A report path must not replace the input PPTX.' }
        if (Test-Path -LiteralPath $path) { throw "Refusing to overwrite report: $path" }
    }
    if (-not (Test-Path -LiteralPath $OutputDir -PathType Container)) {
        New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null
    }
    $inputHash = (Get-FileHash -LiteralPath $InputPptx -Algorithm SHA256).Hash.ToLowerInvariant()
    try { $app = [Runtime.InteropServices.Marshal]::GetActiveObject('PowerPoint.Application') } catch { $app = $null }
    if ($null -eq $app) {
        try { $app = New-Object -ComObject PowerPoint.Application; $createdApplication = $true }
        catch { throw ('Installed Microsoft PowerPoint COM is unavailable. Installations are not performed by this renderer. ' + $_.Exception.Message) }
    }
    $presentations = $app.Presentations
    for ($index = 1; $index -le $presentations.Count; $index++) {
        $existing = $null
        try {
            $existing = $presentations.Item($index)
            if ([string]::Equals([string]$existing.FullName, $InputPptx, [StringComparison]::OrdinalIgnoreCase)) {
                throw "The input PPTX is already open in PowerPoint. Close it or render a saved copy: $InputPptx"
            }
        } finally { Release-ComObject $existing }
    }
    $oldAlerts = [int]$app.DisplayAlerts
    $app.DisplayAlerts = 1  # ppAlertsNone, restored in finally for an existing app.
    $deck = $presentations.Open($InputPptx, -1, 0, 0) # ReadOnly, not Untitled, WithWindow=false
    $openedByThisScript = $true
    if ([int]$deck.ReadOnly -ne -1) { throw 'PowerPoint did not open the saved PPTX read-only.' }
    $pageSetup = $null; $slides = $null
    try {
        $pageSetup = $deck.PageSetup
        $widthPt = [double]$pageSetup.SlideWidth
        $heightPt = [double]$pageSetup.SlideHeight
        $slides = $deck.Slides
        $slideCount = [int]$slides.Count
        if ($widthPt -le 0 -or $heightPt -le 0 -or $slideCount -lt 1) { throw 'PowerPoint reported an invalid canvas or no slides.' }
        if ($WidthPx -gt 0) { $mainWidth = $WidthPx }
        else { $mainWidth = [int][Math]::Max(1, [Math]::Round($widthPt / 72.0 * $Dpi)) }
        $mainHeight = [int][Math]::Max(1, [Math]::Round($mainWidth * $heightPt / $widthPt))
        $exports = New-Object 'System.Collections.Generic.List[object]'
        $slideReports = New-Object 'System.Collections.Generic.List[object]'
        # Preflight the complete output set before the first export.
        for ($slideIndex = 1; $slideIndex -le $slideCount; $slideIndex++) {
            $paths = @((Join-Path $OutputDir ('slide_{0:000}.png' -f $slideIndex)))
            if ($PaperWidthPx -gt 0) { $paths += Join-Path $OutputDir ('slide_{0:000}_paper.png' -f $slideIndex) }
            foreach ($path in $paths) {
                if ($path -eq $InputPptx -or (Test-Path -LiteralPath $path)) { throw "Refusing to overwrite PNG: $path" }
            }
        }
        $pdfPath = Join-Path $OutputDir 'render.pdf'
        if ($ExportPdf -and (Test-Path -LiteralPath $pdfPath)) { throw "Refusing to overwrite PDF: $pdfPath" }
        for ($slideIndex = 1; $slideIndex -le $slideCount; $slideIndex++) {
            $slide = $null; $shapes = $null
            try {
                $slide = $slides.Item($slideIndex)
                $path = Join-Path $OutputDir ('slide_{0:000}.png' -f $slideIndex)
                $slide.Export($path, 'PNG', $mainWidth, $mainHeight)
                $exports.Add([pscustomobject]@{slide=$slideIndex; path=$path; width_px=$mainWidth; height_px=$mainHeight})
                if ($PaperWidthPx -gt 0) {
                    $paperHeight = [int][Math]::Max(1, [Math]::Round($PaperWidthPx * $heightPt / $widthPt))
                    $path = Join-Path $OutputDir ('slide_{0:000}_paper.png' -f $slideIndex)
                    $slide.Export($path, 'PNG', $PaperWidthPx, $paperHeight)
                    $exports.Add([pscustomobject]@{slide=$slideIndex; path=$path; width_px=$PaperWidthPx; height_px=$paperHeight})
                }
                $shapeReports = New-Object 'System.Collections.Generic.List[object]'
                $shapes = $slide.Shapes
                for ($shapeIndex = 1; $shapeIndex -le $shapes.Count; $shapeIndex++) {
                    $shape = $null
                    try {
                        $shape = $shapes.Item($shapeIndex)
                        $shapeReports.Add((Read-Shape $shape ('slide/' + $slideIndex + '/shape/' + $shapeIndex)))
                    } finally { Release-ComObject $shape }
                }
                $slideReports.Add([pscustomobject]@{slide=$slideIndex; shapes=@($shapeReports.ToArray())})
            } finally { Release-ComObject $shapes; Release-ComObject $slide }
        }
        $pdf = $null
        if ($ExportPdf) {
            Write-RenderStage 'exporting PDF copy'
            # SaveCopyAs exports ppSaveAsPDF (32) without renaming, saving, or
            # replacing the open read-only PPTX. EmbedTrueTypeFonts=msoFalse.
            # This avoids the PS7 COM binder's ExportAsFixedFormat enum failure.
            $deck.SaveCopyAs($pdfPath, 32, 0)
            if (-not [string]::Equals([string]$deck.FullName, $InputPptx, [StringComparison]::OrdinalIgnoreCase) -or [int]$deck.ReadOnly -ne -1) {
                throw 'PDF copy export unexpectedly changed the open read-only input presentation identity.'
            }
            $pdf = $pdfPath
            Write-RenderStage 'PDF copy exported'
        }
        $renderer = [ordered]@{name='Microsoft PowerPoint COM'; version=[string]$app.Version}
        $canvas = [ordered]@{width_pt=$widthPt; height_pt=$heightPt; slide_count=$slideCount}
        $objectReport = [ordered]@{
            schema_version=1
            input=[ordered]@{path=$InputPptx; sha256=$inputHash}
            renderer=$renderer
            canvas=$canvas
            slides=@($slideReports.ToArray())
            limitations=@('Object bounds and font metrics do not prove legibility, semantic correctness, or editability. Inspect the saved PPTX and rendered previews.')
        }
        $objectReport | ConvertTo-Json -Depth 100 | Set-Content -LiteralPath $ReportPath -Encoding UTF8
        Write-RenderStage 'object report written'
        if ((Get-FileHash -LiteralPath $InputPptx -Algorithm SHA256).Hash.ToLowerInvariant() -ne $inputHash) {
            throw 'The saved input PPTX changed during rendering.'
        }
        [ordered]@{renderer=$renderer; canvas=$canvas; exports=@($exports.ToArray()); pdf=$pdf; object_report=$ReportPath} |
            ConvertTo-Json -Depth 100 | Set-Content -LiteralPath $ResultPath -Encoding UTF8
        Write-RenderStage 'native result written'
    } finally { Release-ComObject $slides; Release-ComObject $pageSetup }
} catch {
    $failure = $_.Exception.Message
} finally {
    # Never close a presentation discovered in the user's running PowerPoint.
    if ($openedByThisScript -and $null -ne $deck) {
        try {
            Write-RenderStage 'closing renderer-owned presentation'
            # Reading a repaired deck can dirty its in-memory state. Marking it
            # Saved suppresses a close-time prompt; it never writes the PPTX.
            $deck.Saved = -1
            $deck.Close()
            Write-RenderStage 'renderer-owned presentation closed'
        } catch { if ($null -eq $failure) { $failure = 'Could not close the renderer-opened presentation: ' + $_.Exception.Message } }
    }
    Release-ComObject $deck
    Write-RenderStage 'presentation proxy released'
    if ($null -ne $app -and $null -ne $oldAlerts) {
        try { $app.DisplayAlerts = $oldAlerts } catch { }
    }
    # Release only this process's proxies. Never call Application.Quit: a COM
    # creation call can attach to an application the user already owns.
    Release-ComObject $presentations
    Write-RenderStage 'presentations proxy released'
    Release-ComObject $app
    Write-RenderStage 'application proxy released'
}
if ($null -ne $failure) {
    [Console]::Error.WriteLine('PowerPoint export failed: ' + $failure)
    [Environment]::Exit(1)
}
Write-RenderStage 'cleanup completed'
# PowerShell 7 host teardown can wait indefinitely on Office RCW finalization.
# The owned deck is closed and our proxies are released before exiting this
# dedicated renderer process. No PowerPoint process is killed or quit here.
[Environment]::Exit(0)


