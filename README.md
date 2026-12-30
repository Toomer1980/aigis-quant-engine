# A.I.G.I.S. Quantitative Arbitrage & Treasury Ledger (`aigis-quant-engine`)

[![CI Verification](https://github.com/Toomer1980/aigis-quant-engine/actions/workflows/ci.yml/badge.svg)](https://github.com/Toomer1980/aigis-quant-engine/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Autonomous Upkeep](https://img.shields.io/badge/Autonomous_Upkeep-Active-brightgreen.svg)](https://github.com/Toomer1980)

> **Multi-exchange real-time spread scanners, WebSocket arbitrage engines (ccxt), Block10 treasury reconciliation, and cryptographic audit ledgers.**

Part of the **Oracle Systems / SovereignCore** autonomous engineering portfolio architected by **Thomas Toomer II** (Oxford, NY).

---

## Repository Telemetry

| Metric | Value |
| :--- | :--- |
| **Deduplicated Verified Files** | `19` (`19` Python / `0` PowerShell / `0` Linux-Bash / `0` Web-GLSL / `0` Android-Termux) |
| **Core Stack** | Python 3.11+, PowerShell 5.1, Async WebSockets, ccxt, SQLite |
| **Security Posture** | Automated pre-commit secret firewall (`.env`, API keys, tokens, and SQLite databases excluded by design) |
| **Quality Gate** | 100% Python AST compile-verified + PowerShell AST verified + GitHub Actions CI |
| **Last Verified Sync** | `2026-12-27 09:00:22 EST` |

## Key Python Modules

- `src/python/alpha_engine.py`
- `src/python/block10_treasury_engine.py`
- `src/python/clean_apex.py`
- `src/python/holo_gui.py`
- `src/python/holo_projector.py`
- `src/python/holo_viewport.py`
- `src/python/ledger_bridge.py`
- `src/python/ledger_db.py`
- `src/python/monday_apex_hud.py`
- `src/python/monday_apex_visual.py`
- `src/python/monday_manifestation.py`
- `src/python/monday_manifestation_v2.py`
- `src/python/monday_manifestation_v3.py`
- `src/python/monday_manifestation_v4.py`
- `src/python/neural_controller.py`
- `src/python/quant_arb_paper_sim.py`
- `src/python/quant_strategy_backtester.py`
- `src/python/quantum_engine.py`
- `src/python/treasury_and_4k_burst.py`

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


## SovereignCore Ecosystem

| Repo | Role |
|---|---|
| [sovereigncore](https://github.com/Toomer1980/sovereigncore) | Core platform and architecture |
| [monday_project](https://github.com/Toomer1980/monday_project) | M.O.N.D.A.Y. system |
| [sovereigncore-swarm](https://github.com/Toomer1980/sovereigncore-swarm) | Autonomous worker/supervisor swarm, UCB1 engine |
| [erebus-telemetry](https://github.com/Toomer1980/erebus-telemetry) | Signal telemetry and cross-node observability |
| [sovereigncore-commerce](https://github.com/Toomer1980/sovereigncore-commerce) | Autonomous commerce and media stack |
| [sovereigncore-qa-vault](https://github.com/Toomer1980/sovereigncore-qa-vault) | QA deep-audit harness and disaster-recovery vault |
| [aigis-quant-engine](https://github.com/Toomer1980/aigis-quant-engine) | Quant and wallet automation |
| [oracle-4k-11d](https://github.com/Toomer1980/oracle-4k-11d) | 11D visual suite |
| [codex-drop](https://github.com/Toomer1980/codex-drop) | Fibonacci-capped apparel drops |
| [obsidian-cabal](https://github.com/Toomer1980/obsidian-cabal) | Fractal visual system |
| [mobius-tesseract](https://github.com/Toomer1980/mobius-tesseract) | Hyperdimensional geometry experiments |
| [sovereigncore-tarot](https://github.com/Toomer1980/sovereigncore-tarot) | Daily tarot readings |
| [sovereigncore-docs](https://github.com/Toomer1980/sovereigncore-docs) | Documentation hub |

Store: https://d71auv-1c.myshopify.com — YouTube: https://www.youtube.com/@thomastoomer-n3p

Security: see [SECURITY.md](SECURITY.md). Contributing: see [CONTRIBUTING.md](CONTRIBUTING.md). License: MIT, see [LICENSE](LICENSE).
