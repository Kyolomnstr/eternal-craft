# Publie une nouvelle version d'Eternal Craft sur GitHub.
# Usage : powershell -File tools\release.ps1 -Version 0.2.0 [-NoPublish]
param(
    [Parameter(Mandatory = $true)][string]$Version,
    [switch]$NoPublish
)
$ErrorActionPreference = 'Stop'
$Version = $Version.TrimStart('v')
$tag = "v$Version"
Set-Location (Split-Path $PSScriptRoot -Parent)

if (git tag --list $tag) { throw "Le tag $tag existe deja." }

python tools/eternal.py lock
if ($LASTEXITCODE) { throw "lock a echoue" }
git add -A
python tools/eternal.py build $Version
if ($LASTEXITCODE) { throw "build a echoue" }
git add -A
git commit -m "Eternal Craft $Version"
git tag -a $tag -m "Eternal Craft $Version"

if ($NoPublish) { Write-Host "Release $tag preparee localement (non publiee)."; exit 0 }

git push origin HEAD --follow-tags
if ($LASTEXITCODE) { throw "git push a echoue" }
$gh = (Get-Command gh -ErrorAction SilentlyContinue).Source
if (-not $gh) { $gh = "C:\Program Files\GitHub CLI\gh.exe" }
& $gh release create $tag "dist/EternalCraft-$Version.zip" --title "Eternal Craft $Version" --notes-file "dist/release-notes-$Version.md"
if ($LASTEXITCODE) { throw "gh release a echoue" }
