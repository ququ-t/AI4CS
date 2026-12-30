param([Parameter(Mandatory=$true)][string]$InputPptx,[Parameter(Mandatory=$true)][string]$OutputPptx,[Parameter(Mandatory=$true)][string]$Manifest)
$ErrorActionPreference='Stop';$app=$null;$deck=$null
try{
 $app=New-Object -ComObject PowerPoint.Application
 $deck=$app.Presentations.Open($InputPptx,0,0,0)
 if($deck.Slides.Count -ne 1){throw 'Grouping helper expects one figure/work-page; multi-page authoring must group each page explicitly.'}
 $slide=$deck.Slides.Item(1);$items=Get-Content -LiteralPath $Manifest -Raw -Encoding UTF8|ConvertFrom-Json
 foreach($key in @($items|Select-Object -ExpandProperty panel -Unique)){
  $names=@($items|Where-Object {$_.panel -eq $key}|Select-Object -ExpandProperty name)
  if($names.Count -lt 2){continue}
  $g=$slide.Shapes.Range([object[]]$names).Group();$g.Name='Panel_'+$key
 }
 $deck.SaveAs($OutputPptx,24)
}finally{
 if($null -ne $deck){$deck.Close();[void][Runtime.InteropServices.Marshal]::ReleaseComObject($deck)}
 if($null -ne $app){if($app.Presentations.Count -eq 0){$app.Quit()};[void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)}
}
