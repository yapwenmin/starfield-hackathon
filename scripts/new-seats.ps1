# Create the band's four seats in Band Desktop from the command line, exactly as our
# factory runs them. Needs Band Desktop running (`band preflight` green), Claude Code on
# PATH, and an Anthropic API key in <home>\band-seats\anthropic-api-key.txt.
#
#   powershell -File scripts\new-seats.ps1 -Workdir C:\Users\<you>\band-work\result
#
# Each seat:
# - runs Claude Code in Band's bare mode: no personal settings, skills, plugins, CLAUDE.md
#   or saved memory, so its mandate is its only standing instruction;
# - authenticates with the API key through scripts\seat-claude.cmd, which sets the key for
#   the seat process only;
# - has its mandate live-linked from mandates\<seat>.md, the model and effort that mandate
#   declares, its own git author, and its own Band scope.
# Seats that already exist are reported and left as they are.
param(
    [Parameter(Mandatory = $true)][string]$Workdir,
    [string]$Kit = (Split-Path -Parent $PSScriptRoot)
)

$launcher = Join-Path $Kit "scripts\seat-claude.cmd"
foreach ($handle in "lead", "builder", "optimizer", "checker") {
    $mandate = Join-Path $Kit "mandates\$handle.md"
    $text = Get-Content $mandate -Raw
    $model = [regex]::Match($text, '(?m)^Model:\s*(\S+)').Groups[1].Value
    $effort = [regex]::Match($text, '(?m)^Effort:\s*(\S+)').Groups[1].Value
    $name = (Get-Culture).TextInfo.ToTitleCase($handle)
    if (-not $model) { throw "$mandate has no Model: line" }

    $out = band agent create --json --session "seat-$handle" --name $name --handle $handle `
        --description "$name seat of our dark-factory band" --cwd $Workdir `
        --transport claude-code-cli --spawn-command $launcher `
        --runtime-model $model --runtime-effort $effort --claude-context-mode bare `
        --instructions-file $mandate `
        --git-author-name "$name (band seat)" --git-author-email "$handle@seats.invalid" 2>&1 | Out-String
    if ($LASTEXITCODE -eq 0) { "$name created: $model, effort $effort" }
    else { "$name not created: " + ($out.Trim() -split "`n" | Select-Object -Last 1) }
}
band list
