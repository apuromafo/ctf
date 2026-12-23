# Fuente y referencia: RenatoCDM - https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4
param(
    [string]$Domain = 'ransommit.summit',
    [string]$SqlComputer = 'SUMMIT-SQL',
    [string]$TaskScript = 'C:\Windows\Temp\SQ10-Escrow-OneTime.ps1',
    [string]$StatePath = 'C:\Windows\Temp\SQ10-Escrow-GPO-State.json'
)

$ErrorActionPreference = 'Stop'
Import-Module GroupPolicy -ErrorAction Stop

$domainDn = ($Domain.Split('.') | ForEach-Object { 'DC=' + $_ }) -join ','
$root = [ADSI]("LDAP://$domainDn")
$originalLink = [string]$root.Properties['gPLink'].Value
$name = 'SQ10-Escrow-' + (Get-Date -Format 'yyyyMMddHHmmss')
$gpo = New-GPO -Name $name -Domain $Domain -ErrorAction Stop
$guid = '{' + $gpo.Id.ToString().ToUpperInvariant() + '}'
$policyPath = Join-Path $env:windir ('SYSVOL\domain\Policies\' + $guid)
if (-not (Test-Path -LiteralPath $policyPath)) { throw "Missing SYSVOL policy path: $policyPath" }

# Grant application only to the intended lab computer.
Set-GPPermission -Guid $gpo.Id -Domain $Domain -TargetName 'Authenticated Users' -TargetType Group -PermissionLevel GpoRead -Replace | Out-Null
Set-GPPermission -Guid $gpo.Id -Domain $Domain -TargetName $SqlComputer -TargetType Computer -PermissionLevel GpoApply -Replace | Out-Null
$auth = Get-GPPermission -Guid $gpo.Id -Domain $Domain -TargetName 'Authenticated Users' -TargetType Group
$sql = Get-GPPermission -Guid $gpo.Id -Domain $Domain -TargetName $SqlComputer -TargetType Computer
if ($auth.Permission -ne 'GpoRead' -or $sql.Permission -ne 'GpoApply') { throw 'GPO security filter differs from intended scope' }

$taskName = 'SQ10-Escrow-' + $gpo.Id.ToString('N').Substring(0, 8)
$changed = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss')
$uid = '{' + [guid]::NewGuid().ToString().ToUpperInvariant() + '}'
$xml = @"
<?xml version="1.0" encoding="utf-8"?>
<ScheduledTasks clsid="{CC63F200-7309-4ba0-B154-A71CD118DBCC}">
  <TaskV2 clsid="{D8896631-B747-47a7-84A6-C155337F3BC8}" name="$taskName" image="0" changed="$changed" uid="$uid" userContext="0" removePolicy="0">
    <Properties action="C" name="$taskName" runAs="NT AUTHORITY\System" logonType="S4U">
      <Task version="1.2">
        <RegistrationInfo><Author>RANSOMMIT\Administrator</Author><Description>Temporary SQ10 lab custody inventory and copy</Description></RegistrationInfo>
        <Principals><Principal id="Author"><UserId>NT AUTHORITY\System</UserId><LogonType>S4U</LogonType><RunLevel>HighestAvailable</RunLevel></Principal></Principals>
        <Settings>
          <IdleSettings><Duration>PT5M</Duration><WaitTimeout>PT1H</WaitTimeout><StopOnIdleEnd>false</StopOnIdleEnd><RestartOnIdle>false</RestartOnIdle></IdleSettings>
          <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
          <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries><StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
          <AllowHardTerminate>true</AllowHardTerminate><StartWhenAvailable>true</StartWhenAvailable>
          <RunOnlyIfNetworkAvailable>false</RunOnlyIfNetworkAvailable><AllowStartOnDemand>true</AllowStartOnDemand>
          <Enabled>true</Enabled><Hidden>false</Hidden><RunOnlyIfIdle>false</RunOnlyIfIdle><WakeToRun>false</WakeToRun>
          <ExecutionTimeLimit>PT5M</ExecutionTimeLimit><Priority>7</Priority>
        </Settings>
        <Triggers><RegistrationTrigger><Enabled>true</Enabled></RegistrationTrigger></Triggers>
        <Actions Context="Author"><Exec><Command>powershell.exe</Command><Arguments>-NoProfile -NonInteractive -ExecutionPolicy Bypass -File $TaskScript</Arguments></Exec></Actions>
      </Task>
    </Properties>
  </TaskV2>
</ScheduledTasks>
"@
$doc = New-Object System.Xml.XmlDocument
$doc.LoadXml($xml)
$taskDir = Join-Path $policyPath 'Machine\Preferences\ScheduledTasks'
New-Item -ItemType Directory -Path $taskDir -Force | Out-Null
$xmlPath = Join-Path $taskDir 'ScheduledTasks.xml'
$doc.Save($xmlPath)

# The Scheduled Tasks client-side extension reads both AD and GPT versions.
$gpoDn = "CN=$guid,CN=Policies,CN=System,$domainDn"
$entry = [ADSI]("LDAP://$gpoDn")
$entry.Properties['gPCMachineExtensionNames'].Value = '[{00000000-0000-0000-0000-000000000000}{CAB54552-DEEA-4691-817E-ED4A4D1AFC72}][{AADCED64-746C-4633-A97C-D61349046527}{CAB54552-DEEA-4691-817E-ED4A4D1AFC72}]'
$entry.Properties['versionNumber'].Value = 1
$entry.CommitChanges()
$gptPath = Join-Path $policyPath 'GPT.ini'
$gpt = [IO.File]::ReadAllText($gptPath)
if ($gpt -notmatch '(?m)^Version=\d+') { throw 'GPT.ini has no Version' }
$gpt = [regex]::Replace($gpt, '(?m)^Version=\d+', 'Version=1')
[IO.File]::WriteAllText($gptPath, $gpt)

$link = "[LDAP://$gpoDn;0]"
if ($originalLink.Contains($guid)) { throw 'Temporary GPO already linked' }
$state = [ordered]@{
    Domain = $Domain
    Guid = $guid
    GpoDn = $gpoDn
    OriginalLink = $originalLink
    Link = $link
    TaskName = $taskName
}
$state | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath $StatePath -Encoding UTF8
$root.Properties['gPLink'].Value = $link + $originalLink
$root.CommitChanges()
$root.RefreshCache(@('gPLink'))
if ([string]$root.Properties['gPLink'].Value -ne ($link + $originalLink)) { throw 'GPO link verification failed' }
Write-Output "SQ10_GPO_READY $guid"
