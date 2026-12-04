# Open the report in Word, read the page number of every heading and caption, save pages.json and the PDF.
param([string]$Docx, [string]$Json, [string]$Pdf)
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
  $d = $word.Documents.Open($Docx, $false, $true)
  $d.Repaginate()
  $map = [ordered]@{}
  foreach ($p in $d.Paragraphs) {
    $style = $p.Style.NameLocal
    if ($style -notin @('ReportTitle', 'ReportHeading', 'ReportCaption')) { continue }
    $text = $p.Range.Text.Trim()
    $page = $p.Range.Information(1)   # wdActiveEndAdjustedPageNumber
    if ($style -eq 'ReportTitle') { $key = ($text -split "[`v`r`n]")[0].Trim() }
    elseif ($style -eq 'ReportCaption') { $key = ($text -split ':')[0].Trim() }
    else { $key = $text }
    if (-not $map.Contains($key)) { $map[$key] = $page }
  }
  $d.ExportAsFixedFormat($Pdf, 17)    # wdExportFormatPDF
  $pages = $d.ComputeStatistics(2)
  $d.Close($false)
  $map | ConvertTo-Json | Out-File -Encoding utf8 $Json
  "total pages: $pages; entries: $($map.Count)"
} finally { $word.Quit() }
