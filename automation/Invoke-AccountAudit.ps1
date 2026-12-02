# Runs the shared AC-2 rules and displays the flagged or manual-review rows.
[CmdletBinding()]
param(
    [string]$InputPath,
    [string]$OutputPath,
    [string]$AsOf = '2026-03-01',
    [ValidateRange(1, 2147483647)]
    [int]$ThresholdDays = 30,
    [string]$PythonCommand = 'python'
)

$ErrorActionPreference = 'Stop'
$repoRoot = Split-Path -Parent $PSScriptRoot
if (-not $InputPath) {
    $InputPath = Join-Path $repoRoot 'data/accounts.synthetic.csv'
}
if (-not $OutputPath) {
    $OutputPath = Join-Path $repoRoot 'outputs/ac2-findings-powershell.csv'
}

$python = Get-Command -Name $PythonCommand -CommandType Application -ErrorAction Stop
$scriptPath = Join-Path $PSScriptRoot 'account_audit.py'
& $python.Source $scriptPath --input $InputPath --output $OutputPath --as-of $AsOf --threshold-days $ThresholdDays
if ($LASTEXITCODE -ne 0) {
    throw "The synthetic account review failed with exit code $LASTEXITCODE."
}

Import-Csv -LiteralPath $OutputPath |
    Where-Object { $_.status -in 'FLAG', 'REVIEW' } |
    Format-Table account_id, status, reason, inactive_days -AutoSize
