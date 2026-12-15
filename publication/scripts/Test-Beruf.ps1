#Requires -Version 7.4
[CmdletBinding()]
param(
    [ValidateSet('Sources', 'Governance', 'Draft', 'Release', 'Site')]
    [string] $Mode = 'Release'
)
. (Join-Path $PSScriptRoot 'Common.ps1')

$BerufArguments = @('verify')
switch ($Mode) {
    'Sources' { $BerufArguments += '--sources' }
    'Governance' { $BerufArguments += '--governance' }
    'Draft' { $BerufArguments += '--draft' }
    'Site' { $BerufArguments += '--site' }
}
& $BerufPython.Source -X utf8 $BerufCli @BerufArguments
exit $LASTEXITCODE
