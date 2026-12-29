param([string]$ToolBin)
$ErrorActionPreference = 'Stop'
if (-not $ToolBin) {
    $command = Get-Command avr-gcc.exe -ErrorAction SilentlyContinue
    if ($command) {
        $ToolBin = Split-Path -Parent $command.Source
    } else {
        $command = Get-ChildItem -Path "$env:LOCALAPPDATA\Arduino15\packages\arduino\tools\avr-gcc\*\bin\avr-gcc.exe" -ErrorAction SilentlyContinue |
             Sort-Object LastWriteTime -Descending | Select-Object -First 1
        if ($command) { $ToolBin = $command.DirectoryName }
    }
}
if (-not $ToolBin) { throw 'Provide -ToolBin with the path to the AVR compiler bin directory.' }
Push-Location -LiteralPath $PSScriptRoot
try {
    & (Join-Path $ToolBin 'avr-gcc.exe') -mmcu=attiny406 -Os -std=gnu11 -Wall -Wextra -Werror -ffunction-sections -fdata-sections '-Wl,--gc-sections' -o jewellery.elf main.c
    if ($LASTEXITCODE -ne 0) { throw 'AVR compilation or link failed.' }
    & (Join-Path $ToolBin 'avr-size.exe') jewellery.elf
    if ($LASTEXITCODE -ne 0) { throw 'Size check failed.' }
    & (Join-Path $ToolBin 'avr-objcopy.exe') -O ihex -R .eeprom jewellery.elf jewellery.hex
    if ($LASTEXITCODE -ne 0) { throw 'Intel HEX generation failed.' }
    Write-Output "Application built at $(Join-Path $PSScriptRoot 'jewellery.hex')"
} finally {
    Pop-Location
}
