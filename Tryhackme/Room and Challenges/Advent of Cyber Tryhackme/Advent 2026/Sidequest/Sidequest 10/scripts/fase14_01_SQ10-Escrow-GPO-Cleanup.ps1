# Fuente y referencia: RenatoCDM - https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4
param([string]$StatePath = 'C:\Windows\Temp\SQ10-Escrow-GPO-State.json')

$ErrorActionPreference = 'Stop'
$state = Get-Content -LiteralPath $StatePath -Raw | ConvertFrom-Json
Import-Module GroupPolicy -ErrorAction Stop
$gpo = Get-GPO -Guid ([guid]$state.Guid) -Domain $state.Domain -ErrorAction Stop
$auth = Get-GPPermission -Guid $gpo.Id -Domain $state.Domain -TargetName 'Authenticated Users' -TargetType Group
$sql = Get-GPPermission -Guid $gpo.Id -Domain $state.Domain -TargetName 'SUMMIT-SQL' -TargetType Computer
if ($auth.Permission -ne 'GpoRead' -or $sql.Permission -ne 'GpoApply') {
    throw 'Scoped GPO permissions changed; inspect before cleanup'
}

$policyPath = Join-Path $env:windir ('SYSVOL\domain\Policies\' + $state.Guid)
$xmlPath = Join-Path $policyPath 'Machine\Preferences\ScheduledTasks\ScheduledTasks.xml'
$gptPath = Join-Path $policyPath 'GPT.ini'
[xml]$doc = [IO.File]::ReadAllText($xmlPath)
$item = $doc.ScheduledTasks.TaskV2
if ($item.name -ne $state.TaskName -or $item.Properties.Task.Triggers.RegistrationTrigger.Enabled -ne 'true') {
    throw 'Original scoped TaskV2 item differs from deployment state'
}

# The SQL service cannot remove the copied backup. Replace the scoped GPP item
# with a new one-time SYSTEM task, then refresh computer policy on SUMMIT-SQL.
$cleanupName = 'SQ10-Escrow-Cleanup-' + $gpo.Id.ToString('N').Substring(0, 8)
$item.SetAttribute('name', $cleanupName)
$item.SetAttribute('uid', ('{' + [guid]::NewGuid().ToString().ToUpperInvariant() + '}'))
$item.SetAttribute('changed', (Get-Date).ToString('yyyy-MM-dd HH:mm:ss'))
$item.Properties.SetAttribute('name', $cleanupName)
$script = @'
$targets=@(
  'C:\Windows\Temp\sq10_keyescrow_copy.bak',
  'C:\Windows\Temp\sq10_escrow_status.txt',
  'C:\Windows\Temp\SQ10-Escrow-OneTime.ps1'
)
foreach($target in $targets){
  if(Test-Path -LiteralPath $target){
    Remove-Item -LiteralPath $target -Force -ErrorAction Stop
  }
}
'@
$encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($script))
$item.Properties.Task.Actions.Exec.Arguments = '-NoProfile -NonInteractive -ExecutionPolicy Bypass -EncodedCommand ' + $encoded
$doc.Save($xmlPath)

$entry = [ADSI]("LDAP://$($state.GpoDn)")
$version = [int]$entry.Properties['versionNumber'].Value + 1
$gpt = [IO.File]::ReadAllText($gptPath)
if ($gpt -notmatch '(?m)^Version=\d+') { throw 'GPT.ini has no Version' }
$gpt = [regex]::Replace($gpt, '(?m)^Version=\d+', ('Version=' + $version))
[IO.File]::WriteAllText($gptPath, $gpt)
$entry.Properties['versionNumber'].Value = $version
$entry.CommitChanges()
Write-Output "SQ10_CLEANUP_TASK_READY version=$version"
