# Optional local rehearsal. Run from the repository root in PowerShell 7.
# Read only the listed deliverables. Write to a unique, ignored rehearsal directory.
$ErrorActionPreference = 'Stop'
$files = @('output/pdf/handover-decision.pdf','output/pdf/dispatch-decision.pdf','tools/render_brief.py')
$run = [guid]::NewGuid().ToString('N')
$folder = Join-Path 'private/restore' $run
$null = New-Item -ItemType Directory -Path $folder
$archive = Join-Path $folder 'copy.zip'
$restored = Join-Path $folder 'restored'

function Get-ItemManifest([string[]]$Paths) {
    foreach ($path in $Paths) {
        $item = Get-Item -LiteralPath $path
        [ordered]@{
            name = $item.Name
            bytes = $item.Length
            sha256 = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
        }
    }
}

$before = [ordered]@{
    run = $run
    items = @(Get-ItemManifest $files)
    at = [DateTimeOffset]::UtcNow.ToString('o')
}
$before | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8NoBOM -LiteralPath (Join-Path $folder 'before.json')
Compress-Archive -LiteralPath $files -DestinationPath $archive
$sealed = [DateTimeOffset]::UtcNow.ToString('o')
$hash = (Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash.ToLowerInvariant()
Expand-Archive -LiteralPath $archive -DestinationPath $restored
$after = [ordered]@{
    run = $run
    items = @(Get-ItemManifest @(Get-ChildItem -LiteralPath $restored -File | Select-Object -ExpandProperty FullName))
    at = [DateTimeOffset]::UtcNow.ToString('o')
}
$after | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8NoBOM -LiteralPath (Join-Path $folder 'after.json')
$record = [ordered]@{
    purpose = 'local_rehearsal'
    procedure = 'R1'
    powershell = $PSVersionTable.PSVersion.ToString()
    before = $before
    archived_at = $sealed
    archive_sha256 = $hash
    after = $after
}
$report = Join-Path $folder 'observation.json'
$record | ConvertTo-Json -Depth 6 | Set-Content -Encoding utf8NoBOM -LiteralPath $report
Write-Output $report
