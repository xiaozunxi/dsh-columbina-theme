# Install the Columbina theme into the DSH desktop profile.
# Usage: powershell -ExecutionPolicy Bypass -File .\scripts\install-local.ps1
# Optional: -ProfilePath <dir> -PluginPath <dir> -SkipPnpm
[CmdletBinding()]
param(
  [string]$ProfilePath = (Join-Path $env:USERPROFILE '.dsh\profiles\desktop'),
  [string]$PluginPath = '',
  [switch]$SkipPnpm
)

$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrWhiteSpace($PluginPath)) { $PluginPath = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path }
$packageName = '@local/dsh-columbina-theme'
$packageFile = Join-Path $PluginPath 'package.json'
$profileFile = Join-Path $ProfilePath 'package.json'

if (-not (Test-Path $packageFile)) { throw "plugin package.json not found: $packageFile" }
if (-not (Test-Path $profileFile)) { throw "profile package.json not found: $profileFile" }

$pkg = Get-Content $packageFile -Raw | ConvertFrom-Json
if ($pkg.name -ne $packageName) { throw "unexpected package name: $($pkg.name)" }

$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$backup = "$profileFile.bak-$stamp"
Copy-Item $profileFile $backup
Write-Host "backup: $backup"

$profile = Get-Content $profileFile -Raw | ConvertFrom-Json
if ($null -eq $profile.dependencies) {
  $profile | Add-Member -NotePropertyName dependencies -NotePropertyValue ([pscustomobject]@{})
}
$linkSpec = 'link:' + ($PluginPath -replace '\\', '/')
if ($profile.dependencies.PSObject.Properties.Name -contains $packageName) {
  $profile.dependencies.$packageName = $linkSpec
} else {
  $profile.dependencies | Add-Member -NotePropertyName $packageName -NotePropertyValue $linkSpec
}

if ($null -eq $profile.dsh) {
  $profile | Add-Member -NotePropertyName dsh -NotePropertyValue ([pscustomobject]@{})
}
if ($null -eq $profile.dsh.profile) {
  $profile.dsh | Add-Member -NotePropertyName profile -NotePropertyValue ([pscustomobject]@{})
}
$bundles = @($profile.dsh.profile.bundles)
if ($bundles -notcontains $packageName) {
  $profile.dsh.profile | Add-Member -NotePropertyName bundles -NotePropertyValue (@($bundles) + $packageName) -Force
}

$json = $profile | ConvertTo-Json -Depth 32
[System.IO.File]::WriteAllText($profileFile, $json + [Environment]::NewLine, (New-Object System.Text.UTF8Encoding($false)))
Write-Host "profile updated: $profileFile"

if (-not $SkipPnpm) {
  Push-Location $ProfilePath
  try {
    $pnpm = Get-Command pnpm -ErrorAction SilentlyContinue
    if ($null -ne $pnpm) {
      & $pnpm.Source install --prefer-offline
    } else {
      $bundled = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\pnpm\bin\pnpm.mjs'
      $node = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\node\bin\node.exe'
      if ((Test-Path $bundled) -and (Test-Path $node)) {
        & $node $bundled install --prefer-offline
      } else {
        Write-Warning 'pnpm not found. Run "pnpm install" in the profile directory manually.'
      }
    }
  } finally {
    Pop-Location
  }
}

Write-Host ''
Write-Host 'Installed. Restart DSH, then open Plugins -> Installed and enable "哥伦比娅 · 月下白鸽".'
Write-Host 'To undo: run scripts\uninstall-local.ps1 (a profile backup also exists beside package.json).'
