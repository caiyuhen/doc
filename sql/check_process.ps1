$processes = Get-Process | Where-Object { $_.Path -like "*translate_concepts.py" -or $_.CommandLine -like "*translate_concepts.py*" }
if ($processes) {
    $processes | Select-Object Id, ProcessName, StartTime, CPU | Format-Table -AutoSize
} else {
    Write-Host "No translate_concepts.py process found" -ForegroundColor Yellow
}