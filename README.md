# A.I.G.I.S. Quantitative Arbitrage & Treasury Ledger (`aigis-quant-engine`)

[![CI Verification](https://github.com/Toomer1980/aigis-quant-engine/actions/workflows/ci.yml/badge.svg)](https://github.com/Toomer1980/aigis-quant-engine/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Autonomous Upkeep](https://img.shields.io/badge/Autonomous_Upkeep-Active-brightgreen.svg)](https://github.com/Toomer1980)

> **Multi-exchange real-time spread scanners, WebSocket arbitrage engines (ccxt), Block10 treasury reconciliation, and cryptographic audit ledgers.**

Part of the **Oracle Systems / SovereignCore** autonomous engineering portfolio architected by **Thomas Toomer II** (Oxford, NY).

---

## Repository Telemetry

| Metric | Value |
| :--- | :--- |
| **Deduplicated Verified Files** | `18` (`17` Python / `1` PowerShell / `0` Linux-Bash / `0` Web-GLSL / `0` Android-Termux) |
| **Core Stack** | Python 3.11+, PowerShell 5.1, Async WebSockets, ccxt, SQLite |
| **Security Posture** | Automated pre-commit secret firewall (`.env`, API keys, tokens, and SQLite databases excluded by design) |
| **Quality Gate** | 100% Python AST compile-verified + PowerShell AST verified + GitHub Actions CI |
| **Last Verified Sync** | `2026-12-16 18:00:25 EST` |

## Key Python Modules

- `src/python/alpha_engine.py`
- `src/python/block10_treasury_engine.py`
- `src/python/clean_apex.py`
- `src/python/holo_gui.py`
- `src/python/holo_projector.py`
- `src/python/holo_viewport.py`
- `src/python/ledger_bridge.py`
- `src/python/monday_apex_hud.py`
- `src/python/monday_apex_visual.py`
- `src/python/monday_manifestation.py`
- `src/python/monday_manifestation_v2.py`
- `src/python/monday_manifestation_v3.py`
- `src/python/monday_manifestation_v4.py`
- `src/python/quant_arb_paper_sim.py`
- `src/python/quant_strategy_backtester.py`
- `src/python/quantum_engine.py`
- `src/python/treasury_and_4k_burst.py`

## PowerShell Automation Scripts

- `scripts/powershell/run_block10_treasury.ps1`

## Local Quick Start

```bash
git clone https://github.com/Toomer1980/aigis-quant-engine.git
cd aigis-quant-engine
pip install -r requirements.txt
python -m compileall .
```

1. Place required API keys in a local `.env` file (never commit `.env`).
2. Ensure **Python 3.11+** and **Ollama** (for local LLM inference) are installed.
3. Execute modules under `src/python/` or orchestration scripts under `scripts/powershell/`.

---

*Architected by **Thomas Toomer II** | [Portfolio Hub](https://github.com/Toomer1980) | [Live Storefront](https://sovereigncore-gateway.onrender.com/catalog)*
