$ErrorActionPreference = 'Continue'
$root = 'C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$base = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data'
$script:rows = @()

function Fetch-Year {
  param([string]$Dataset,[int]$Year,[string]$Subdir)
  $url = "$base/${Dataset}?format=JSON&lang=EN&geoLevel=country&time=$Year"
  $dest = Join-Path $root "data\raw\eurostat\$Subdir\${Dataset}_${Year}.json"
  New-Item -ItemType Directory -Force -Path (Split-Path $dest -Parent) | Out-Null
  $ts = (Get-Date).ToUniversalTime().ToString('o')
  try {
    Invoke-WebRequest -UseBasicParsing -Headers @{'User-Agent'='EMCP-Intelligence/0.1 scientific-research'} -Uri $url -OutFile $dest -TimeoutSec 120
    $info = Get-Item $dest
    $hash = (Get-FileHash -Algorithm SHA256 $dest).Hash.ToLower()
    $script:rows += [PSCustomObject]@{dataset=$Dataset;year=$Year;status='OK';bytes=$info.Length;sha256=$hash;retrieved_utc=$ts;url=$url;path=$dest;error=''}
    Write-Host "OK $Dataset $Year $($info.Length)"
  } catch {
    $script:rows += [PSCustomObject]@{dataset=$Dataset;year=$Year;status='ERROR';bytes='';sha256='';retrieved_utc=$ts;url=$url;path=$dest;error=$_.Exception.Message}
    Write-Host "ERROR $Dataset $Year $($_.Exception.Message)"
  }
}

foreach ($y in 2010..2026) { Fetch-Year 'apro_cpsh1' $y 'apro_cpsh1_by_year' }
foreach ($y in 2010..2026) { Fetch-Year 'apro_cpnh1' $y 'apro_cpnh1_by_year' }
foreach ($y in 2010..2026) { Fetch-Year 'aei_pestuse' $y 'aei_pestuse_by_year' }

$script:rows | Export-Csv -NoTypeInformation -Encoding UTF8 -Path (Join-Path $root 'logs\eurostat_chunks.csv')
Write-Host "Completed $($script:rows.Count) chunk requests"
