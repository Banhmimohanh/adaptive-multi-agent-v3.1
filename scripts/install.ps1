# Uses Python; does not change execution policy or OpenCode configuration.
$ErrorActionPreference = 'Stop'
$pythonCommand = Get-Command python3,python -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $pythonCommand) { throw 'Python 3.12+ is required. Install it from python.org.' }
& $pythonCommand.Source (Join-Path $PSScriptRoot 'install_skill.py') @args
exit $LASTEXITCODE
