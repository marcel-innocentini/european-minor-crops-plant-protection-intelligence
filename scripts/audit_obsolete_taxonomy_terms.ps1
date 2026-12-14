$ErrorActionPreference='Stop'
$root='C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$files=@('VALIDATION_REPORT.md','README.md','PUBLICATION_CHECKLIST.md','PROJECT_STATUS.md','RELEASE_NOTES.md','reports\TECHNICAL_REPORT.md','manuscript\MANUSCRIPT_DRAFT.md','reports\TECHNICAL_REPORT_FINAL.html','docs\MUCFDA2027_PROJECT_EVIDENCE_ONE_PAGE.html','docs\MUCFDA2027_APPLICATION_READINESS.md')
$patterns=@('106 aggregate','4 T2','Four T2','four remaining T2','Four unique T2','four unresolved T2')
$hits=@()
foreach($f in $files){$p=Join-Path $root $f; foreach($pat in $patterns){$m=Select-String -Path $p -SimpleMatch -Pattern $pat; foreach($x in $m){$hits += [PSCustomObject]@{file=$f;pattern=$pat;line=$x.LineNumber;text=$x.Line.Trim()}}}}
if($hits.Count -eq 0){Write-Host 'OBSOLETE_HITS=0'} else {$hits | Format-Table -AutoSize; Write-Host ('OBSOLETE_HITS='+$hits.Count); exit 2}
