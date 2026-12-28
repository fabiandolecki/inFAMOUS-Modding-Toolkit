$ErrorActionPreference = 'Stop'
$tools = Get-Content (Join-Path $PSScriptRoot 'tools.json') -Raw | ConvertFrom-Json
$tools | ForEach-Object {
  $found = if ($_.command) { Get-Command $_.command -ErrorAction SilentlyContinue | Select-Object -First 1 }
  [PSCustomObject]@{ Id=$_.id; Name=$_.name; Path=if ($found) {$found.Source} else {'Not detected; manual check required'} }
} | Format-Table -AutoSize
