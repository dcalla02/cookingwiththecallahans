param([Parameter(Mandatory)] [string]$SourceDir, [Parameter(Mandatory)] [string]$OutDir, [int]$TimeoutSec = 40)
# Copies every .docx and converts every .doc to .docx under OutDir (same relative paths).
# Each .doc runs in its own job with its own Word, so one bad file can't hang the batch.
$src = (Resolve-Path $SourceDir).Path
New-Item -ItemType Directory -Force $OutDir | Out-Null; $out = (Resolve-Path $OutDir).Path
$ok = 0; $fail = 0
foreach ($f in Get-ChildItem $src -Recurse -Include *.doc, *.docx) {
  $rel = $f.FullName.Substring($src.Length).TrimStart('\')
  $target = if ($f.Extension -eq '.docx') { Join-Path $out $rel } else { Join-Path $out ($rel + 'x') }
  New-Item -ItemType Directory -Force (Split-Path $target) | Out-Null
  if ($f.Extension -eq '.docx') { Copy-Item -LiteralPath $f.FullName $target -Force; $ok++; continue }
  $before = @(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object Id)
  $j = Start-Job -ArgumentList $f.FullName, $target {
    param($in, $to)
    $w = New-Object -ComObject Word.Application; $w.DisplayAlerts = 0
    $d = $w.Documents.Open($in, $false, $true, $false); $d.SaveAs2($to, 16); $d.Close(0); $w.Quit()
  }
  if (Wait-Job $j -Timeout $TimeoutSec) { Receive-Job $j -ErrorAction SilentlyContinue | Out-Null }
  Remove-Job $j -Force
  # kill only Word instances this file's job started
  Get-Process WINWORD -ErrorAction SilentlyContinue | Where-Object { $before -notcontains $_.Id } | Stop-Process -Force
  if (Test-Path -LiteralPath $target) { $ok++ } else { Write-Output "FAILED: $rel"; $fail++ }
}
Write-Output "Done $ok, failed $fail"
