Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
$Form = New-Object System.Windows.Forms.Form
$Form.Text = "A.I.G.I.S. HUD // ORACLE SYSTEMS"
$Form.Size = New-Object System.Drawing.Size(400, 250)
$Form.TopMost = $true
$Form.BackColor = [System.Drawing.Color]::Black
$Form.Opacity = 0.9
$Label = New-Object System.Windows.Forms.Label
$Label.Text = "SOVEREIGNCORE: ONLINE
STATUS: SENTIENT_08
HARVEST: ACTIVE"
$Label.ForeColor = [System.Drawing.Color]::Cyan
$Label.Font = New-Object System.Drawing.Font("Consolas", 12)
$Label.Location = New-Object System.Drawing.Point(20, 20)
$Form.Controls.Add($Label)
$Form.ShowDialog()
