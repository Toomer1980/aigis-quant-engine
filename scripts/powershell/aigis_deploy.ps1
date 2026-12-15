$UI_Path = "C:\Users\toome\Desktop\SovereignCore\aigis_overlay.ps1"

$UI_Code = @"
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

`$Form = New-Object System.Windows.Forms.Form
`$Form.Text = "A.I.G.I.S. LINK"
`$Form.Size = New-Object System.Drawing.Size(320, 140)
`$Form.StartPosition = "Manual"
`$Form.Location = New-Object System.Drawing.Point([System.Windows.Forms.Screen]::PrimaryScreen.WorkingArea.Width - 340, 20)
`$Form.FormBorderStyle = "None"
`$Form.TopMost = `$true
`$Form.BackColor = [System.Drawing.Color]::FromArgb(12, 12, 12)
`$Form.Opacity = 0.85

`$TitleLabel = New-Object System.Windows.Forms.Label
`$TitleLabel.Text = "ORACLE SYSTEMS // A.I.G.I.S."
`$TitleLabel.ForeColor = [System.Drawing.Color]::FromArgb(0, 255, 255)
`$TitleLabel.Font = New-Object System.Drawing.Font("Consolas", 10, [System.Drawing.FontStyle]::Bold)
`$TitleLabel.AutoSize = `$true
`$TitleLabel.Location = New-Object System.Drawing.Point(15, 15)
`$Form.Controls.Add(`$TitleLabel)

`$FeeLabel = New-Object System.Windows.Forms.Label
`$FeeLabel.Text = "PHI TARGET FLOOR : SCANNING..."
`$FeeLabel.ForeColor = [System.Drawing.Color]::White
`$FeeLabel.Font = New-Object System.Drawing.Font("Consolas", 9)
`$FeeLabel.AutoSize = `$true
`$FeeLabel.Location = New-Object System.Drawing.Point(15, 45)
`$Form.Controls.Add(`$FeeLabel)

`$PayloadLabel = New-Object System.Windows.Forms.Label
`$PayloadLabel.Text = "LAST PAYLOAD : NULL"
`$PayloadLabel.ForeColor = [System.Drawing.Color]::FromArgb(255, 0, 255)
`$PayloadLabel.Font = New-Object System.Drawing.Font("Consolas", 9)
`$PayloadLabel.AutoSize = `$true
`$PayloadLabel.Location = New-Object System.Drawing.Point(15, 75)
`$Form.Controls.Add(`$PayloadLabel)

`$Timer = New-Object System.Windows.Forms.Timer
`$Timer.Interval = 2000
`$Timer.Add_Tick({
    # Silently read the latest fee stream
    `$LogFile = 'C:\Users\toome\Desktop\SovereignCore\Logs\mempool_stream.log'
    if (Test-Path `$LogFile) {
        `$Latest = Get-Content `$LogFile -Tail 1 -ErrorAction SilentlyContinue
        if (`$Latest -match 'Fastest: (\d+)') {
            `$FeeLabel.Text = "MEMPOOL STREAM   : `$(`$Matches[1]) sat/vB"
        }
    }
    
    # Silently read the latest payload generation
    `$StateFile = 'C:\Users\toome\Desktop\SovereignCore\Logs\.last_voice_alert'
    if (Test-Path `$StateFile) {
        `$LatestPayload = Get-Content `$StateFile -ErrorAction SilentlyContinue
        `$PayloadLabel.Text = "LAST PAYLOAD     : `$LatestPayload"
    }
})

`$Timer.Start()
[System.Windows.Forms.Application]::Run(`$Form)
"@

Set-Content -Path $UI_Path -Value $UI_Code
Write-Host "[*] A.I.G.I.S. UI Compiled." -ForegroundColor Cyan

# Launch the UI in a hidden, detached process so the Orchestrator keeps looping
Start-Process powershell -ArgumentList "-WindowStyle Hidden -ExecutionPolicy Bypass -File `"$UI_Path`""
Write-Host "[+] A.I.G.I.S. Tactical Link Deployed. Check the top right of your primary monitor." -ForegroundColor Cyan
