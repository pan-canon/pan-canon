#Requires -Version 7.4
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$BerufCli = Join-Path $PSScriptRoot 'beruf.py'
if ($env:BERUF_PYTHON) {
    if (-not [IO.Path]::IsPathFullyQualified($env:BERUF_PYTHON)) {
        throw 'BERUF_PYTHON must be an absolute path to the intended Python executable.'
    }
    $BerufPython = Get-Command -Name $env:BERUF_PYTHON -CommandType Application -ErrorAction Stop
} else {
    $BerufPython = Get-Command python -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $BerufPython) {
        $BerufPython = Get-Command python3 -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    }
}
if (-not $BerufPython) {
    throw 'Install Python 3.11 or later and add the Python executable to PATH.'
}
& $BerufPython.Source -X utf8 -c 'import sys; sys.exit(sys.version_info < (3, 11))'
if ($LASTEXITCODE -ne 0) {
    throw 'Canon Beruf requires Python 3.11 or later.'
}
# Every Python invocation passes -X utf8 explicitly: embedded Python can ignore PYTHONUTF8.
# Match the PowerShell pipe and console encoding to that explicit mode.
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
[Console]::OutputEncoding = $OutputEncoding
