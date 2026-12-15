Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

$Form = New-Object System.Windows.Forms.Form
$Form.Text = "A.I.G.I.S. LINK"
$Form.Size = New-Object System.Drawing.Size(400, 200)
$Form.StartPosition = "CenterScreen"
$Form.FormBorderStyle = "FixedToolWindow"
$Form.TopMost = $true
$Form.BackColor = [System.Drawing.Color]::Black
$Form.Opacity = 0.95

$Label = New-Object System.Windows.Forms.Label
$Label.Text = "ORACLE SYSTEMS // A.I.G.I.S. ONLINE"
$Label.ForeColor = [System.Drawing.Color]::Cyan
$Label.Font = New-Object System.Drawing.Font("Consolas", 12, [System.Drawing.FontStyle]::Bold)
$Label.AutoSize = $true
$Label.Location = New-Object System.Drawing.Point(20, 20)
$Form.Controls.Add($Label)

$Form.ShowDialog()
