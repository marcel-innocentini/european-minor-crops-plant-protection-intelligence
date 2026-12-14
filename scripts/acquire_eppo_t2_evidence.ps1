$ErrorActionPreference='Continue'
$root='C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$queue=Import-Csv (Join-Path $root 'data\processed\eurostat_eppo_crosswalk_review_queue.csv')
$t2=$queue | Where-Object {$_.mapping_tier -eq 'T2_SINGULAR_UNIQUE'}
$out=@()
$dir=Join-Path $root 'data\raw\eppo\t2_validation'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
foreach($r in $t2){
  $code=$r.eppo_candidate_codes
  $url="https://gd.eppo.int/taxon/$code"
  $dest=Join-Path $dir ($code+'.html')
  try {
    Invoke-WebRequest -UseBasicParsing -Headers @{'User-Agent'='EMCP-Intelligence/0.1 scientific-research'} -Uri $url -OutFile $dest -TimeoutSec 60
    $sha=(Get-FileHash -Algorithm SHA256 $dest).Hash.ToLower()
    $out += [PSCustomObject]@{eurostat_crop_code=$r.eurostat_crop_code;eurostat_crop_label=$r.eurostat_crop_label;eppo_code=$code;status='OK';url=$url;bytes=(Get-Item $dest).Length;sha256=$sha;retrieved_utc=(Get-Date).ToUniversalTime().ToString('o');path=$dest;error=''}
    Write-Host "OK $($r.eurostat_crop_code) $code"
  } catch {
    $out += [PSCustomObject]@{eurostat_crop_code=$r.eurostat_crop_code;eurostat_crop_label=$r.eurostat_crop_label;eppo_code=$code;status='ERROR';url=$url;bytes='';sha256='';retrieved_utc=(Get-Date).ToUniversalTime().ToString('o');path=$dest;error=$_.Exception.Message}
    Write-Host "ERROR $code $($_.Exception.Message)"
  }
}
$out | Export-Csv -NoTypeInformation -Encoding UTF8 -Path (Join-Path $root 'logs\eppo_t2_validation_acquisition.csv')
Write-Host "T2 pages attempted=$($t2.Count) successful=$(($out|Where-Object {$_.status -eq 'OK'}).Count)"
