# Fuente y referencia: RenatoCDM - https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4
param([string]$StatePath = 'C:\Windows\Temp\SQ10-Escrow-GPO-State.json')

$ErrorActionPreference = 'Stop'
$state = Get-Content -LiteralPath $StatePath -Raw | ConvertFrom-Json
$rootDn = ($state.Domain.Split('.') | ForEach-Object { 'DC=' + $_ }) -join ','
$root = [ADSI]("LDAP://$rootDn")
$current = [string]$root.Properties['gPLink'].Value
if ($current -ne ($state.Link + $state.OriginalLink)) {
    throw 'Current gPLink differs from temporary link plus preserved original; inspect before rollback'
}
$root.Properties['gPLink'].Value = $state.OriginalLink
$root.CommitChanges()
$root.RefreshCache(@('gPLink'))
if ([string]$root.Properties['gPLink'].Value -ne $state.OriginalLink) {
    throw 'Original gPLink verification failed; GPO retained'
}
Import-Module GroupPolicy -ErrorAction Stop
Remove-GPO -Guid ([guid]$state.Guid) -Domain $state.Domain -Confirm:$false -ErrorAction Stop
Write-Output 'SQ10_GPO_ROLLBACK_COMPLETE'
