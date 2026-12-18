<#
.SYNOPSIS
PowerShell runner for standalone skill repository prj-meeting-audit-calendar-reset.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/prj-meeting-audit-calendar-reset'
)

$ErrorActionPreference = 'Stop'
$SkillId = '441'
$SkillSlug = 'prj-meeting-audit-calendar-reset'
$RepoUrl = 'https://github.com/vbc-official/prj-meeting-audit-calendar-reset.git'

$RequiredInputs = @(
    @{ Field = 'Calendar Inventory'; Detail = 'List of recurring team/cross-functional meetings (frequency, duration, attendee count).' },
    @{ Field = 'Role Focus Targets'; Detail = 'Target weekly deep-work hours per role (e.g., >= 20h for ICs, >= 10h for managers).' },
    @{ Field = 'Team Timezones'; Detail = 'Core overlap hours vs. async windows.' },
    @{ Field = 'Sponsor Mandate'; Detail = 'Leadership backing for canceling or restructuring cross-team syncs.' }
)
$Checklist = @(
    'Recurring Meeting Audit Sheet with Person-Hours and Kill/Async/Shrink/Keep dispositions.',
    'Updated Team Calendar Charter (focus blocks, 25/50-min defaults, agenda-or-cancel rule).',
    'Async status replacement template for retired syncs.',
    'Before/After reclaimed focus-hours summary.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Auditing Recurring Meetings to Reclaim Deep Focus Hours'
            Category = 'Operations, Projects & Leadership'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
