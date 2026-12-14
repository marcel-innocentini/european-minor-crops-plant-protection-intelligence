$ErrorActionPreference = 'Stop'
$root = 'C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence'
$py = 'C:\Program Files\QGIS 3.28.6\apps\Python39\python.exe'
$r = 'C:\Program Files\R\R-4.3.3\bin\Rscript.exe'
$log = Join-Path $root 'logs\run_analysis_latest.log'

function Run-Step {
    param([string]$Name,[string]$Exe,[string]$Script)
    $start = Get-Date
    Write-Host "=== $Name ==="
    $savedPreference = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    & $Exe $Script 2>&1 | Tee-Object -FilePath $log -Append
    $code = $LASTEXITCODE
    $ErrorActionPreference = $savedPreference
    if ($code -ne 0) { throw "$Name failed with exit code $code" }
    $sec = ((Get-Date)-$start).TotalSeconds
    Write-Host ("PASS {0} ({1:N1}s)" -f $Name,$sec)
}

"Analysis run UTC: $((Get-Date).ToUniversalTime().ToString('o'))" | Set-Content -Encoding UTF8 $log
Run-Step '01 Normalize Eurostat TSV' $py (Join-Path $root 'src\ingestion\eurostat_tsv_to_long.py')
Run-Step '02 Audit Eurostat' $r (Join-Path $root 'r\audit_eurostat_tsv.R')
Run-Step '03 Audit EUMUDA' $r (Join-Path $root 'r\audit_eumuda.R')
Run-Step '04 Build crop crosswalk candidates' $py (Join-Path $root 'src\harmonisation\build_crop_crosswalk.py')
Run-Step '05 Classify crop crosswalk' $py (Join-Path $root 'src\harmonisation\classify_crosswalk_candidates.py')
Run-Step '06 Build country crosswalk' $py (Join-Path $root 'src\harmonisation\build_country_crosswalk.py')
Run-Step '07 Collapse EUMUDA minor-major status' $py (Join-Path $root 'src\harmonisation\collapse_minor_major_status.py')
Run-Step '08 Build integrated crop-country fact' $py (Join-Path $root 'src\harmonisation\build_integrated_crop_country_fact.py')
Run-Step '09 Rebuild integrated fact v2' $py (Join-Path $root 'src\harmonisation\rebuild_integrated_fact_v2.py')
Run-Step '10 Audit pesticide-use coverage' $py (Join-Path $root 'src\validation\audit_pesticide_use_coverage.py')
Run-Step '11 Reconcile EUMUDA priority pairs' $py (Join-Path $root 'src\validation\reconcile_eumuda_priority_pairs.py')
Run-Step '12 Build official grouped crop profile' $py (Join-Path $root 'src\prioritisation\build_official_grouped_crop_profile.py')
Run-Step '13 Build experimental MURPI' $py (Join-Path $root 'src\prioritisation\build_murpi_experimental.py')
Run-Step '14 Validate MURPI in R' $r (Join-Path $root 'r\validate_murpi.R')
Run-Step '15 Build crop-pest network' $py (Join-Path $root 'src\analysis\build_crop_pest_network.py')
Run-Step '16 Cluster countries' $r (Join-Path $root 'r\cluster_countries_eumuda.R')
Run-Step '17 Crop area trends' $py (Join-Path $root 'src\analysis\crop_area_trends.py')
Run-Step '18 Prepare BI exports' $py (Join-Path $root 'src\visualisation\prepare_bi_exports.py')
Run-Step '19 Build static dashboard' $py (Join-Path $root 'src\visualisation\build_static_dashboard.py')
Run-Step '20 Publication figures' $r (Join-Path $root 'r\make_publication_figures.R')
Run-Step '21 Automated tests' $py (Join-Path $root 'tests\test_pipeline.py')

$done = (Get-Date).ToUniversalTime().ToString('o')
"ALL ANALYSIS STEPS PASSED UTC: $done" | Tee-Object -FilePath $log -Append
