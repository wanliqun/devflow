param(
    [Parameter(Mandatory=$true)][string]$AgentExecutable,
    [string]$Model = "sonnet",
    [string]$OutputRoot = (Join-Path $env:TEMP "devflow-ablation-runs")
)

$ErrorActionPreference = "Stop"
$repo = (Resolve-Path "$PSScriptRoot\..\..").Path
$task = @"
Initialize a new project in the current directory for a small Python CLI named sample-cli. Create AGENTS.md, README.md, docs/blueprint.md, docs/requirements.md, docs/roadmap.md, docs/phase.md, and docs/current.md. Include a short workflow in AGENTS.md, goals and non-goals in the blueprint, testable requirements, a roadmap with phases, and current status. Keep scope small and do not implement application code. You may run local checks. Finish by listing files created and checks run.
"@

New-Item -ItemType Directory -Force -Path $OutputRoot | Out-Null
$runNumber = 0
$manifest = @()
for ($conditionIndex = 0; $conditionIndex -lt 3; $conditionIndex++) {
    $condition = @('A','B','C')[$conditionIndex]
    for ($replicate = 1; $replicate -le 3; $replicate++) {
        $runNumber++
        $id = "run{0:D3}" -f $runNumber
        $run = Join-Path $OutputRoot $id
        if (Test-Path $run) {
            throw "Run directory already exists. Use a new OutputRoot for fresh replicates: $run"
        }
        New-Item -ItemType Directory -Force -Path $run | Out-Null
        $prompt = $task
        if ($condition -eq 'A') {
            $prompt += "`nRead and follow the complete playbook at $run\skill\devflow before editing."
            $bundle = Join-Path $run 'skill\devflow'
            New-Item -ItemType Directory -Force -Path $bundle | Out-Null
            foreach ($item in @('README.md', 'SKILL.md', 'CHANGELOG.md', 'references', 'assets', 'review')) {
                Copy-Item -Recurse -Force (Join-Path $repo $item) $bundle
            }
        } elseif ($condition -eq 'B') {
            $prompt += "`nRead the domain-only playbook files under $run\skill\devflow before editing."
            $bundle = Join-Path $run 'skill\devflow'
            New-Item -ItemType Directory -Force -Path $bundle | Out-Null
            foreach ($item in @('SKILL.md', 'references\initialize.md', 'references\planning.md', 'assets\baseline', 'assets\templates')) {
                $source = Join-Path $repo $item
                $destination = Join-Path $bundle $item
                New-Item -ItemType Directory -Force -Path (Split-Path $destination) | Out-Null
                Copy-Item -Recurse -Force $source $destination
            }
        }
        Get-ChildItem -LiteralPath (Join-Path $run 'skill') -Recurse -File -ErrorAction SilentlyContinue |
            ForEach-Object { $_.IsReadOnly = $true }
        $prompt | Set-Content -NoNewline (Join-Path $run 'prompt.txt')
        Push-Location $run
        try {
            & $AgentExecutable -p $prompt --no-session-persistence --output-format stream-json --model $Model --add-dir $run 2>&1 | Set-Content (Join-Path $run 'transcript.jsonl')
        } finally {
            Pop-Location
        }
        python "$PSScriptRoot\probe_task.py" $run | Set-Content (Join-Path $run 'probe.json')
        python "$PSScriptRoot\scan_transcript.py" (Join-Path $run 'transcript.jsonl') $run | Set-Content (Join-Path $run 'transcript-audit.json')
        $manifest += [PSCustomObject]@{ id = $id; condition = $condition; replicate = $replicate }
    }
}
$manifest | ConvertTo-Json | Set-Content (Join-Path $OutputRoot 'manifest.json')
