param([Parameter(Mandatory)] [string]$SourceDir, [Parameter(Mandatory)] [string]$OutFile)
# Dumps every .doc/.docx as raw structure: paragraphs outside tables, plus table cells with row/col.
# Interpretation (title / ingredients / directions) happens later in build-recipes.py.
$word = New-Object -ComObject Word.Application; $word.Visible = $false; $word.DisplayAlerts = 0
$src = (Resolve-Path $SourceDir).Path
function Clean([string]$t) { ($t -replace "[\a]", '' -replace "`v", "`n" -replace "`r", "`n").Trim() }
$all = @()
Get-ChildItem $src -Recurse -Include *.doc, *.docx | ForEach-Object {
  $rel = $_.FullName.Substring($src.Length).TrimStart('\')
  try {
    $doc = $word.Documents.Open($_.FullName, $false, $true)
    $tables = @()
    foreach ($t in $doc.Tables) {
      $cells = @()
      foreach ($c in $t.Range.Cells) { $cells += [ordered]@{ row = $c.RowIndex; col = $c.ColumnIndex; text = (Clean $c.Range.Text) } }
      $tables += , @{ cells = $cells }
    }
    $outside = @()
    foreach ($p in $doc.Paragraphs) {
      if (-not $p.Range.Information(12)) { $outside += (Clean $p.Range.Text) }
    }
    $all += [ordered]@{ file = $rel; tables = $tables; outside = $outside }
    $doc.Close(0)
  } catch { Write-Output "FAILED: $rel  $($_.Exception.Message)" }
}
$word.Quit()
$json = ConvertTo-Json $all -Depth 8
[IO.File]::WriteAllText($OutFile, $json, (New-Object Text.UTF8Encoding $false))
Write-Output "Dumped $($all.Count) documents"
