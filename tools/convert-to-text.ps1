param(
    [Parameter(Mandatory)] [string]$SourceDir,
    [Parameter(Mandatory)] [string]$OutDir
)
# Converts every .doc/.docx under SourceDir to UTF-8 .txt under OutDir, preserving folders.
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
$src = (Resolve-Path $SourceDir).Path
New-Item -ItemType Directory -Force $OutDir | Out-Null
$out = (Resolve-Path $OutDir).Path
$ok = 0; $fail = 0
Get-ChildItem $src -Recurse -Include *.doc, *.docx | ForEach-Object {
    $rel = $_.FullName.Substring($src.Length).TrimStart('\')
    $target = Join-Path $out ([IO.Path]::ChangeExtension($rel, '.txt'))
    New-Item -ItemType Directory -Force (Split-Path $target) | Out-Null
    try {
        $doc = $word.Documents.Open($_.FullName, $false, $true)
        $text = $doc.Content.Text
        $doc.Close(0)
        [IO.File]::WriteAllText($target, ($text -replace "`r", "`n"), (New-Object Text.UTF8Encoding $false))
        $ok++
    } catch {
        Write-Output "FAILED: $rel  $($_.Exception.Message)"
        $fail++
    }
}
$word.Quit()
Write-Output "Converted $ok, failed $fail"
