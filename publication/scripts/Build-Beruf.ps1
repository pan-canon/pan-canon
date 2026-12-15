#Requires -Version 7.4
[CmdletBinding()]
param(
    [ValidateSet('Draft', 'Release')]
    [string] $Mode = 'Draft',
    [string] $PipelinePath,
    [switch] $RasterMap
)
. (Join-Path $PSScriptRoot 'Common.ps1')

$BerufArguments = @('build', '--mode', $Mode)
if ($PipelinePath) {
    $BerufArguments += @('--pipeline', $PipelinePath)
}
if ($RasterMap) {
    $BerufArguments += '--raster-map'
}
& $BerufPython.Source -X utf8 $BerufCli @BerufArguments
exit $LASTEXITCODE
