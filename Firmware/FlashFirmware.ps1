# Program the One ROM with OneromSet.json, asking first which ROM slot to boot.
#
# The menu is built from the config, so it follows any change made there.

param(
    [string]$OneRom = 'D:\tools\onerom.exe',
    [string]$Config = (Join-Path $PSScriptRoot 'OneromSet.json')
)

$ErrorActionPreference = 'Stop'

$json = Get-Content -LiteralPath $Config -Raw -Encoding UTF8 | ConvertFrom-Json

# --boot-slot numbers the ROM slots from 0 and doesn't count plugins.
$slots = @($json.rom_sets | Where-Object {
    @(@($_.chips) + @($_.roms) | Where-Object { $_.type -like '*_plugin' }).Count -eq 0
})

Write-Host ''
Write-Host "$($json.name) - which ROM should One ROM boot?"
Write-Host ''
Write-Host '  0: Clear selection, use the SEL jumpers (default)'
for ($i = 0; $i -lt $slots.Count; $i++) {
    Write-Host "  $($i + 1): $($slots[$i].description)"
}
Write-Host ''

$choice = -1
while ($choice -lt 0) {
    $answer = "$(Read-Host "Choice [0-$($slots.Count), Enter = 0]")".Trim()
    if ($answer -eq '') {
        $choice = 0
    } elseif ($answer -match '^\d{1,3}$' -and [int]$answer -le $slots.Count) {
        $choice = [int]$answer
    } else {
        Write-Host "Please enter a number from 0 to $($slots.Count)."
    }
}

$arguments = @('firmware', 'program', '--config-file', $Config, '-v')
if ($choice -gt 0) {
    $arguments += @('--boot-slot', "$($choice - 1)")
}
# Without --boot-slot the new firmware has no boot slot set, so One ROM reads
# the jumpers. That also clears a boot slot set by an earlier run.

# The ROM file paths in the config are relative to this folder.
Push-Location -LiteralPath $PSScriptRoot
try {
    & $OneRom @arguments
    $result = $LASTEXITCODE
} finally {
    Pop-Location
}
exit $result
