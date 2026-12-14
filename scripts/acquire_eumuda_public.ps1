$ErrorActionPreference='Stop'
$root='C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$url='https://www.minoruses.eu/ajax/search_eumuda?action=datatable_minor_uses_detailed&draw=1&start=0&length=10000'
$dest=Join-Path $root 'data\raw\eumuda\eumuda_detailed_all.json'
Invoke-WebRequest -UseBasicParsing -Headers @{'User-Agent'='EMCP-Intelligence/0.1 scientific-research'} -Uri $url -OutFile $dest -TimeoutSec 180
$sha=(Get-FileHash -Algorithm SHA256 $dest).Hash.ToLower()
$j=Get-Content -Raw $dest | ConvertFrom-Json
$manifest=[PSCustomObject]@{
  source='EUMUDA detailed public Table of Needs'
  retrieved_utc=(Get-Date).ToUniversalTime().ToString('o')
  recordsTotal=$j.recordsTotal
  recordsFiltered=$j.recordsFiltered
  returned=$j.data.Count
  bytes=(Get-Item $dest).Length
  sha256=$sha
  url=$url
  path=$dest
}
$manifest | Export-Csv -NoTypeInformation -Encoding UTF8 -Path (Join-Path $root 'logs\eumuda_public_acquisition.csv')
$j.data | Export-Csv -NoTypeInformation -Encoding UTF8 -Path (Join-Path $root 'data\interim\eumuda_detailed_public.csv')
Write-Host "EUMUDA total=$($j.recordsTotal) returned=$($j.data.Count) bytes=$((Get-Item $dest).Length) sha256=$sha"
