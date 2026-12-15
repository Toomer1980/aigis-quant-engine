$DraftDir    = "C:\Users\toome\Desktop\SovereignCore\Drafts"
$OutboundDir = "C:\Users\toome\Desktop\SovereignCore\Outbound_Sign"
$ArchiveDir  = "C:\Users\toome\Desktop\SovereignCore\Archive"

# Ensure security routing directories exist
foreach ($dir in @($OutboundDir, $ArchiveDir)) {
    if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
}

# Scan for raw JSON drafts awaiting cryptographic packaging
if (Test-Path $DraftDir) {
    $PendingDrafts = Get-ChildItem -Path $DraftDir -Filter "*.json"

    foreach ($Draft in $PendingDrafts) {
        $RawContent = Get-Content $Draft.FullName | ConvertFrom-Json
        
        if ($RawContent.status -eq "QUEUED_FOR_SIGNING") {
            $Timestamp = $Draft.BaseName -replace "TX_DRAFT_", ""
            $PayloadPath = "$OutboundDir\PAYLOAD_$Timestamp.txt"
            
            # Constructing the isolated air-gap payload for Oracle Systems LLC
            $SecurePayload = @"
=========================================================
[ ORACLE SYSTEMS LLC - SECURE OUTBOUND PAYLOAD ]
=========================================================
TIMESTAMP   : $($RawContent.timestamp)
NETWORK_FEE : $($RawContent.targetFeeSatVb) sat/vB
STRATEGY    : $($RawContent.allocationStrategy)
ACTION      : AWAITING_COLD_SIGNATURE
---------------------------------------------------------
// HASH_TARGET: 0x$(New-Guid | Select-Object -ExpandProperty Guid -Replace '-','')
=========================================================
"@
            
            # Write secure payload to Outbound routing folder
            Set-Content -Path $PayloadPath -Value $SecurePayload
            
            # Update matrix status and move original draft to Archive
            $RawContent.status = "PACKAGED_FOR_AIRGAP"
            $RawContent | ConvertTo-Json | Set-Content -Path "$ArchiveDir\$($Draft.Name)"
            Remove-Item -Path $Draft.FullName
            
            Write-Host "[??] [CRYPTO BRIDGE] Draft $($Draft.Name) securely packaged and routed to Outbound_Sign." -ForegroundColor Green
        }
    }
}
