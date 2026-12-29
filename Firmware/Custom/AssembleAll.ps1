# Assemble all testroms: dIAG28, cAL28-1, cAL28-2 and cAL28-3. Stops at the first one with an error.
#
# Used by the Build and Flash buttons and by the task 'Assemble all' in VS Code.

param(
    [string]$Python = 'py.exe',
    [string]$Sbasm = 'D:\tools\sbasm30312b\sbasm.py'
)

$ErrorActionPreference = 'Stop'

$testroms = @(
    @{ Name = 'dIAG28';  Folder = 'dIAG28'; Main = 'Main.a48' }
    @{ Name = 'cAL28-1'; Folder = 'cAL28';  Main = 'Main1.a48' }
    @{ Name = 'cAL28-2'; Folder = 'cAL28';  Main = 'Main2.a48' }
    @{ Name = 'cAL28-3'; Folder = 'cAL28';  Main = 'Main3.a48' }
)

foreach ($testrom in $testroms) {
    Write-Host "=== $($testrom.Name)" -ForegroundColor Cyan
    # The include paths in the sources are relative to the folder of the main file.
    Push-Location -LiteralPath (Join-Path $PSScriptRoot $testrom.Folder)
    try {
        & $Python $Sbasm $testrom.Main
        $result = $LASTEXITCODE
    } finally {
        Pop-Location
    }
    if ($result -ne 0) {
        # sbasm also writes a .bin file after an error: don't use it.
        Write-Host "$($testrom.Name) has errors: don't use its .bin files." -ForegroundColor Red
        exit $result
    }
}
Write-Host 'All testroms assembled.' -ForegroundColor Green
exit 0
