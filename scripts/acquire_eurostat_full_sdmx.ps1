$ErrorActionPreference = 'Stop'
$root='C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$datasets=@('APRO_CPSH1','APRO_CPNH1','AEI_FM_SALPEST09','AEI_PESTUSE')
$out=@()
foreach($ds in $datasets){
  $url="https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/$ds/?format=TSV"
  $dest=Join-Path $root ("data\raw\eurostat\"+$ds.ToLower()+"_full.tsv")
  $ts=(Get-Date).ToUniversalTime().ToString('o')
  try {
    Invoke-WebRequest -UseBasicParsing -Headers @{'User-Agent'='EMCP-Intelligence/0.1 scientific-research'} -Uri $url -OutFile $dest -TimeoutSec 180
    $fi=Get-Item $dest
    $sha=(Get-FileHash -Algorithm SHA256 $dest).Hash.ToLower()
    $lines=(Get-Content $dest | Measure-Object -Line).Lines
    $out += [PSCustomObject]@{dataset=$ds;status='OK';bytes=$fi.Length;lines=$lines;sha256=$sha;retrieved_utc=$ts;url=$url;path=$dest;error=''}
    Write-Host "OK $ds bytes=$($fi.Length) lines=$lines sha256=$sha"
  } catch {
    $out += [PSCustomObject]@{dataset=$ds;status='ERROR';bytes='';lines='';sha256='';retrieved_utc=$ts;url=$url;path=$dest;error=$_.Exception.Message}
    Write-Host "ERROR $ds $($_.Exception.Message)"
  }
}
$out | Export-Csv -NoTypeInformation -Encoding UTF8 -Path (Join-Path $root 'logs\eurostat_full_sdmx.csv')
