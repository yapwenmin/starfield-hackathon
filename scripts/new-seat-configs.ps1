# Give every seat its own empty Claude Code config folder, so no seat loads your personal
# skills, plugins, settings (including a default model) or saved memory. The guide counts
# anything a seat loads from outside mandates/ as undeclared mandate content.
#
#   powershell -File scripts\new-seat-configs.ps1 [-Root C:\Users\<you>\band-seats] [-Fresh]
#
# Then in Band Desktop, for each seat, set the environment variable
#   CLAUDE_CONFIG_DIR = <Root>\<seat>
# and sign that seat in once (or give it ANTHROPIC_API_KEY in its environment).
# Use -Fresh before the submitted run: it deletes and recreates the folders, which empties
# any memory the seats saved during practice.
param(
    [string]$Root = (Join-Path $env:USERPROFILE "band-seats"),
    [string[]]$Seats = @("lead", "builder", "optimizer", "checker"),
    [switch]$Fresh
)

foreach ($seat in $Seats) {
    $dir = Join-Path $Root $seat
    if ($Fresh -and (Test-Path $dir)) {
        Remove-Item -Recurse -Force $dir -Confirm:$false
    }
    New-Item -ItemType Directory -Force $dir | Out-Null
    $settings = Join-Path $dir "settings.json"
    if (-not (Test-Path $settings)) {
        # Deliberately no "model" key: the seat's model is set in Band Desktop and declared
        # in its mandate. No skills, plugins, hooks or CLAUDE.md.
        Set-Content -Path $settings -Value "{}" -Encoding utf8
    }
    Write-Output "$seat -> CLAUDE_CONFIG_DIR=$dir"
}
Write-Output ""
Write-Output "Verify in each seat before a run: ask it to list any loaded skills, plugins,"
Write-Output "CLAUDE.md files and saved memory. The answer must be: none."
