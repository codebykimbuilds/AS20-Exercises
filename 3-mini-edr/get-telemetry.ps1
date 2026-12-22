# Windows Defender Telemetry
# Author: Kim Källström
# Applied Script - CS26

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "       WINDOWS DEFENDER TELEMETRY" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# Retrieve the four most recent detection and action events

$events = Get-WinEvent -FilterHashtable @{
    LogName = 'Microsoft-Windows-Windows Defender/Operational'
    Id = 1116, 1117
} -MaxEvents 4 -ErrorAction SilentlyContinue

# Display results

if ($events) {
    $events | Format-List TimeCreated, Id, Message
}
else {
    Write-Host "No matching events found or log could not be read." -ForegroundColor Yellow
}