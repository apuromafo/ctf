$ErrorActionPreference = 'SilentlyContinue'
$out = 'C:\Users\testuser\Desktop\sq4_root_result.txt'
"IDENTITY=$(whoami)" | Set-Content -LiteralPath $out
"PROCESS_ID=$PID" | Add-Content -LiteralPath $out
$paths = @(
    'C:\Users\Administrator\Desktop\root.txt',
    'C:\Users\Administrator\Desktop\flag.txt',
    'C:\Users\Administrator\root.txt',
    'C:\Users\Public\Desktop\root.txt'
)
$directories = @(
    'C:\Users\Administrator\Desktop',
    'C:\Users\Administrator\Documents',
    'C:\Users\Administrator\Downloads',
    'C:\ProgramData\Timberline Systems\Device Health\config'
)
foreach ($directory in $directories) {
    if (Test-Path -LiteralPath $directory) {
        $paths += Get-ChildItem -LiteralPath $directory -Recurse -Force -File |
            Where-Object { $_.Length -lt 1048576 -and $_.Extension -in '.txt','.conf','.ini','.log','.md','.json','.xml' } |
            ForEach-Object FullName
    }
}
$paths = $paths | Select-Object -Unique
foreach ($path in $paths) {
    if (Test-Path -LiteralPath $path) {
        "FILE=$path" | Add-Content -LiteralPath $out
        $matches = Select-String -LiteralPath $path -Pattern 'THM\{[^}]{1,160}\}' -AllMatches
        foreach ($match in $matches) {
            foreach ($value in $match.Matches) {
                "FLAG=$($value.Value)" | Add-Content -LiteralPath $out
            }
        }
    }
}
"DONE" | Add-Content -LiteralPath $out
