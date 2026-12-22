# One-time setup: clone this repo to C:\Users\<you>\roboracer so Claude Code can work in it.
# Run in PowerShell:  powershell -ExecutionPolicy Bypass -File setup-windows.ps1
$ErrorActionPreference = "Stop"
$target = Join-Path $HOME "roboracer"
$repo   = "https://github.com/DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA.git"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "Git is missing. Installing Git for Windows (includes Git LFS)..."
    winget install --id Git.Git -e --source winget --accept-package-agreements --accept-source-agreements
    $env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")
}
git lfs install
if (Test-Path (Join-Path $target ".git")) {
    Write-Host "Repo already at $target, pulling latest..."
    git -C $target pull
} else {
    # A browser window may open once to sign in to GitHub (private repo).
    git clone $repo $target
}
Write-Host ""
Write-Host "Done. Open a terminal and run:"
Write-Host "  cd $target"
Write-Host "  claude"
