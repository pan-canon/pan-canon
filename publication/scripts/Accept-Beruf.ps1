#Requires -Version 7.4
[CmdletBinding()]
param()
. (Join-Path $PSScriptRoot 'Common.ps1')

if ($env:CI -or $env:GITHUB_ACTIONS -or [Console]::IsInputRedirected) {
    throw 'Run Accept-Beruf.ps1 in an interactive author session after reviewing the listed draft PDFs.'
}
$BerufReviewJson = & $BerufPython.Source -X utf8 $BerufCli review
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}
$BerufReview = $BerufReviewJson | ConvertFrom-Json
Write-Host 'Review each draft PDF and its source material before signing off on this edition.'
foreach ($BerufDocument in $BerufReview.documents) {
    Write-Host "  $BerufDocument"
}
$BerufDecision = Read-Host 'Type PASS after manual review, or press Enter to exit'
if ($BerufDecision -cne 'PASS') {
    Write-Host 'Manual acceptance was not recorded.'
    exit 1
}
$BerufDecision | & $BerufPython.Source -X utf8 $BerufCli _record-acceptance $BerufReview.challenge
exit $LASTEXITCODE
