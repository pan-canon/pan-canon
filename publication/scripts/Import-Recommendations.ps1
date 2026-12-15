#Requires -Version 7.4
[CmdletBinding()]
param(
    [ValidateSet('Archive', 'Api', 'Offline', 'PreparePublication')]
    [string] $Mode = 'Offline',
    [string] $Archive,
    [string] $Recipient,
    [string] $Selection,
    [string] $Snapshot
)
. (Join-Path $PSScriptRoot 'Common.ps1')

$BerufArguments = @('recommendations', $Mode)
if ($Archive) { $BerufArguments += @('--archive', $Archive) }
if ($Recipient) { $BerufArguments += @('--recipient', $Recipient) }
if ($Selection) { $BerufArguments += @('--selection', $Selection) }
if ($Snapshot) { $BerufArguments += @('--snapshot', $Snapshot) }
& $BerufPython.Source -X utf8 $BerufCli @BerufArguments
exit $LASTEXITCODE
