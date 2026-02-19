# Add git alias to current PowerShell session
Set-Alias git "C:\Program Files\Git\bin\git.exe"

# Add to PowerShell profile for future sessions
$profilePath = $PROFILE
if (!(Test-Path $profilePath)) {
    New-Item -Type File -Force $profilePath | Out-Null
}
Add-Content $profilePath "`nSet-Alias git 'C:\Program Files\Git\bin\git.exe'"

Write-Host "Git alias added to current session and PowerShell profile!"
Write-Host "Run: git status"
