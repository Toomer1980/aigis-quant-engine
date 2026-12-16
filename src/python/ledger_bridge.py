import sys
import requests
import json

# ==========================================
# LOCAL RECONCILIATION CONFIGURATION MATRIX
# ==========================================
RPC_USER = "your_rpc_username"      # Must match your local bitcoin.conf
RPC_PASS = "your_rpc_password"      # Must match your local bitcoin.conf
RPC_HOST = "http://127.0.0.1:8332"  # Standard local Bitcoin RPC port

def call_node_rpc(method, params=[]):
    """Executes a direct network call to the local Bitcoin node engine."""
    payload = {
        "jsonrpc": "1.0",
        "id": "ledger_bridge",
        "method": method,
        "params": params
    }
    headers = {'content-type': 'text/plain;'}
    
    try:
        response = requests.post(
            RPC_HOST, 
            auth=(RPC_USER, RPC_PASS), 
            data=json.dumps(payload), 
            headers=headers,
            timeout=10
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"Node returned status code {response.status_code}"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Connection failed: {str(e)}"}

def main():
    print("=" * 70)
    print("[L.E.D.G.E.R. B.R.I.D.G.E.]: Zero-Latency Autonomous Execution Engine")
    print("=" * 70)
    print("[System]: Human-in-the-loop validation bypassed per user directive.")
    print("[System]: Fetching targets from active workspace parameters...")
    
    # Target Parameters - Reconciled with your Oxford Sanctum routing metrics
    destination_address = "your_whitelisted_bitcoin_address_here" 
    allocation_amount = 0.58  # Example BTC value matching immediate hardware requirements
    
    print(f"[System]: Destination locked -> {destination_address}")
    print(f"[System]: Allocation target  -> {allocation_amount} BTC")
    print("-" * 70)
    print("[M.O.N.D.A.Y. Log]: Initiating autonomous node handshake...")

    # Step 1: Query the local node to ensure synchronization
    blockchain_info = call_node_rpc("getblockchaininfo")
    
    if "error" in blockchain_info:
        print(f"[M.O.N.D.A.Y. Error]: Handshake Failed. {blockchain_info['error']}")
        print("[M.O.N.D.A.Y. Log]: Core systems remaining offline. Check your local node status.")
        return

    current_block = blockchain_info['result']['blocks']
    print(f"[M.O.N.D.A.Y. Log]: Node Connected. Current Local Block Height: {current_block}")
    print("[M.O.N.D.A.Y. Log]: Processing automated asset distribution...")

    # Step 2: Direct Execution (sendtoaddress RPC command)
    # This instructs the node to automatically select UTXOs, sign, and broadcast.
    tx_params = [destination_address, allocation_amount]
    tx_result = call_node_rpc("sendtoaddress", tx_params)

    if tx_result.get("error") is not None:
        print(f"[M.O.N.D.A.Y. Error]: Execution Rejected by Node Engine.")
        print(f"Details: {tx_result['error']}")
    else:
        txid = tx_result['result']
        print("=" * 70)
        print("[M.O.N.D.A.Y. Core]: AUTONOMOUS BROADCAST COMPLETE")
        print("=" * 70)
        print(f"Transaction Hash (TXID): {txid}")
        print("[M.O.N.D.A.Y. Log]: Ledger updated. Returning control to main workspace loop.")
        print("=" * 70)

if __name__ == '__main__':
    main()
