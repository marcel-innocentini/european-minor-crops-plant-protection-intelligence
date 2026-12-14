$ErrorActionPreference = 'Continue'
$root = 'C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$log = Join-Path $root 'logs\acquisition_phase1.csv'
$rows = @()

function Fetch-Source {
  param([string]$Name,[string]$Url,[string]$RelativePath)
  $dest = Join-Path $root $RelativePath
  $dir = Split-Path $dest -Parent
  New-Item -ItemType Directory -Force -Path $dir | Out-Null
  $ts = (Get-Date).ToUniversalTime().ToString('o')
  try {
    Invoke-WebRequest -UseBasicParsing -Headers @{'User-Agent'='EMCP-Intelligence/0.1 scientific-research'} -Uri $Url -OutFile $dest -TimeoutSec 120
    $info = Get-Item $dest
    $hash = (Get-FileHash -Algorithm SHA256 $dest).Hash.ToLower()
    $rows += [PSCustomObject]@{name=$Name;url=$Url;retrieved_utc=$ts;status='OK';bytes=$info.Length;sha256=$hash;path=$RelativePath;error=''}
    Write-Host "OK $Name $($info.Length) bytes $hash"
  } catch {
    $rows += [PSCustomObject]@{name=$Name;url=$Url;retrieved_utc=$ts;status='ERROR';bytes='';sha256='';path=$RelativePath;error=$_.Exception.Message}
    Write-Host "ERROR $Name $($_.Exception.Message)"
  }
}

$base = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data'
Fetch-Source 'Eurostat apro_cpsh1 country 2010-latest' "$base/apro_cpsh1?format=JSON&lang=EN&geoLevel=country&sinceTimePeriod=2010" 'data\raw\eurostat\apro_cpsh1_country_2010_latest.json'
Fetch-Source 'Eurostat apro_cpnh1 country 2010-latest' "$base/apro_cpnh1?format=JSON&lang=EN&geoLevel=country&sinceTimePeriod=2010" 'data\raw\eurostat\apro_cpnh1_country_2010_latest.json'
Fetch-Source 'Eurostat aei_fm_salpest09 country 2011-latest' "$base/aei_fm_salpest09?format=JSON&lang=EN&geoLevel=country&sinceTimePeriod=2011" 'data\raw\eurostat\aei_fm_salpest09_country_2011_latest.json'
Fetch-Source 'Eurostat aei_pestuse country 2010-latest' "$base/aei_pestuse?format=JSON&lang=EN&geoLevel=country&sinceTimePeriod=2010" 'data\raw\eurostat\aei_pestuse_country_2010_latest.json'

Fetch-Source 'Eurostat crop production metadata' 'https://ec.europa.eu/eurostat/cache/metadata/en/apro_cp_esms.htm' 'data\raw\eurostat\apro_cp_metadata.html'
Fetch-Source 'Eurostat pesticide sales metadata' 'https://ec.europa.eu/eurostat/cache/metadata/en/aei_fm_salpest09_esms.htm' 'data\raw\eurostat\aei_fm_salpest09_metadata.html'
Fetch-Source 'Eurostat pesticide use metadata' 'https://ec.europa.eu/eurostat/cache/metadata/en/aei_pestuse_esms.htm' 'data\raw\eurostat\aei_pestuse_metadata.html'

Fetch-Source 'EUMUDA grouped needs' 'https://www.minoruses.eu/eumuda/table_minor_uses' 'data\raw\eumuda\table_minor_uses_grouped.html'
Fetch-Source 'EUMUDA individual needs page' 'https://www.minoruses.eu/eumuda/minor_uses_detailled' 'data\raw\eumuda\table_minor_uses_individual.html'
Fetch-Source 'EPPO codes information' 'https://www.eppo.int/RESOURCES/eppo_databases/eppo_codes' 'data\raw\eppo\eppo_codes_information.html'
Fetch-Source 'EPPO Global Database landing' 'https://gd.eppo.int/' 'data\raw\eppo\global_database_landing.html'
Fetch-Source 'EPPO MUCFDA2027 vacancy' 'https://jobs.eppo.int/jobs/mucfda2027' 'docs\MUCFDA2027_official_snapshot.html'

$rows | Export-Csv -NoTypeInformation -Encoding UTF8 -Path $log
Write-Host "Manifest: $log"
