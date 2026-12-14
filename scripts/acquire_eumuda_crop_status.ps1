$ErrorActionPreference='Stop'
$root='C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$pages=@(
  @{name='minor_major_crops';url='https://www.minoruses.eu/eumuda/minor_major_crops';dest='data\raw\eumuda\minor_major_crops.html'},
  @{name='national_crop_areas';url='https://www.minoruses.eu/eumuda/national_crop_areas';dest='data\raw\eumuda\national_crop_areas.html'},
  @{name='legal_notice';url='https://minoruses.eu/media/files/MUCF/Disclaimer_and_Copyright_MUCF_website_2025.pdf';dest='docs\MUCF_Legal_Notice_2025.pdf'}
)
$out=@()
foreach($p in $pages){
  $dest=Join-Path $root $p.dest
  Invoke-WebRequest -UseBasicParsing -Headers @{'User-Agent'='EMCP-Intelligence/0.1 scientific-research'} -Uri $p.url -OutFile $dest -TimeoutSec 120
  $sha=(Get-FileHash -Algorithm SHA256 $dest).Hash.ToLower()
  $out += [PSCustomObject]@{name=$p.name;url=$p.url;retrieved_utc=(Get-Date).ToUniversalTime().ToString('o');bytes=(Get-Item $dest).Length;sha256=$sha;path=$dest}
  Write-Host "OK $($p.name) bytes=$((Get-Item $dest).Length) sha256=$sha"
}
$out | Export-Csv -NoTypeInformation -Encoding UTF8 -Path (Join-Path $root 'logs\eumuda_crop_status_sources.csv')
