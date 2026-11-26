<#
  Swap the dsh-tui "whale girl" (jing yu niang) splash portraits for the
  whale-girl pixel sticker set from dshtui.com.

  It replaces the two assets inside the @deepseek-harness-tui/dsh-tui package:
      assets/whale-girl/whale-girl.png         idle  (hands-together pose)
      assets/whale-girl/whale-girl-happy.png   happy (task-done frame: closed
                                               eyes, confetti, green check)
  No code is patched: maidPortrait.js loads exactly these two paths.

  ASCII-only on purpose, so it parses under Windows PowerShell 5.1 whatever
  the console code page is.

  Usage (from this folder):
      powershell -ExecutionPolicy Bypass -File .\apply-whale-girl.ps1
      powershell -ExecutionPolicy Bypass -File .\apply-whale-girl.ps1 -EnableSetting
      powershell -ExecutionPolicy Bypass -File .\apply-whale-girl.ps1 -Restore

  Reinstalling or upgrading dsh-tui overwrites the assets: re-run this script.
#>
[CmdletBinding()]
param(
  [switch]$EnableSetting,
  [switch]$Restore
)

$ErrorActionPreference = 'Stop'
$here    = Split-Path -Parent $MyInvocation.MyCommand.Path
$theme   = Join-Path $here 'theme'
$backup  = Join-Path $here 'backup'
$profile = Join-Path $env:USERPROFILE '.dsh\profiles\dsh-tui'
$patch   = Join-Path $profile 'cordis.patch.yml'
$files   = @('whale-girl.png', 'whale-girl-happy.png')

# --- locate the installed dsh-tui asset folder ------------------------------
$root = Join-Path $profile 'node_modules'
$assets = Get-ChildItem -Path $root -Recurse -Directory -Filter 'whale-girl' -ErrorAction SilentlyContinue |
          Where-Object { $_.FullName -like '*@deepseek-harness-tui*dsh-tui*assets*' } |
          Select-Object -First 1
if (-not $assets) { throw "assets/whale-girl not found under $root - is dsh-tui installed for this profile?" }
Write-Host "asset dir: $($assets.FullName)" -ForegroundColor Cyan

# --- restore ---------------------------------------------------------------
if ($Restore) {
  foreach ($f in $files) {
    $b = Join-Path $backup $f
    if (Test-Path $b) {
      Copy-Item $b (Join-Path $assets.FullName $f) -Force
      Write-Host "restored $f"
    } else {
      Write-Warning "no backup for $f - skipped"
    }
  }
  return
}

# --- back up + replace -----------------------------------------------------
New-Item -ItemType Directory -Force -Path $backup | Out-Null
foreach ($f in $files) {
  $src = Join-Path $theme $f
  if (-not (Test-Path $src)) { throw "missing asset: $src" }
  $dst = Join-Path $assets.FullName $f
  if (Test-Path $dst) { Copy-Item $dst (Join-Path $backup $f) -Force }
  Copy-Item $src $dst -Force
  Write-Host ("replaced {0,-22} {1,6} B" -f $f, (Get-Item $dst).Length) -ForegroundColor Green
}

# --- optionally turn the whaleGirl setting on ------------------------------
if ($EnableSetting) {
  if (-not (Test-Path $patch)) { throw "profile config not found: $patch" }
  $text = Get-Content $patch -Raw
  # An empty flow array ("[]") is a complete document: entries may not follow it.
  # Drop it first so the file is a plain block sequence of patch entries.
  $body = [regex]::Replace($text, '(?m)^\s*\[\]\s*$', '').TrimEnd()
  if ($body -match '(?m)^\s*whaleGirl\s*:') {
    $body = [regex]::Replace($body, '(?m)^(\s*)whaleGirl\s*:.*$', '$1whaleGirl: true')
  }
  elseif ($body -match '(?m)^- id:\s*dsh-tui\s*$') {
    $body = [regex]::Replace($body, '(?m)^(- id:\s*dsh-tui\s*\r?\n(?:.*\r?\n)*?\s*config:\s*\r?\n)', "`$1    whaleGirl: true`r`n", 1)
  }
  else {
    $body = $body + "`r`n- id: dsh-tui`r`n  config:`r`n    whaleGirl: true"
  }
  $text = $body.TrimStart("`r", "`n") + "`r`n"
  # -Encoding utf8 on Windows PowerShell 5.1 writes a BOM; the loader parses the
  # profile YAML fine either way, but every existing profile file is BOM-less.
  [System.IO.File]::WriteAllText($patch, $text, (New-Object System.Text.UTF8Encoding($false)))
  Write-Host "wrote whaleGirl: true to $patch - restart dsh-tui (/restart) to see it" -ForegroundColor Green
}

Write-Host ""
Write-Host "done. The real raster needs a Kitty/Sixel graphics terminal; otherwise the header falls back to the character-art maid." -ForegroundColor Yellow
