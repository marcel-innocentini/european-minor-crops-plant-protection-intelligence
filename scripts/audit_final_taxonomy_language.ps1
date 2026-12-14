$ErrorActionPreference='Stop'
$root='C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$files=@('README.md','PROJECT_STATUS.md','VALIDATION_REPORT.md','RELEASE_NOTES.md','PUBLICATION_CHECKLIST.md','reports\TECHNICAL_REPORT.md','manuscript\MANUSCRIPT_DRAFT.md','reports\TECHNICAL_REPORT_FINAL.html','docs\MUCFDA2027_PROJECT_EVIDENCE_ONE_PAGE.html','docs\MUCFDA2027_APPLICATION_READINESS.md')
$patterns=@('remain under review','remaining T2','unresolved T2','T2 still under review','Kiwis and Blueberries remain')
$hits=@()
foreach($f in $files){$p=Join-Path $root $f; foreach($pat in $patterns){$m=Select-String -Path $p -SimpleMatch -Pattern $pat; foreach($x in $m){$hits += [PSCustomObject]@{file=$f;pattern=$pat;line=$x.LineNumber;text=$x.Line.Trim()}}}}
if($hits.Count -eq 0){Write-Host 'FINAL_TAXONOMY_LANGUAGE_HITS=0'} else {$hits|Format-Table -AutoSize; Write-Host ('FINAL_TAXONOMY_LANGUAGE_HITS='+$hits.Count); exit 2}
