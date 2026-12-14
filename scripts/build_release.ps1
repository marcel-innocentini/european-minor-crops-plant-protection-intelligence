$ErrorActionPreference='Stop'
$root='C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$version='v0.2.0_candidate'
$releaseRoot=Join-Path $root 'release'
$stage=Join-Path $releaseRoot ('european-minor-crops-plant-protection-intelligence_'+$version)
$zip=$stage+'.zip'

if(Test-Path $stage){ Remove-Item -Recurse -Force $stage }
if(Test-Path $zip){ Remove-Item -Force $zip }
New-Item -ItemType Directory -Force -Path $stage | Out-Null

$rootFiles=@(
 'README.md','LICENSE','CITATION.cff','DATA_LICENSES.md','DATA_SOURCES.md',
 'SCIENTIFIC_DECISIONS.md','VALIDATION_REPORT.md','PROJECT_STATUS.md',
 'PUBLICATION_CHECKLIST.md','RELEASE_NOTES.md','requirements-core.txt'
)
foreach($f in $rootFiles){ if(Test-Path (Join-Path $root $f)){ Copy-Item (Join-Path $root $f) (Join-Path $stage $f) } }

$dirs=@('src','r','tests','scripts','docs','dashboard','figures','manuscript','reports','tableau')
foreach($d in $dirs){
  $src=Join-Path $root $d
  if(Test-Path $src){ Copy-Item -Recurse $src (Join-Path $stage $d) }
}

New-Item -ItemType Directory -Force -Path (Join-Path $stage 'data\processed') | Out-Null
New-Item -ItemType Directory -Force -Path (Join-Path $stage 'data\metadata') | Out-Null

$processed=@(
 'eumuda_official_top50_crops.csv',
 'eumuda_official_grouped_crop_profile.csv',
 'crop_area_trends_2010_2024_balanced_panel.csv',
 'crop_pest_network_edges.csv',
 'crop_pest_network_nodes.csv',
 'eumuda_country_clusters.csv',
 'eumuda_minor_crop_criteria.csv',
 'eumuda_minor_major_collapsed.csv',
 'eurostat_eppo_crosswalk_classified.csv',
 'eurostat_eppo_crosswalk_review_queue.csv',
 'eurostat_eppo_crosswalk_v2.csv',
 'integrated_crop_country_year_validated_v2_2019_2024.csv',
 'crop_country_area_validated_v2_2019_2024.csv',
 'crop_country_pesticide_use_validated_v2_2019_2024.csv',
 'murpi_validated_v2_all_crops.csv',
 'murpi_validated_v2_ranked_complete_cases.csv',
 'murpi_experimental_all_mapped_crops.csv',
 'murpi_experimental_ranked_complete_cases.csv'
)
foreach($f in $processed){
  $src=Join-Path $root ('data\processed\'+$f)
  if(Test-Path $src){ Copy-Item $src (Join-Path $stage ('data\processed\'+$f)) }
}
Copy-Item (Join-Path $root 'data\metadata\*') (Join-Path $stage 'data\metadata') -Force

Get-ChildItem -Recurse $stage -File | Sort-Object FullName | ForEach-Object {
  $rel=$_.FullName.Substring($stage.Length+1)
  $hash=(Get-FileHash -Algorithm SHA256 $_.FullName).Hash.ToLower()
  ($hash+'  '+$rel)
} | Set-Content -Encoding ASCII (Join-Path $stage 'RELEASE_CHECKSUMS.sha256')

Compress-Archive -Path (Join-Path $stage '*') -DestinationPath $zip -CompressionLevel Optimal
$zipHash=(Get-FileHash -Algorithm SHA256 $zip).Hash.ToLower()
$zipInfo=Get-Item $zip
$nl=[Environment]::NewLine
$manifest=(
  'version='+$version+$nl+
  'sha256='+$zipHash+$nl+
  'bytes='+$zipInfo.Length+$nl+
  'created_utc='+((Get-Date).ToUniversalTime().ToString('o'))
)
$manifest | Set-Content -Encoding ASCII (Join-Path $releaseRoot 'release_candidate_manifest_v0.2.0.txt')
$manifest | Set-Content -Encoding ASCII (Join-Path $releaseRoot 'release_candidate_manifest.txt')
Write-Host ('VERSION='+$version)
Write-Host ('ZIP='+$zip)
Write-Host ('BYTES='+$zipInfo.Length)
Write-Host ('SHA256='+$zipHash)
