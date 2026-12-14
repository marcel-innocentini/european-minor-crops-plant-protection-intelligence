$ErrorActionPreference='Stop'
$zip='C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence\release\european-minor-crops-plant-protection-intelligence_v0.2.0_candidate.zip'
$tmp=Join-Path $env:TEMP 'emcp_v020_validate'
if(Test-Path $tmp){Remove-Item -Recurse -Force $tmp}
Expand-Archive -Path $zip -DestinationPath $tmp -Force
$req=@(
 'data\processed\eurostat_eppo_crosswalk_v2.csv',
 'data\processed\integrated_crop_country_year_validated_v2_2019_2024.csv',
 'data\processed\murpi_validated_v2_ranked_complete_cases.csv',
 'data\metadata\eppo_t2_public_validation_evidence.csv',
 'reports\TECHNICAL_REPORT_FINAL.pdf',
 'manuscript\MANUSCRIPT_DRAFT.md',
 'RELEASE_CHECKSUMS.sha256'
)
$ok=$true
foreach($f in $req){
  $exists=[bool](Test-Path (Join-Path $tmp $f))
  Write-Host ($f+'='+$exists)
  if(-not $exists){$ok=$false}
}
Write-Host ('FILES='+((Get-ChildItem -Recurse $tmp -File).Count))
Write-Host ('SHA256='+((Get-FileHash -Algorithm SHA256 $zip).Hash.ToLower()))
Write-Host ('REQUIRED_OK='+$ok)
Remove-Item -Recurse -Force $tmp
if(-not $ok){exit 2}
