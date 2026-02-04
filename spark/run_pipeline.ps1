# Run the PySpark pipeline with correct Python on Windows
# Fixes: "Cannot run program 'py -3.10'" and HADOOP_HOME/winutils errors

# HADOOP_HOME for winutils.exe (run scripts/setup_winutils.ps1 first)
$hadoopDir = Join-Path $PSScriptRoot "..\hadoop"
if (Test-Path (Join-Path $hadoopDir "bin\winutils.exe")) {
    $env:HADOOP_HOME = (Resolve-Path $hadoopDir).Path
} elseif ($env:HADOOP_HOME) {
    # Use existing HADOOP_HOME
} else {
    Write-Warning "HADOOP_HOME not set. Run: .\scripts\setup_winutils.ps1"
}

# Prefer Python 3.10 or 3.11 (required for PySpark on Windows - 3.12+ has issues)
$candidates = @(
    "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python310\python.exe",
    "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python311\python.exe",
    "python"
)
$pythonPath = "python"
foreach ($c in $candidates) {
    if ($c -eq "python" -or (Test-Path $c)) {
        $pythonPath = $c
        break
    }
}

$env:PYSPARK_PYTHON = $pythonPath
$env:PYSPARK_DRIVER_PYTHON = $pythonPath

spark-submit --packages org.postgresql:postgresql:42.6.0 run_pipeline.py
