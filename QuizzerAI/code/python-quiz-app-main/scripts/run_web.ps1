$ProjectRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $ProjectRoot
$env:PYTHONPATH = $ProjectRoot
if (-not $env:QUIZZER_HOST) { $env:QUIZZER_HOST = "0.0.0.0" }
if (-not $env:QUIZZER_PORT) { $env:QUIZZER_PORT = "8080" }
& (Join-Path $ProjectRoot ".venv\Scripts\python.exe") (Join-Path $ProjectRoot "src\main.py")
