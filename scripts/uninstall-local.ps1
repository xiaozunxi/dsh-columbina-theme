# Remove the Columbina theme from the DSH desktop profile (does not delete this folder).
[CmdletBinding()]
param(
  [string]$ProfilePath = (Join-Path $env:USERPROFILE '.dsh\profiles\desktop'),
  [switch]$SkipPnpm
)

$ErrorActionPreference = 'Stop'
$packageName = '@local/dsh-columbina-theme'
$profileFile = Join-Path $ProfilePath 'package.json'
if (-not (Test-Path $profileFile)) { throw "profile package.json not found: $profileFile" }

$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
Copy-Item $profileFile "$profileFile.bak-$stamp"
$profile = Get-Content $profileFile -Raw | ConvertFrom-Json

if ($null -ne $profile.dependencies) {
  $profile.dependencies.PSObject.Properties.Remove($packageName)
}
if ($null -ne $profile.dsh.profile.bundles) {
  $profile.dsh.profile.bundles = @($profile.dsh.profile.bundles | Where-Object { $_ -ne $packageName })
}

$json = $profile | ConvertTo-Json -Depth 32
[System.IO.File]::WriteAllText($profileFile, $json + [Environment]::NewLine, (New-Object System.Text.UTF8Encoding($false)))
Write-Host "removed $packageName from $profileFile"

if (-not $SkipPnpm) {
  Push-Location $ProfilePath
  try {
    $pnpm = Get-Command pnpm -ErrorAction SilentlyContinue
    if ($null -ne $pnpm) {
      & $pnpm.Source install --prefer-offline
    } else {
      $bundled = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\pnpm\bin\pnpm.mjs'
      $node = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\node\bin\node.exe'
      if ((Test-Path $bundled) -and (Test-Path $node)) { & $node $bundled install --prefer-offline }
    }
  } finally {
    Pop-Location
  }
}
Write-Host 'Restart DSH to finish. The plugin folder itself was left untouched.'
