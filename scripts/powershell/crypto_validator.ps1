function Test-SovereignPacketIntegrity {
    [CmdletBinding()]
    param(
        [string]$PayloadPath = "C:\Users\toome\Desktop\SovereignCore\db_sync.ps1",
        [string]$SecretSalt = "SovereignCore_SecureMatrixSalt_2026"
    )

    $Timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"

    try {
        if (-not (Test-Path $PayloadPath)) {
            Write-Error "Target payload matrix path not found for verification."
            return
        }

        # Convert local system salt and target payload to byte sequences
        $Encoding = [System.Text.Encoding]::UTF8
        $SecretBytes = $Encoding.GetBytes($SecretSalt)
        $FileBytes = [System.IO.File]::ReadAllBytes($PayloadPath)

        # Initialize localized HMAC-SHA256 crypto provider
        $HmacProvider = New-Object System.Security.Cryptography.HMACSHA256
        $HmacProvider.Key = $SecretBytes
        
        # Compute cryptographically secure hash mapping
        $HashBytes = $HmacProvider.ComputeHash($FileBytes)
        
        # Flatten byte array into high-density string payload
        $Signature = [System.BitConverter]::ToString($HashBytes).Replace("-", "").ToLower()
        
        # Finalize structural metadata output block
        Write-Host "====================================================" -ForegroundColor Magenta
        Write-Host "       SOVEREIGNCORE CRYPTOGRAPHIC VALIDATOR       " -ForegroundColor Magenta
        Write-Host "====================================================" -ForegroundColor Magenta
        Write-Host "[$Timestamp] Target: $(Split-Path $PayloadPath -Leaf)" -ForegroundColor Gray
        Write-Host "[+] HMAC-SHA256 Signature Generated Successfully:" -ForegroundColor Green
        Write-Host "    $Signature" -ForegroundColor Yellow
        Write-Host "====================================================" -ForegroundColor Magenta

        # Cleanly dispose of managed crypto dependencies
        $HmacProvider.Dispose()
    } catch {
        Write-Warning "Cryptographic validation pipeline faulted: $_"
    }
}

Set-Alias -Name scrypto -Value Test-SovereignPacketIntegrity
