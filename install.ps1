param([int]$Id=0,[switch]$Install)
$ErrorActionPreference = 'Stop'
$tools = Get-Content (Join-Path $PSScriptRoot 'tools.json') -Raw | ConvertFrom-Json
if (-not $Install) { $tools | Where-Object {$_.winget_id} | Select-Object id,name,winget_id | Format-Table; return }
$t = $tools | Where-Object {$_.id -eq $Id}
if (-not $t -or -not $t.winget_id) { throw 'Choose a supported ID; other tools require manual review.' }
if (-not (Get-Command winget -ErrorAction SilentlyContinue)) { throw 'winget unavailable.' }
winget show --id $t.winget_id --exact --source winget
if ($LASTEXITCODE -ne 0) { throw 'Package lookup failed.' }
if ((Read-Host 'Verify publisher, version and license above. Type INSTALL to proceed') -cne 'INSTALL') { return }
winget install --id $t.winget_id --exact --source winget
if ($LASTEXITCODE -ne 0) { throw 'Installation did not report success.' }
