# Builds the CTAN upload on Windows. Does not upload anything.
# Usage: pwsh tools/build_ctan.ps1   (needs Python 3 and MiKTeX or TeX Live)
$ErrorActionPreference = 'Stop'

foreach ($tool in 'python', 'tex', 'pdftex', 'pdflatex', 'lualatex') {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
        throw "'$tool' was not found in PATH. Install Python 3 and MiKTeX (or TeX Live) first."
    }
}

python (Join-Path $PSScriptRoot 'build_ctan.py')
if ($LASTEXITCODE -ne 0) { throw "CTAN build failed; see the messages above." }

python (Join-Path $PSScriptRoot 'test_ctan.py')
if ($LASTEXITCODE -ne 0) { throw "The package was built, but the installation test failed; see above." }

$zip = Join-Path (Split-Path $PSScriptRoot -Parent) '.build\ctan\modeltex.zip'
Write-Host "CTAN package ready: $zip"
