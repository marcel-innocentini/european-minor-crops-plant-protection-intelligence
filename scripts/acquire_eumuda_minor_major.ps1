$ErrorActionPreference='Stop'
$root='C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$url='https://www.minoruses.eu/ajax/search_eumuda?action=datatable_minor_major_crops&draw=1&start=0&length=10000&zone=all'
$dest=Join-Path $root 'data\raw\eumuda\eumuda_minor_major_crops_all.json'
Invoke-WebRequest -UseBasicParsing -Headers @{'User-Agent'='EMCP-Intelligence/0.1 scientific-research'} -Uri $url -OutFile $dest -TimeoutSec 180
$sha=(Get-FileHash -Algorithm SHA256 $dest).Hash.ToLower()
$j=Get-Content -Raw $dest | ConvertFrom-Json
$j.data | Export-Csv -NoTypeInformation -Encoding UTF8 -Path (Join-Path $root 'data\interim\eumuda_minor_major_crops.csv')
[PSCustomObject]@{source='EUMUDA Minor/Major Crops';retrieved_utc=(Get-Date).ToUniversalTime().ToString('o');recordsTotal=$j.recordsTotal;recordsFiltered=$j.recordsFiltered;returned=$j.data.Count;bytes=(Get-Item $dest).Length;sha256=$sha;url=$url;path=$dest} | Export-Csv -NoTypeInformation -Encoding UTF8 -Path (Join-Path $root 'logs\eumuda_minor_major_acquisition.csv')
Write-Host "EUMUDA minor/major total=$($j.recordsTotal) returned=$($j.data.Count) bytes=$((Get-Item $dest).Length) sha256=$sha"
