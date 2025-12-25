param (
    [string]$model,
    [string]$delta,
    [string]$scale
)

try {
    $p = Start-Process -FilePath 'scale-axis.bat' -ArgumentList $model, $delta, $scale -NoNewWindow -PassThru
    if ($p.WaitForExit(300000)) {
        Write-Host "Finished successfully."
        $src = Join-Path -Path (Get-Location) -ChildPath "$model-$delta"
        $dstDir = Join-Path -Path (Get-Location) -ChildPath "output\$model"
        $dst = Join-Path -Path $dstDir -ChildPath "$model-$delta"
        if (Test-Path $src) {
            Move-Item -Force -Path $src -Destination $dst
        } else {
            Add-Content -Path "crash.txt" -Value "MissingOutput: $model $delta"
        }
    } else {
        $p.Kill()
        Add-Content -Path "crash.txt" -Value "Timeout: $model $delta"
    }
} catch {
    Add-Content -Path "crash.txt" -Value "Error: $model $delta"
}
