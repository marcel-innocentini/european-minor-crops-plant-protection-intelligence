$ErrorActionPreference='Stop'
$root='C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$py='C:\Program Files\QGIS 3.28.6\apps\Python39\python.exe'
$norm=Join-Path $root 'src\ingestion\eurostat_tsv_to_long.py'
$outdir=Join-Path $root 'data\processed\eurostat'

& $py $norm | Out-Null
if($LASTEXITCODE -ne 0){ throw 'first normalization failed' }
$h1=@{}
Get-ChildItem (Join-Path $outdir '*_long.csv.gz') | ForEach-Object {
  $h1[$_.Name]=(Get-FileHash -Algorithm SHA256 $_.FullName).Hash.ToLower()
}

& $py $norm | Out-Null
if($LASTEXITCODE -ne 0){ throw 'second normalization failed' }
$all=$true
Get-ChildItem (Join-Path $outdir '*_long.csv.gz') | Sort-Object Name | ForEach-Object {
  $h2=(Get-FileHash -Algorithm SHA256 $_.FullName).Hash.ToLower()
  $same=($h1[$_.Name] -eq $h2)
  if(-not $same){ $all=$false }
  Write-Host "$($_.Name),same=$same,sha256=$h2"
}
Write-Host "ALL_DETERMINISTIC=$all"
if(-not $all){ exit 2 }
