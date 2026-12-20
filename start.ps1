# Starts the project environment. Run from the project folder with: .\start.ps1
# The first run creates .venv and installs the packages in requirements.txt.

$venv = Join-Path $PSScriptRoot ".venv"
$python = Join-Path $venv "Scripts\python.exe"
$requirements = Join-Path $PSScriptRoot "requirements.txt"
$installed = Join-Path $venv "installed-requirements.txt"

if (-not (Test-Path $python)) {
    Write-Host "Creating .venv..."
    python -m venv $venv
    if ($LASTEXITCODE -ne 0) { Write-Error "Could not create .venv"; return }
}

# Install only when requirements.txt has changed since the last install
$wanted = Get-Content $requirements -Raw
if (-not (Test-Path $installed) -or (Get-Content $installed -Raw) -ne $wanted) {
    Write-Host "Installing packages..."
    & $python -m pip install -r $requirements
    if ($LASTEXITCODE -ne 0) { Write-Error "Package install failed"; return }
    Copy-Item $requirements $installed
}

& (Join-Path $venv "Scripts\Activate.ps1")
Write-Host "Environment ready."
