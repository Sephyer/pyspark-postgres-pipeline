# Download winutils.exe and hadoop.dll for PySpark on Windows
# Required to fix: HADOOP_HOME and hadoop.home.dir are unset

$hadoopVersion = "3.3.5"
$baseUrl = "https://github.com/cdarlint/winutils/raw/master/hadoop-$hadoopVersion/bin"
$targetDir = Join-Path $PSScriptRoot "..\hadoop\bin"

if (-not (Test-Path $targetDir)) {
    New-Item -ItemType Directory -Path $targetDir -Force | Out-Null
}

$files = @("winutils.exe", "hadoop.dll")
foreach ($file in $files) {
    $url = "$baseUrl/$file"
    $dest = Join-Path $targetDir $file
    if (-not (Test-Path $dest)) {
        Write-Host "Downloading $file..."
        try {
            Invoke-WebRequest -Uri $url -OutFile $dest -UseBasicParsing
            Write-Host "  Done."
        } catch {
            Write-Host "  Failed: $_" -ForegroundColor Red
            Write-Host "  Manual: Download from $url and save to $dest"
        }
    } else {
        Write-Host "$file already exists."
    }
}

$hadoopHome = (Resolve-Path (Join-Path $targetDir "..")).Path
Write-Host "`nHADOOP_HOME = $hadoopHome"
Write-Host "Add to run_pipeline.ps1 or set permanently:"
Write-Host "  `$env:HADOOP_HOME = `"$hadoopHome`""
